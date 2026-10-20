const test = require("node:test");
const assert = require("node:assert/strict");
const { dedupe, requestId, contains } = require("../public/chat_identity.js");
const fs = require("node:fs");
const vm = require("node:vm");

function processGrouping() {
  const html = fs.readFileSync(require.resolve("../public/index.html"), "utf8");
  const start = html.indexOf("function _fixToolStep(sp)");
  const end = html.indexOf("function _seenKey(", start);
  const context = {ChatIdentity: require("../public/chat_identity.js")};
  vm.createContext(context);
  vm.runInContext(html.slice(start, end), context);
  return context.groupProcess;
}

test("polling overlapping history never duplicates tools already folded into process bubbles", () => {
  const group = processGrouping();
  const tools = [
    {type:"tool", id:36, name:"write_file", args:{tool_call_id:"call-1"}, ts:100},
    {type:"tool", id:37, name:"run_python", args:{tool_call_id:"call-2"}, ts:101},
  ];
  let messages = group(dedupe(tools));
  for (let poll = 0; poll < 5; poll++) {
    messages = group(dedupe(messages.concat(tools)));
    assert.equal(messages.flatMap(m => m.steps || []).length, 2);
  }
  assert.equal(messages[0].steps[0].mid, 36);
});

test("legacy cached steps merge with fresh history but distinct executions survive", () => {
  const group = processGrouping();
  const legacy = {type:"proc", ts:100, steps:[
    {kind:"tool", name:"run_python", args:{tool_call_id:"reused-call"}, ts:100},
    {kind:"tool", name:"run_python", args:{tool_call_id:"reused-call"}, ts:100},
  ]};
  const result = group(dedupe([legacy,
    {type:"tool", id:1, name:"run_python", args:{tool_call_id:"reused-call"}, ts:100},
    {type:"tool", id:2, name:"run_python", args:{tool_call_id:"reused-call"}, ts:200},
  ]));
  assert.equal(result.flatMap(m => m.steps || []).length, 2);
  assert.equal(result[0].steps[0].mid, 1);
});

test("process narration sharing a request ID does not erase the final answer", () => {
  assert.equal(dedupe([
    {role:"ai", id:1, request_id:"r", process:true, text:"Working"},
    {role:"ai", id:2, request_id:"r", final_answer:true, text:"Done"},
  ]).length, 2);
});

test("equal replies in different turns and near-identical timestamps remain visible", () => {
  const list = [
    { role: "you", text: "你好", id: 1, request_id: "r1", ts: 1 },
    { role: "ai", text: "你好！", id: 2, request_id: "r1", ts: 1.01 },
    { role: "you", text: "你好", id: 3, request_id: "r2", ts: 1.02 },
    { role: "ai", text: "你好！", id: 4, request_id: "r2", ts: 1.03 },
  ];
  assert.equal(dedupe(list).length, 4);
});

test("polling and POST copies of one reply merge by database ID", () => {
  const result = dedupe([
    { role: "ai", id: 12, request_id: "r", text: "saved", ts: 5 },
    { role: "ai", id: 12, request_id: "r", text: "saved", ts: 5 },
  ]);
  assert.equal(result.length, 1);
});

test("optimistic user message acquires the server ID without clock-based matching", () => {
  const result = dedupe([
    { role: "you", request_id: "r", text: "hello", ts: 100, uid: 8 },
    { role: "you", request_id: "r", id: 42, text: "hello", ts: 10 },
    { role: "you", id: 42, text: "hello", ts: 10 },
  ]);
  assert.equal(result.length, 1);
  assert.equal(result[0].id, 42);
  assert.equal(result[0].uid, 8);
  assert.equal(result[0].ts, 10);
});

test("long shared prefixes and legacy repeated texts are never conflated", () => {
  assert.equal(dedupe([
    { role: "ai", text: "x".repeat(100) + "A", ts: 1 },
    { role: "ai", text: "x".repeat(100) + "B", ts: 1 },
    { role: "ai", text: "x".repeat(100) + "A", ts: 1.01 },
  ]).length, 3);
});

test("live process records do not replace persisted messages", () => {
  const result = dedupe([
    { role: "ai", type: "proc", live: true, working: true, ts: 1 },
    { role: "ai", type: "proc", live: true, working: true, ts: 1 },
    { role: "ai", id: 12, request_id: "r", text: "saved", ts: 1 },
  ]);
  assert.equal(result.length, 3);
});

