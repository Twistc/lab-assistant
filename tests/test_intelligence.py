import copy
import io
import json
from pathlib import Path
import tempfile
import threading
import types
import unittest
from unittest.mock import Mock, patch

from intelligence import config
from intelligence.api import handle
from intelligence.experience import Experience
from intelligence.jev import CRITERIA, decide, parse_choice
from intelligence.optimizer import Adapter, load_cases, optimize
from intelligence.router import select, call_metrics
from intelligence.runtime import Service, Turn, annotate
from intelligence.store import Store
from intelligence.verification import contract_spec, verify, verify_file
from llm import LLMConfig
from personal.budget import ChatBudget
from research.model import Budget, ModelClient


class IntelligenceCase(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.workspace = self.root / "workspace"
        self.workspace.mkdir()
        self.svc = Service(self.root)

    def turn(self, agent="engineer", topic="t", request="r", text="生成成绩表"):
        return Turn(self.svc, topic, request, agent, text, str(self.workspace), ["global", "agent:"+agent], threading.Event())


class ConfigurationTests(IntelligenceCase):
    def test_default_does_not_require_or_disclose_keys(self):
        defaults = config.load(self.root)
        self.assertEqual(defaults["routing"], "shadow")
        self.assertFalse(defaults["jev"]["enabled"])
        saved = config.save(self.root, {"jev": {"api_key": "never-display-this"}}, 0)
        self.assertNotIn("never-display-this", json.dumps(saved))
        self.assertTrue(saved["jev"]["has_api_key"])
        config.save(self.root, {"jev": {"api_key": ""}}, 1)
        self.assertEqual(config.load(self.root)["jev"]["api_key"], "never-display-this")
        config.save(self.root, {"jev": {"clear_api_key": True}}, 2)
        self.assertEqual(config.load(self.root)["jev"]["api_key"], "")

    def test_revisions_and_invalid_values_do_not_overwrite(self):
        config.save(self.root, {"routing": "active"}, 0)
        with self.assertRaises(ValueError):
            config.save(self.root, {"routing": "off"}, 0)
        for bad in ({"jev": {"timeout": float("nan")}}, {"fast": {"model": {}}},
                    {"routing": "bogus"}, {"fast": {"base_url": "https://user:pass@host"}},
                    {"verification": {"repair_attempts": True}}):
            with self.assertRaises(ValueError):
                config.save(self.root, bad, 1)
        self.assertEqual(config.load(self.root)["revision"], 1)


class RouterTests(IntelligenceCase):
    def setUp(self):
        super().setUp()
        self.base = LLMConfig(provider="deepseek", model="original", api_key="original-key")
        self.cfg = copy.deepcopy(config.DEFAULTS)
        self.cfg.update(routing="active")
        self.cfg["fast"]["model"] = "fast"
        self.cfg["strong"]["model"] = "strong"
        self.messages = [{"role": "user", "content": "hello"}]

    def route(self, **kw):
        return select(self.cfg, self.base, kw.pop("messages", self.messages), kw.pop("tools", []),
                      kw.pop("estimate", 100), kw.pop("decision", {"difficulty": "simple"}), **kw)

    def test_simple_escalation_and_original_config_immutability(self):
        chosen, r = self.route()
        self.assertEqual((chosen.model, chosen.api_key, r["selected"]), ("fast", "original-key", "fast"))
        self.assertEqual(self.route(failures=1)[0].model, "strong")
        self.assertEqual(self.route(stage="review")[0].model, "strong")
        self.assertEqual(self.base.model, "original")

    def test_finalization_uses_fast_slot_after_complex_work_or_tool_failure(self):
        chosen, route = self.route(stage='finalize', failures=2, decision={'difficulty':'complex'})
        self.assertEqual(chosen.model,'fast')
        self.assertEqual(route['reason'],'finalization_stage')

    def test_shadow_missing_model_and_context_keep_original(self):
        self.cfg["routing"] = "shadow"
        self.assertIs(self.route()[0], self.base)
        self.cfg["routing"] = "active"
        self.assertIs(self.route(estimate=90000)[0], self.base)
        self.cfg["fast"]["model"] = ""
        self.assertIs(self.route()[0], self.base)

    def test_tool_images_json_and_incomplete_pairs_gate_switch(self):
        self.cfg["fast"]["tools"] = False
        self.assertIs(self.route(tools=[{"name": "read"}])[0], self.base)
        self.cfg["fast"]["tools"] = True
        self.assertIs(self.route(messages=[{"role":"user", "content":[{"type":"image_url"}]}])[0], self.base)
        self.assertIs(self.route(messages=[{"role":"assistant", "tool_calls":[{"id":"a"}]}])[0], self.base)
        self.cfg["fast"]["protocol"] = "anthropic"
        self.assertIs(self.route(json_output=True)[0], self.base)

    def test_credentials_never_cross_endpoints(self):
        self.cfg["fast"]["base_url"] = "https://different.invalid"
        self.assertIs(self.route()[0], self.base)
        self.cfg["fast"]["base_url"] = "http://127.0.0.1:8000"
        with patch.dict("os.environ", {"DEEPSEEK_API_KEY": "environment-secret"}):
            chosen, _ = self.route()
        self.assertEqual(chosen.api_key, "")
        self.assertEqual(chosen.extra_headers, {})

    def test_cache_namespaces_provider_protocol_and_thinking(self):
        from llm_cache import LLMCache
        key=lambda cfg:LLMCache.compute_key(cfg,self.messages,[],4000)
        for other in (self.base.clone_with(base_url='https://different.invalid'),
                      self.base.clone_with(thinking='enabled'), self.base.clone_with(protocol='anthropic'),
                      self.base.clone_with(api_key='other-account')):
            self.assertNotEqual(key(self.base),key(other))

    def test_failed_optional_models_fall_back_without_changing_budget(self):
        t=self.turn();t.config=self.cfg;t.decision={'difficulty':'simple'}
        chosen,route=t.choose(self.base,self.messages,[],100)
        t.record_call(route,{},1,error=True)
        chosen,route=t.choose(self.base,self.messages,[],100)
        self.assertEqual(chosen.model,'strong')
        t.record_call(route,{},1,error=True)
        self.assertIs(t.choose(self.base,self.messages,[],100)[0],self.base)

    def test_missing_usage_or_prices_are_unknown_not_free(self):
        _, route = self.route()
        self.assertIsNone(call_metrics(route, {}, 20, self.cfg)["cost"])
        self.cfg["fast"].update(input_price=1, output_price=2)
        result = call_metrics(route, {"input":100, "output":50}, 25, self.cfg)
        self.assertAlmostEqual(result["cost"], .0002)
        self.assertEqual(call_metrics(route, {}, 0, self.cfg, cached=True)["cost"], 0)


class JevTests(IntelligenceCase):
    def response(self):
        def answer(choices, selected):
            return {"type":"choice", "choice":selected, "confidence":.96,
                    "probabilities":{k:.96 if k==selected else .04/(len(choices)-1) for k in choices}}
        return {"model":"jev-test", "answers":{k:answer(v, "engineer" if k=="role" else "complex") for k,v in CRITERIA.items()},
                "usage":{"input_tokens":200, "output_tokens":0}}

    def test_wire_contract_and_shared_budget(self):
        cfg = {**config.DEFAULTS["jev"], "enabled":True, "api_key":"fixture"}
        budget = ChatBudget(self.root)
        def transport(request, timeout):
            self.assertTrue(request.full_url.endswith('/v1/systemone'))
            body=json.loads(request.data)
            self.assertEqual(set(body), {"model", "state", "questions"})
            self.assertEqual(body["questions"]["role"]["type"], "choice")
            self.assertLessEqual(timeout,3)
            return self.response()
        result=decide(cfg,"request","general",budget,threading.Event(),transport)
        self.assertEqual(result["status"],"ok")
        self.assertEqual((budget.calls,budget.tokens),(1,200))
        self.assertNotIn('fixture',json.dumps(result))

    def test_malformed_low_confidence_timeout_and_cancel(self):
        choices = CRITERIA["difficulty"]
        result=self.response()["answers"]["difficulty"]
        result["confidence"] = .7
        self.assertFalse(parse_choice(result, choices, .85, .2)["accepted"])
        result["probabilities"]["simple"] = float('nan')
        with self.assertRaises(ValueError): parse_choice(result, choices, .85, .2)
        cfg={**config.DEFAULTS["jev"], "enabled":True,"api_key":"fixture"}
        budget=Budget()
        result=decide(cfg,"request","general",budget,threading.Event(),Mock(side_effect=TimeoutError('sensitive data')))
        self.assertEqual(result["status"],"fallback")
        self.assertEqual(budget.calls,1)
        self.assertGreater(budget.input_tokens,0)
        self.assertNotIn('sensitive data',json.dumps(result))
        cancel=threading.Event();cancel.set()
        self.assertEqual(decide(cfg,"x","general",budget,cancel)["status"],"cancelled")
        self.assertEqual(budget.calls,1)

    def test_secret_requests_skip_new_provider(self):
        t=self.turn(text="my api_key is secret")
        with patch('intelligence.jev.decide') as call:
            t.analyze(ChatBudget(self.root))
        call.assert_not_called()

    def test_jev_leaves_last_generation_call_available(self):
        cfg={**config.DEFAULTS['jev'],'enabled':True,'api_key':'fixture'}
        budget=Budget(max_calls=1)
        transport=Mock()
        self.assertEqual(decide(cfg,'request','general',budget,threading.Event(),transport)['status'],'generation_budget_reserved')
        transport.assert_not_called()
        self.assertEqual(budget.calls,0)


class VerificationTests(IntelligenceCase):
    def workbook(self):
        from openpyxl import Workbook
        wb=Workbook(); ws=wb.active; ws.title='Grades'
        ws.append(['name','score']); ws.append(['Ada',90]); ws.append(['Lin',80])
        path=self.workspace/'grades.xlsx';wb.save(path);wb.close()
        return path

    def test_workbook_checks_and_formula_limit_are_honest(self):
        self.workbook()
        spec=contract_spec(self.workspace,{"path":"grades.xlsx","sheets":["Grades"],"columns":["name","score"],
                "min_rows":2,"max_rows":2,"ranges":[{"sheet":"Grades","cells":"B2:B3","min":0,"max":100}],"evidence":"request"})
        report=verify(self.workspace,[{"name":"grades.xlsx"}], [spec])
        self.assertEqual(report["status"],"contract_pass")
        self.assertIn('未重算',report["files"][0]["limitations"][0])
        spec["columns"].append('missing')
        self.assertEqual(verify(self.workspace,[],[spec])["status"],"failed")

    def test_modified_file_revalidated_and_missing_extension_detected(self):
        p=self.workbook();first=verify_file(self.workspace,'grades.xlsx')
        self.assertEqual(first['status'],'basic_pass')
        (self.workspace/'download').write_bytes(p.read_bytes())
        self.assertEqual(verify_file(self.workspace,'download')['status'],'failed')
        p.write_bytes(b'not a workbook')
        second=verify_file(self.workspace,'grades.xlsx')
        self.assertEqual(second['status'],'failed')
        self.assertNotEqual(first['sha256'],second['sha256'])

    def test_csv_json_missing_files_and_path_boundaries(self):
        (self.workspace/'x.csv').write_text('name,score\nAda,90,unexpected',encoding='utf-8')
        self.assertEqual(verify_file(self.workspace,'x.csv')['status'],'failed')
        (self.workspace/'x.json').write_text('{"a":1}',encoding='utf-8')
        self.assertEqual(verify_file(self.workspace,'x.json',{'path':'x.json','evidence':'key missing','json_keys':['missing']})['status'],'failed')
        self.assertEqual(verify_file(self.workspace,'../secret.json')['status'],'failed')
        self.assertEqual(verify_file(self.workspace,'missing.xlsx')['status'],'failed')

    def test_contract_cannot_drop_requirements_after_failure(self):
        t=self.turn(text="make x.json with key a")
        t.declare({'path':'x.json','json_keys':['a'],'evidence':'key a'})
        with self.assertRaises(ValueError): t.declare({'path':'x.json','json_keys':[],'evidence':'key a'})
        with self.assertRaises(ValueError): t.declare({'path':'y.json','evidence':'made up'})
        report=t.verify([])
        budget=ChatBudget(self.root)
        self.assertTrue(t.repair_hint(report,budget))
        self.assertFalse(t.repair_hint(report,budget))
        self.assertEqual(budget.calls,0)
        self.assertIn('未通过',annotate('response',report))

    def test_auxiliary_source_does_not_disqualify_checked_deliverable(self):
        self.workbook();(self.workspace/'gen.py').write_text('print(1)')
        report=verify(self.workspace,[{'name':'gen.py'},{'name':'grades.xlsx'}],[])
        self.assertEqual(report['status'],'basic_pass')
        self.assertEqual(report['files'][0]['status'],'unverified')

    def test_cancel_and_budget_never_allow_repair(self):
        t=self.turn();t.cancel.set()
        self.assertFalse(t.repair_hint({'status':'failed'},ChatBudget(self.root)))
        t.cancel.clear();budget=ChatBudget(self.root);budget.calls=budget.max_calls
        self.assertFalse(t.repair_hint({'status':'failed'},budget))

    def test_optional_store_failure_preserves_answer_without_claiming_verification(self):
        t=self.turn()
        self.workbook()
        self.assertEqual(t.verify([{'name':'grades.xlsx'}])['status'],'basic_pass')
        with patch.object(self.svc.experience,'list',side_effect=OSError('private detail')):
            self.assertIn('"methods": []',t.context())
        with patch.object(self.svc.store,'contracts',side_effect=OSError('private detail')):
            report=t.verify([{'name':'grades.xlsx'}])
        self.assertEqual(report['status'],'unverified')
        self.assertEqual(t.last_report,report)
        self.assertNotIn('private detail',json.dumps(report))
        self.assertIn('暂不可用',annotate('saved answer',report))
        with self.assertRaises(ValueError): t.propose_note('method','check files',[])


class ExperienceTests(IntelligenceCase):
    def propose(self, scope='agent:engineer', title='Excel checks', content='Verify workbook columns and rows.'):
        return self.svc.experience.propose(scope,title,content,['excel'],{'run_id':'r','status':'contract_pass'})

    def test_candidates_not_in_context_and_other_roles_cannot_see(self):
        n=self.propose()
        self.assertEqual(self.svc.experience.list(['agent:engineer'],active_only=True),[])
        self.assertEqual(self.svc.experience.list(['agent:general']),[])
        self.svc.experience.review(['agent:engineer'],n['id'],1,'active')
        self.assertEqual(len(self.svc.experience.list(['agent:engineer'],active_only=True)),1)
        with self.assertRaises(KeyError):self.svc.experience.review(['agent:general'],n['id'],2,'retired')

    def test_version_conflict_expiration_links_and_replacement_cycle(self):
        import time
        a=self.propose();b=self.propose(title='Excel columns', content='Verify workbook columns and rows plus formats.')
        notes=self.svc.experience.list(['agent:engineer'])
        self.assertTrue(any(x['links'] for x in notes))
        self.svc.experience.review(['agent:engineer'],b['id'],1,'active',supersedes=a['id'])
        with self.assertRaises(ValueError):self.svc.experience.review(['agent:engineer'],a['id'],2,'active',supersedes=b['id'])
        with self.assertRaises(ValueError):self.svc.experience.review(['agent:engineer'],b['id'],1,'retired')
        self.svc.experience.review(['agent:engineer'],b['id'],2,'active',expires=time.time()+10)
        with patch('intelligence.experience.time.time',return_value=time.time()+30):
            self.assertEqual(self.svc.experience.list(['agent:engineer'],active_only=True),[])

    def test_cross_scope_links_and_unverified_learning_rejected(self):
        a=self.propose('agent:engineer');b=self.propose('global',title='Public method')
        with self.assertRaises(ValueError):self.svc.experience.review(['agent:engineer','global'],b['id'],1,'active',supersedes=a['id'])
        with self.assertRaises(ValueError):self.svc.experience.propose('global','x','y',[],{'status':'failed'})

    def test_prompt_activation_is_scoped_and_pinned_per_turn(self):
        bad=self.svc.store.add_prompt('engineer','bad',{'eligible':False})
        with self.assertRaises(ValueError):self.svc.store.activate_prompt('engineer',bad)
        good=self.svc.store.add_prompt('engineer','tested method',{'eligible':True})
        t=self.turn()
        self.svc.store.activate_prompt('engineer',good)
        self.assertIsNone(t.prompt)
        self.assertEqual(self.turn(request='r2').prompt['id'],good)
        with self.assertRaises(KeyError):self.svc.store.activate_prompt('general',good)
        self.svc.store.activate_prompt('engineer','')
        self.assertIsNone(self.svc.store.active_prompt('engineer'))


class ApiAndResearchTests(IntelligenceCase):
    def test_management_origin_and_topic_isolation(self):
        handler=types.SimpleNamespace(headers={'Host':'localhost:9890'},_json=Mock(),db=Mock())
        personal=Mock();personal.agent_id_for_topic.return_value='general';personal.current_project.return_value=None
        rid=self.svc.store.start('private-topic','req','engineer')
        with patch('intelligence.api.service',return_value=self.svc),patch('personal.store.get_personal',return_value=personal):
            handle(handler,'GET','/api/intelligence/run',{'topic_id':['other'],'id':[rid]},root=self.root)
            self.assertEqual(handler._json.call_args.args[0],404)
            handler.headers['Origin']='https://unrelated.invalid'
            handle(handler,'POST','/api/intelligence/config',{}, {'config':{'routing':'active'},'expected_revision':0},root=self.root)
            self.assertEqual(handler._json.call_args.args[0],403)
        self.assertEqual(config.load(self.root)['routing'],'shadow')

    def test_research_uses_same_router_and_counts_retries(self):
        base=LLMConfig(provider='deepseek',model='original',api_key='fixture')
        t=self.turn();t.config['routing']='active';t.config['strong']['model']='strong'
        budget=Budget();budget.intelligence_trace=t;budget.intelligence_stage='review'
        response=io.BytesIO(json.dumps({'choices':[{'message':{'content':'{}'}}], 'usage':{'prompt_tokens':12,'completion_tokens':4}}).encode())
        with patch('research.model.LLMConfig.from_config',return_value=base),patch('research.model.urllib.request.urlopen',side_effect=[ConnectionResetError(),response]) as call:
            ModelClient(self.root/'model_config.json').complete([{'role':'user','content':'review'}],budget)
        self.assertEqual(json.loads(call.call_args.args[0].data)['model'],'original')
        self.assertEqual((budget.calls,budget.retries),(2,1))
        events=self.svc.store.run(t.id,'t')['events']
        self.assertEqual(len(events),2)
        self.assertTrue(events[0]['data']['error'])
        self.assertEqual(events[1]['data']['model'],'original')


class OptimizerTests(IntelligenceCase):
    def test_gepa_runs_and_keeps_holdout_out_of_reflection(self):
        dataset=Path(__file__).resolve().parents[1]/'examples/intelligence_eval.jsonl'
        splits=load_cases(dataset)
        lookup={item['input']:item['expected'] for items in splits.values() for item in items}
        feedback=[]
        class Fixture:
            def complete(self,messages,budget,**kw):
                budget.reserve(100,100);budget.record({'prompt_tokens':100,'completion_tokens':30})
                value=lookup[messages[-1]['content']] if 'FIXTURE_IMPROVED' in messages[0]['content'] else {'action':'answer','artifact':'none','checks':[]}
                return {'content':json.dumps(value)}
            def json(self,system,user,budget,**kw):
                feedback.append(user);budget.reserve(100,100);budget.record({'prompt_tokens':100,'completion_tokens':30})
                return {'method':'FIXTURE_IMPROVED'}
        result=optimize(self.root,dataset,model=Fixture(),max_calls=80,metric_calls=25,demo=True)
        self.assertGreater(result['report']['candidates'],1)
        self.assertFalse(result['report']['eligible'])
        self.assertIsNone(self.svc.store.active_prompt('engineer'))
        for item in splits['test']:
            self.assertTrue(all(item['input'] not in f for f in feedback))
        self.assertEqual(result['report']['test_after'],1)

    def test_duplicate_split_groups_rejected(self):
        path=Path(__file__).resolve().parents[1]/'examples/intelligence_eval.jsonl'
        lines=[json.loads(l) for l in path.read_text(encoding='utf-8').splitlines()]
        lines[-1]['group']=lines[0]['group']
        other=self.root/'bad.jsonl';other.write_text('\n'.join(json.dumps(l) for l in lines),encoding='utf-8')
        with self.assertRaises(ValueError):load_cases(other)


if __name__=='__main__':
    unittest.main()
