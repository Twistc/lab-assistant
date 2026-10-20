"""Provider and fallback contracts; no paid services or production chat data."""
import copy
import io
import json
import threading
import urllib.error
from unittest.mock import patch, Mock

from intelligence import config
from intelligence.router import select, call_metrics
from llm import LLMConfig, chat_stream, generation_options, wire_messages
from personal.budget import ChatBudget
from research.model import ModelClient, Budget
from tests.test_intelligence import IntelligenceCase


class ModelRoutingTests(IntelligenceCase):
    def setUp(self):
        super().setUp()
        self.cfg = copy.deepcopy(config.DEFAULTS)
        self.cfg['routing'] = 'active'
        self.cfg['economy'].update(model='qwen3.7-flash', provider='dashscope',
            base_url='https://dashscope.aliyuncs.com/compatible-mode/v1', api_key='fixture-qwen',
            context_window=32768, max_tokens=2048, input_price=.2, output_price=.8)
        self.cfg['fast']['model'] = 'deepseek-flash'
        self.cfg['strong']['model'] = 'deepseek-v4-pro'
        self.base = LLMConfig(model='original', api_key='fixture-deepseek')
        self.messages = [{'role':'user','content':'你好'}]

    def route(self, **kw):
        return select(self.cfg, self.base, kw.pop('messages', self.messages), kw.pop('tools', []),
            kw.pop('estimate', 100), kw.pop('decision', {'difficulty':'simple'}), **kw)

    def turn_with_routes(self):
        t = self.turn(text='你好'); t.config = self.cfg; t.decision = {'difficulty':'simple'}
        return t

    def test_legacy_config_load_and_secret_round_trip(self):
        legacy = copy.deepcopy(self.cfg); legacy.pop('economy')
        (self.root/'intelligence_config.json').write_text(json.dumps(legacy), encoding='utf-8')
        self.assertEqual(config.load(self.root)['economy']['model'], '')
        public = config.save(self.root, {'economy':self.cfg['economy']}, 0)
        self.assertTrue(public['economy']['has_api_key'])
        self.assertNotIn('fixture-qwen', json.dumps(public))
        config.save(self.root, {'economy':{'api_key':''}}, 1)
        self.assertEqual(config.load(self.root)['economy']['api_key'], 'fixture-qwen')
        config.save(self.root, {'economy':{'clear_api_key':True}}, 2)
        self.assertFalse(config.public(config.load(self.root))['economy']['has_api_key'])
        with self.assertRaises(ValueError):
            config.save(self.root, {'economy':{'context_window':'32768'}}, 3)

    def test_low_cost_key_and_latency_are_independent_of_main(self):
        chosen, route = self.route()
        self.assertEqual((route['selected'], chosen.api_key), ('economy', 'fixture-qwen'))
        self.assertEqual((chosen.request_timeout, chosen.connection_attempts), (30, 1))
        self.assertEqual(self.base.api_key, 'fixture-deepseek')
        self.assertEqual(chosen.extra_headers, {})

    def test_missing_credentials_fall_back_before_network(self):
        self.cfg['economy']['api_key'] = ''
        chosen, route = self.route()
        self.assertEqual(chosen.model, 'deepseek-flash')
        self.assertEqual(route['fallbacks'], [{'tier':'economy','reason':'missing_credentials'}])
        with patch.dict('os.environ', {'DASHSCOPE_API_KEY':'env-qwen'}):
            self.cfg['economy']['api_key_env'] = 'DASHSCOPE_API_KEY'
            self.assertEqual(self.route()[0].api_key, 'env-qwen')

    def test_capability_and_context_fallback_preserve_messages(self):
        self.cfg['economy']['tools'] = False
        self.assertEqual(self.route(tools=[{'name':'read_file'}])[1]['selected'], 'fast')
        self.assertEqual(self.route(estimate=32000)[1]['selected'], 'fast')
        self.assertIs(self.route(messages=[{'role':'user','content':[{'type':'image_url'}]}])[0], self.base)
        self.assertIs(self.route(messages=[{'role':'assistant','tool_calls':[{'id':'x'}]}])[0], self.base)
        paired = [{'role':'assistant','content':None,'tool_calls':[{'id':'x'}]},
                  {'role':'tool','tool_call_id':'x','content':'result'}]
        before = copy.deepcopy(paired)
        self.assertEqual(self.route(messages=paired)[1]['selected'], 'fast')
        self.assertEqual(paired, before)

    def test_sensitive_context_and_authoritative_stages_avoid_economy(self):
        self.assertEqual(self.route(messages=[{'role':'user','content':'my API key is private'}])[1]['selected'], 'fast')
        self.assertEqual(self.route(stage='review')[1]['selected'], 'strong')
        self.assertEqual(self.route(stage='research',decision={'difficulty':'uncertain'})[1]['selected'], 'current')
        self.assertEqual(self.route(stage='finalize')[1]['selected'], 'fast')
        self.assertEqual(self.route(stage='summary')[1]['selected'], 'economy')
        self.cfg['routing'] = 'shadow'
        self.assertIs(self.route()[0], self.base)

    def test_request_escalates_without_repeating_failed_tier(self):
        t = self.turn_with_routes()
        selected = []
        for _ in range(4):
            _, route = t.choose(self.base, self.messages, [], 100)
            selected.append(route['selected'])
            t.record_call(route, {}, 1, error=True)
        self.assertEqual(selected, ['economy','fast','strong','current'])
        events = self.svc.store.run(t.id, 't')['events']
        self.assertEqual(len(events), 4)

    def test_tool_failure_after_economy_failure_escalates_to_strong(self):
        t = self.turn_with_routes()
        _, route = t.choose(self.base, self.messages, [], 100)
        t.record_call(route, {}, 1, error=True)
        t.tool_result({'error':'bad script'}, 'run_python')
        self.assertEqual(t.choose(self.base, self.messages, [], 100)[1]['selected'], 'strong')

    def test_document_writer_uses_ordinary_tier_even_with_simple_prediction(self):
        t = self.turn(text='写一份Word，题目是《学习计划》，五百字以内。')
        t.config = self.cfg; t.decision = {'difficulty':'simple'}
        self.assertTrue(t.requirements.document)
        self.assertEqual(t.choose(self.base, self.messages, [], 100)[1]['selected'], 'fast')

    def test_jev_is_skipped_when_rules_are_clear_but_used_for_uncertainty(self):
        t = self.turn_with_routes(); t.config['jev'].update(enabled=True, api_key='fixture')
        with patch('intelligence.jev.decide') as decide:
            t.analyze(ChatBudget(self.root))
        decide.assert_not_called()
        t = self.turn(text='帮我拿个主意'); t.config = self.cfg
        with patch('intelligence.jev.decide', return_value={'status':'fallback'}) as decide:
            t.analyze(ChatBudget(self.root)); t.analyze(ChatBudget(self.root))
        decide.assert_called_once()
        self.assertEqual(t.decision['difficulty'], 'uncertain')

    def test_price_estimate_does_not_apply_short_input_price_to_large_input(self):
        _, route = self.route()
        self.assertAlmostEqual(call_metrics(route, {'input':1000,'output':100}, 1, self.cfg)['cost'], .00028)
        self.assertIsNone(call_metrics(route, {'input':40000,'output':100}, 1, self.cfg)['cost'])

    def test_qwen_stream_body_has_provider_specific_options_and_preserves_tool_pairs(self):
        chosen, _ = self.route()
        messages = [{'role':'assistant','content':None,'reasoning_content':'previous reasoning',
            'tool_calls':[{'id':'one','type':'function','function':{'name':'read_file','arguments':'{}'}}], '_internal':'hidden'},
            {'role':'tool','tool_call_id':'one','content':'ok'}]
        raw = b'data: {"choices":[{"delta":{"content":"ok"},"finish_reason":"stop"}]}\n\ndata: [DONE]\n\n'
        with patch('llm.urllib.request.urlopen', return_value=io.BytesIO(raw)) as send:
            events = list(chat_stream(chosen, messages, tools=[]))
        request = send.call_args.args[0]; body = json.loads(request.data)
        self.assertFalse(body['enable_thinking'])
        self.assertNotIn('thinking', body)
        self.assertNotIn('reasoning_content', body['messages'][0])
        self.assertNotIn('_internal', body['messages'][0])
        self.assertEqual(body['messages'][1]['tool_call_id'], 'one')
        self.assertEqual(request.headers['Authorization'], 'Bearer fixture-qwen')
        self.assertEqual(events[-1]['type'], 'done')
        self.assertEqual(send.call_args.kwargs['timeout'], 30)
        self.assertEqual(generation_options(self.base), {'thinking':{'type':'disabled'}})

    def test_optional_connection_timeout_has_no_same_model_retry(self):
        chosen, _ = self.route()
        with patch('llm.urllib.request.urlopen', side_effect=TimeoutError('timeout')) as send:
            events = list(chat_stream(chosen, self.messages))
        send.assert_called_once()
        self.assertEqual(events[-1]['type'], 'error')

    def test_http_json_and_timeout_failures_change_provider_without_key_leak(self):
        errors = [urllib.error.HTTPError('https://fixture', status, 'fixture', {}, io.BytesIO(b'fixture')) for status in (401,429)]
        errors += [TimeoutError('fixture'), io.BytesIO(b'not json'),
            io.BytesIO(json.dumps({'choices':[{'message':{'content':'invalid json'}}],
                'usage':{'prompt_tokens':80,'completion_tokens':10}}).encode())]
        for failure in errors:
            with self.subTest(failure=type(failure).__name__):
                t = self.turn_with_routes(); budget = Budget(); budget.intelligence_trace = t
                budget.model_snapshot = self.base; budget.intelligence_stage = 'summary'
                good = io.BytesIO(json.dumps({'choices':[{'message':{'content':'{"ok":true}'},'finish_reason':'stop'}],
                    'usage':{'prompt_tokens':30,'completion_tokens':4}}).encode())
                with patch('research.model.urllib.request.urlopen', side_effect=[failure, good]) as send:
                    result = ModelClient(self.root/'model_config.json').json('Extract JSON', 'hello', budget)
                self.assertTrue(result['ok'])
                self.assertEqual((budget.calls,budget.retries), (2,1))
                first, last = send.call_args_list[0].args[0], send.call_args_list[1].args[0]
                self.assertEqual(first.headers['Authorization'], 'Bearer fixture-qwen')
                self.assertEqual(last.headers['Authorization'], 'Bearer fixture-deepseek')
                self.assertNotIn('enable_thinking', json.loads(last.data))
                self.assertEqual(json.loads(last.data)['model'], 'deepseek-flash')

    def test_summary_can_recover_from_two_failed_tiers(self):
        t = self.turn_with_routes(); budget = Budget(); budget.intelligence_trace = t
        budget.model_snapshot = self.base; budget.intelligence_stage = 'summary'
        good = io.BytesIO(b'{"choices":[{"message":{"content":"{}"}}]}')
        with patch('research.model.urllib.request.urlopen', side_effect=[TimeoutError(),TimeoutError(),good]) as send:
            ModelClient(self.root/'model_config.json').json('Return JSON','hello',budget)
        self.assertEqual(budget.calls, 3)
        self.assertEqual([json.loads(c.args[0].data)['model'] for c in send.call_args_list],
                         ['qwen3.7-flash','deepseek-flash','original'])