test("each deliberate send gets a fresh request ID", () => {
  const ids = new Set(Array.from({ length: 200 }, () => requestId()));
  assert.equal(ids.size, 200);
  assert.ok([...ids].every((id) => /^[A-Za-z0-9_.:-]{1,128}$/.test(id)));
});

test("background sync identifies an unseen equal reply by its identity", () => {
  const messages = [{ role: "ai", id: 2, request_id: "r1", text: "same reply", ts: 1 }];
  assert.equal(contains(messages, { role: "ai", id: 4, request_id: "r2", text: "same reply", ts: 2 }), false);
  assert.equal(contains(messages, { role: "ai", id: 2, text: "same reply", ts: 1 }), true);
  assert.equal(contains(messages, { role: "ai", request_id: "r1", text: "same reply", ts: 9 }), true);
  assert.equal(contains(messages, { role: "you", request_id: "r1", text: "same reply", ts: 1 }), false);
});

test("live reasoning pieces and final history merge exactly once by database identity", () => {
  const fs = require('node:fs'), vm = require('node:vm');
  const src = fs.readFileSync(require('node:path').join(__dirname, '../public/index.html'), 'utf8');
  const context = {ChatIdentity: require('../public/chat_identity.js')};
  vm.createContext(context);
  vm.runInContext(src.slice(src.indexOf('function _fixToolStep('), src.indexOf('function _seenKey(')), context);
  const first = {kind:'think',mid:459,text:'first call'};
  const last = {kind:'think',mid:481,text:'last call'};
  const input = [{role:'you',id:458,ts:1}, {type:'proc',steps:[first,last],ts:2},
    {role:'ai',id:481,final_answer:true,text:'done',ts:3},
    {role:'ai',id:481,final_answer:true,text:'done',thinking:'last call',has_thinking:true,ts:3}];
  let output = context.groupProcess(dedupe(input));
  output = context.groupProcess(output);
  const steps = output.filter(m=>m.type==='proc').flatMap(m=>m.steps).filter(s=>s.kind==='think');
  assert.equal(steps.length,2);
  assert.equal(steps.map(s=>s.text).join('\n'), 'first call\nlast call');
  assert.equal(output.filter(m=>m.role==='ai').length,1);
});

test("partial history tail received before the complete POST keeps reasoning in call order", () => {
  const group = processGrouping();
  const result = group([
    {role:'you',id:1,request_id:'r'},
    {type:'proc',steps:[{kind:'think',mid:9,text:'last'}]},
    {type:'proc',steps:[{kind:'think',mid:3,text:'first'},{kind:'think',mid:9,text:'last'}]},
    {role:'ai',id:9,final_answer:true,text:'done',thinking:'last',has_thinking:true},
  ]);
  assert.equal(result.filter(m=>m.type==='proc').flatMap(m=>m.steps).map(s=>s.text).join(','),'first,last');
});

test("polling final reply before POST does not leave thinking stranded below the answer", () => {
  const identity = require('../public/chat_identity.js'), group = processGrouping();
  const process = {type:'proc',steps:[{kind:'think',mid:4,text:'one'},{kind:'think',mid:8,text:'two'}]};
  const reply = {role:'ai',id:9,request_id:'r',final_answer:true,text:'answer'};
  const messages = [{role:'you',id:3},{type:'proc',steps:[{kind:'tool',mid:5,name:'search'}]},reply,process];
  const result = group(identity.placeProcessBeforeReply(messages,process,reply));
  assert.equal(result.filter(m=>m.type==='proc').length,1);
  assert.equal(result.at(-1).id,9);
  assert.equal(result[1].steps.filter(s=>s.kind==='think').map(s=>s.text).join(','),'one,two');
});

test("late process fragments normalize on every sync without crossing the next user turn", () => {
  const group=processGrouping();
  const reply={role:'ai',id:27,final_answer:true,text:'done'};
  const process={type:'proc',steps:[{kind:'think',mid:4,text:'full history'}]};
  const result=group([{role:'you',id:3},{type:'proc',steps:[{kind:'tool',mid:26,name:'write'}]},reply,process]);
  assert.equal(result.filter(m=>m.type==='proc').length,1);
  assert.equal(result.at(-1).id,27);
  assert.equal(result[1].steps.filter(s=>s.kind==='think')[0].text,'full history');
  const next=group([reply,{role:'you',id:28},process]);
  assert.equal(next[0].id,27);
  assert.equal(next[1].id,28);
});
