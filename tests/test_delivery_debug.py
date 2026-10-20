import io
import json
from pathlib import Path
import tempfile
import unittest
import zipfile
from unittest.mock import patch, Mock

from intelligence.contracts import normalize, correction_fields, ContractError
from intelligence.text_requirements import ground, effective, parsed_requirements
from intelligence.verification import verify_file
from personal.response_guard import finalize_messages
from tools.edit_tool import EditEngine, EditOp
from llm import LLMConfig, chat_stream


class RequirementGroundingTests(unittest.TestCase):
    def test_actual_ambiguous_request_cannot_invent_hard_tolerance_or_paragraphs(self):
        source='关于巴洛克时期西方的文化思想演变，一千字，没有其他要求'
        spec=normalize(ground({'path':'report.docx','evidence':source,'min_chars':950,'max_chars':1050,
                             'min_paragraphs':6,'required_text':['巴洛克']}))
        self.assertNotIn('max_chars',effective(spec))
        self.assertNotIn('min_paragraphs',effective(spec))
        self.assertEqual(spec['_policy']['goals'][0]['target'],1000)
        with tempfile.TemporaryDirectory() as temp:
            with zipfile.ZipFile(Path(temp)/'report.docx','w') as z:
                z.writestr('word/document.xml','<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>'+('文'*988+'，'*98)+'</w:t></w:r></w:p></w:body></w:document>')
            result=verify_file(temp,'report.docx',spec)
        self.assertEqual(result['status'],'basic_pass',result)
        self.assertFalse(result['errors'])
        self.assertEqual(result['metrics']['chars'],1086)
        self.assertTrue(result['warnings'])

    def test_explicit_limits_are_derived_not_weakened_by_model(self):
        source='正文至少1000汉字，不超过1200汉字，至少3段，必须包含巴洛克'
        spec=ground({'path':'report.docx','evidence':source,'min_han_chars':500,'max_han_chars':9999,'required_text':['巴洛克']})
        self.assertEqual(effective(spec)['min_han_chars'],1000)
        self.assertEqual(effective(spec)['max_han_chars'],1200)
        self.assertEqual(effective(spec)['min_paragraphs'],3)
        with self.assertRaises(ContractError):
            correction_fields(spec,{**spec,'min_han_chars':1})

    def test_goals_have_no_made_up_range_but_exact_and_range_requests_do(self):
        for text in ('一千字','约1000字','1000字左右','写1000字'):
            hard,goals=parsed_requirements(text)
            self.assertFalse(hard,text);self.assertEqual(goals[0]['target'],1000)
        self.assertEqual(parsed_requirements('严格1000字符')[0],{'min_chars':1000,'max_chars':1000})
        self.assertEqual(parsed_requirements('950到1050汉字')[0],{'min_han_chars':950,'max_han_chars':1050})

    def test_old_inferred_limits_can_be_corrected_but_explicit_ones_cannot(self):
        old={'path':'report.docx','evidence':'一千字','min_chars':950,'max_chars':1050}
        corrected=ground({'path':'report.docx','evidence':'一千字'})
        self.assertEqual(correction_fields(old,corrected),['max_chars','min_chars'])
        old={'path':'report.docx','evidence':'不超过1050字符','max_chars':1050}
        with self.assertRaises(ContractError): correction_fields(old,{**old,'max_chars':2000})


class ExactEditingTests(unittest.TestCase):
    def test_sentence_edit_preserves_entire_surrounding_paragraph(self):
        original='段落开头不能丢。世界充满焦虑又生机勃勃。段落结尾不能丢。\n下一段。'
        result=EditEngine('fixture',original).apply([EditOp('fuzzy','世界充满焦虑又生机勃勃。','世界充满生机。')])
        self.assertTrue(result.success)
        self.assertEqual(result.new_content,'段落开头不能丢。世界充满生机。段落结尾不能丢。\n下一段。')

    def test_exact_match_wins_over_similar_longer_line(self):
        original='abcdefghij EXTRA\nabcdefghij\nend'
        result=EditEngine('fixture',original).apply([EditOp('fuzzy','abcdefghij','changed')])
        # The anchor occurs twice, so an automatic destructive choice is refused.
        self.assertFalse(result.success)

    def test_partial_batch_never_writes_and_whitespace_only_matching_works(self):
        result=EditEngine('fixture','alpha\nbeta').apply([EditOp('fuzzy','alpha','new'),EditOp('fuzzy','missing','x')])
        self.assertFalse(result.success)
        result=EditEngine('fixture','  alpha  beta  \nend').apply([EditOp('fuzzy','alpha beta','new')])
        self.assertTrue(result.success);self.assertEqual(result.new_content,'new\nend')


