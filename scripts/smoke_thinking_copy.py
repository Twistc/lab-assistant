"""Local browser fixture for thinking copy; no chat writes or model calls."""
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

out = Path(__file__).resolve().parents[1] / 'artifacts' / 'local'
first = 'FIRST\n' + ('long reasoning line\n' * 180) + 'FIRST_END'
second = 'SECOND\nfull history tail SECOND_END'
captured_path=out/'task-quality-live-response.json'
captured=json.loads(captured_path.read_text(encoding='utf-8')) if captured_path.exists() else None
thinking={'900002':second}
if captured:thinking.update({str(s['mid']):s['text'] for s in captured.get('thinking_steps',[])})
with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    context = browser.new_context(permissions=['clipboard-read','clipboard-write'], viewport={'width':1280,'height':900})
    page = context.new_page()
    page.add_init_script("window.setInterval=()=>0;localStorage.setItem('lab-assistant:onboarding:v1','done')")
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    def api(route):
        if route.request.method != 'GET': route.abort()
        elif '/api/message-thinking?' in route.request.url:
            route.fulfill(json={'thinking':thinking})
        elif '/api/messages?' in route.request.url:
            route.fulfill(json={'messages':[], 'working':{'status':'idle'}})
        elif '/api/working?' in route.request.url:
            route.fulfill(json={'status':'idle'})
        else: route.continue_()
    page.route('**/api/**', api)
    page.goto('http://127.0.0.1:9890/', wait_until='domcontentloaded')
    page.wait_for_function("typeof copyProcThinking==='function' && currentTopic && chatBox._scrollBound && _loadN===0 && !_loadingMore")
    original = page.evaluate('navigator.clipboard.readText()')
    try:
        page.evaluate("""text => {
            window._nativeClipboard=navigator.clipboard;
            allLoaded=true;
            messages=[{type:'proc',role:'ai',uid:900001,ts:1,open:false,live:false,
                steps:[{kind:'think',text},{kind:'tool',name:'fixture'},{kind:'think',text:'',mid:900002}]}];
            _lastRenderSig=''; render();
        }""", first)
        copy = page.locator('.proc-copy').first
        copy.click()
        expect(copy).to_have_text('已复制')
        assert page.evaluate('navigator.clipboard.readText()').replace('\r\n','\n') == first+'\n\n'+second
        assert not page.locator('.proc-box.open').count()
        page.locator('.proc-toggle').click()
        expect(page.locator('.proc-body')).to_contain_text('SECOND_END')
        assert page.locator('.proc-body').evaluate("el=>getComputedStyle(el).userSelect") == 'text'
        page.locator('.proc-body .w-think').first.click(position={'x':20,'y':5})
        assert page.locator('.proc-box.open').count() == 1
        page.evaluate("""() => {
            const range=document.createRange();range.selectNodeContents(document.querySelector('.w-think'));
            const selection=getSelection();selection.removeAllRanges();selection.addRange(range);
        }""")
        page.keyboard.press('Control+c')
        assert page.evaluate('navigator.clipboard.readText()').replace('\r\n','\n') == first
        page.evaluate("""() => {
            getSelection().removeAllRanges();
            Object.defineProperty(navigator,'clipboard',{configurable:true,value:{writeText:()=>Promise.reject(new Error('denied'))}});
        }""")
        copy.click()
        expect(copy).to_have_text('已复制')
        assert page.evaluate('_nativeClipboard.readText()').replace('\r\n','\n') == first+'\n\n'+second
        page.evaluate("""async () => {
            Object.defineProperty(navigator,'clipboard',{configurable:true,value:_nativeClipboard});
            messages[0].steps=[{kind:'think',text:'',mid:900002}];
            const promise=copyProcThinking(document.querySelector('.proc-copy'),900001);
            _lastRenderSig='';render();
            await promise;
        }""")
        assert page.evaluate('_nativeClipboard.readText()').replace('\r\n','\n') == second
        page.evaluate("""async () => {
            await _nativeClipboard.writeText('SWITCH_SENTINEL');
            messages[0].steps=[{kind:'think',text:'',mid:900002}];
            messages[0].open=false;
            _lastRenderSig='';render();
            const promise=copyProcThinking(document.querySelector('.proc-copy'),900001);
            switchSeq++;
            await promise;
        }""")
        assert page.evaluate('_nativeClipboard.readText()') == 'SWITCH_SENTINEL'
        page.evaluate("""() => {
            Object.defineProperty(navigator,'clipboard',{configurable:true,value:_nativeClipboard});
            messages=[{type:'proc',role:'ai',uid:900003,ts:2,open:true,live:true,working:true,thinking:'LIVE_SNAPSHOT',steps:[]}];
            _lastRenderSig='';render();
        }""")
        page.locator('.proc-copy').click()
        expect(page.locator('.proc-copy')).to_have_text('已复制')
        assert page.evaluate('navigator.clipboard.readText()') == 'LIVE_SNAPSHOT'
        assert not errors, errors
        result={'checks':['full_lazy_history','copy_without_collapse','select_and_keyboard_copy','clipboard_fallback','same_view_rerender_during_copy','view_switch_aborts_copy','live_snapshot'],'page_errors':errors}
        if captured and captured.get('thinking_steps'):
            page.evaluate("""data=>{
                messages=groupProcess([
                    {role:'you',id:data.user_message_id,ts:data.user_message_ts},
                    {type:'proc',steps:[{kind:'tool',mid:data.assistant_message_id-1,name:'fixture'}]},
                    {role:'ai',id:data.assistant_message_id,final_answer:true,text:data.response},
                    {type:'proc',steps:data.thinking_steps.map(s=>({kind:'think',mid:s.mid,text:''}))}
                ]);
                _lastRenderSig='';render();
            }""",captured)
            assert page.locator('.row.proc').count()==1
            page.locator('.proc-copy').first.click()
            expect(page.locator('.proc-copy').first).to_have_text('已复制')
            expected='\n\n'.join(s['text'] for s in captured['thinking_steps'])
            assert page.evaluate('_nativeClipboard.readText()').replace('\r\n','\n')==expected
            result['checks'].append('captured_live_fragments_after_answer_and_lazy_load')
        (out/'thinking-copy.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
        print(json.dumps(result))
    finally:
        page.evaluate('text=>_nativeClipboard.writeText(text)', original)
        browser.close()