class WireAndFinalizationTests(unittest.TestCase):
    def test_thinking_mode_switch_preserves_tool_history_without_fabricating_reasoning(self):
        from llm import compatible_thinking_config
        config = LLMConfig(provider='deepseek', model='fixture', api_key='fixture', thinking='enabled')
        messages = [{'role': 'user', 'content': 'work'},
            {'role': 'assistant', 'content': None, 'tool_calls': [{'id': 'c1', 'type': 'function', 'function': {'name': 'read_file', 'arguments': '{}'}}]},
            {'role': 'tool', 'tool_call_id': 'c1', 'content': 'actual result'}]
        chosen, reason = compatible_thinking_config(config, messages)
        self.assertEqual(chosen.thinking, 'disabled')
        self.assertEqual(reason, 'history_without_reasoning')
        self.assertNotIn('reasoning_content', messages[1])
        self.assertEqual(config.thinking, 'enabled')
        self.assertIs(compatible_thinking_config(config, messages[:1])[0], config)
        messages[1]['reasoning_content'] = 'actual provider returned reasoning'
        self.assertIs(compatible_thinking_config(config, messages)[0], config)

    def test_malformed_json_never_executes_partial_arguments_or_defaults(self):
        from llm import _parse_tool_arguments
        from tools.registry import _tools, execute_tool
        fn = Mock()
        _tools['_test_write'] = {'fn': fn}
        self.addCleanup(_tools.pop, '_test_write', None)
        for raw in ('{"path":"file", "content":', '{"content":"正文"引号""}', '[]', 'null'):
            args = _parse_tool_arguments(raw)
            result = execute_tool('_test_write', args)
            self.assertEqual(result['code'], 'invalid_tool_arguments')
            self.assertFalse(result['executed'])
        fn.assert_not_called()
        self.assertEqual(_parse_tool_arguments('{"path":"file","content":"完整"}'), {'path': 'file', 'content': '完整'})

    def test_bad_wire_arguments_keep_usage_and_tool_pair_with_explicit_error(self):
        rows = [{'choices': [{'delta': {'tool_calls': [{'index': 0, 'id': 'call_bad',
                 'function': {'name': 'write_document', 'arguments': '{"title":"标题"坏引号",'}}]},
                 'finish_reason': 'tool_calls'}]},
                {'choices': [], 'usage': {'prompt_tokens': 50, 'completion_tokens': 20}}, '[DONE]']
        raw = ''.join('data: '+(r if isinstance(r, str) else json.dumps(r))+'\n\n' for r in rows).encode()
        config = LLMConfig(api_key='fixture')
        with patch('llm.urllib.request.urlopen', return_value=io.BytesIO(raw)), patch('llm._log_raw_request'), patch('llm._log_raw_response'), patch('public_access.reserve_model_call'):
            events = list(chat_stream(config, [{'role': 'user', 'content': 'write'}]))
        calls = [e for e in events if e['type'] == 'tool_call']
        self.assertEqual(calls[0]['tool_call_id'], 'call_bad')
        self.assertIn('__lab_invalid_tool_arguments__', calls[0]['arguments'])
        self.assertEqual(events[-1]['usage']['completion_tokens'], 20)

    def test_finalization_is_grounded_snapshot_not_unfinished_tool_history(self):
        messages=finalize_messages('write report',[{'name':'report.docx','size':123}],{'status':'basic_pass'},'')
        self.assertEqual([m['role'] for m in messages],['system','user'])
        self.assertEqual(json.loads(messages[-1]['content'])['files'][0]['name'],'report.docx')
        self.assertNotIn('tool_calls',json.dumps(messages))

    def test_reasoning_and_explicit_no_tools_wire(self):
        rows=[{'choices':[{'delta':{'reasoning_content':'provider reasoning'},'finish_reason':None}]},
              {'choices':[{'delta':{'content':'answer'},'finish_reason':'stop'}],'usage':{'prompt_tokens':5,'completion_tokens':6}}, '[DONE]']
        raw=''.join('data: '+(x if isinstance(x,str) else json.dumps(x))+'\n\n' for x in rows).encode()
        config=LLMConfig(provider='deepseek',model='fixture',api_key='fixture',thinking='enabled')
        with patch('llm.urllib.request.urlopen',return_value=io.BytesIO(raw)) as call,patch('llm._log_raw_request'),patch('llm._log_raw_response'),patch('public_access.reserve_model_call'):
            events=list(chat_stream(config,[{'role':'user','content':'hello'}],tools=[]))
        request=json.loads(call.call_args.args[0].data)
        self.assertEqual(request['thinking'],{'type':'enabled'})
        self.assertEqual(request['tool_choice'],'none')
        self.assertTrue(any(e.get('delta')=='provider reasoning' for e in events))

    def test_tool_call_finish_reason_and_trailing_usage_are_preserved(self):
        rows=[{'choices':[{'delta':{'tool_calls':[{'index':0,'id':'call_1',
               'function':{'name':'read_file','arguments':'{"path":"report.md"}'}}]},
               'finish_reason':None}]},
              {'choices':[{'delta':{},'finish_reason':'tool_calls'}]},
              {'choices':[],'usage':{'prompt_tokens':5,'completion_tokens':6}}, '[DONE]']
        raw=''.join('data: '+(x if isinstance(x,str) else json.dumps(x))+'\n\n' for x in rows).encode()
        config=LLMConfig(provider='deepseek',model='fixture',api_key='fixture')
        with patch('llm.urllib.request.urlopen',return_value=io.BytesIO(raw)),patch('llm._log_raw_request'),patch('llm._log_raw_response'),patch('public_access.reserve_model_call'):
            events=list(chat_stream(config,[{'role':'user','content':'read report'}]))
        done=[e for e in events if e['type']=='done']
        self.assertEqual(len(done),1)
        self.assertEqual(done[0]['finish_reason'],'tool_calls')
        self.assertEqual(done[0]['usage'],{'prompt_tokens':5,'completion_tokens':6})
        self.assertEqual([e['arguments'] for e in events if e['type']=='tool_call'],[{'path':'report.md'}])

    def test_text_finish_waits_for_trailing_usage_and_emits_done_once(self):
        for finish in ('stop','length'):
            with self.subTest(finish=finish):
                rows=[{'choices':[{'delta':{'content':'answer'},'finish_reason':finish}]},
                      {'choices':[],'usage':{'prompt_tokens':50,'completion_tokens':7}}, '[DONE]']
                raw=''.join('data: '+(x if isinstance(x,str) else json.dumps(x))+'\n\n' for x in rows).encode()
                with patch('llm.urllib.request.urlopen',return_value=io.BytesIO(raw)),patch('llm._log_raw_request'),patch('llm._log_raw_response'),patch('public_access.reserve_model_call'):
                    events=list(chat_stream(LLMConfig(provider='dashscope',api_key='fixture'),[{'role':'user','content':'hello'}]))
                done=[e for e in events if e['type']=='done']
                self.assertEqual(len(done),1)
                self.assertEqual(done[0]['finish_reason'],finish)
                self.assertEqual(done[0]['usage'],{'prompt_tokens':50,'completion_tokens':7})

    def test_usage_drain_failure_preserves_completed_text_and_unknown_usage(self):
        class BrokenTail:
            closed=False
            def __iter__(self):
                yield b'data: {"choices":[{"delta":{"content":"answer"},"finish_reason":"stop"}]}\n\n'
                raise ConnectionResetError('tail disconnected')
            def close(self):self.closed=True
        response=BrokenTail()
        with patch('llm.urllib.request.urlopen',return_value=response),patch('llm._log_raw_request'),patch('llm._log_raw_response'),patch('public_access.reserve_model_call'):
            events=list(chat_stream(LLMConfig(api_key='fixture'),[{'role':'user','content':'hello'}]))
        self.assertFalse(any(e['type']=='error' for e in events))
        done=[e for e in events if e['type']=='done']
        self.assertEqual(len(done),1)
        self.assertEqual(done[0]['full_text'],'answer')
        self.assertEqual(done[0]['usage'],{})
        self.assertTrue(done[0]['usage_incomplete'])
        self.assertTrue(response.closed)


if __name__=='__main__': unittest.main()
