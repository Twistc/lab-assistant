/* Local intelligence controls. Every async render is pinned to its topic/open sequence. */
(() => {
  'use strict';
  const escape = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const label = {running:'执行中', done:'已结束', partial:'待继续', failed:'失败', interrupted:'中断', cancelled:'已取消',
    basic_pass:'基础检查通过', contract_pass:'已登记标准通过', invalid_contract:'清单配置错误', unverified:'未完整验收', not_applicable:'无文件验收', disabled:'已关闭', reviewed:'已完成语义审阅', needs_revision:'证据不足，需修订',
    candidate:'待审核', active:'已启用', retired:'已停用', inactive:'未启用'};
  const reason = {finalization_stage:'按收尾阶段选择',failure_escalation:'失败后升级',stage_and_difficulty:'按任务难度与阶段选择',disabled:'已关闭',
    uncertain_keep_current:'信息不足，保留原模型',unconfigured_keep_current:'未配置候选，保留原模型',
    capability_or_context_mismatch:'能力或上下文不匹配',missing_credentials:'候选缺少凭据',shadow_only:'观察模式，保留原模型',
    candidate_fallback:'候选不可用，已自动回退',failed_in_request:'本轮已失败，跳过该模型',sensitive_context:'敏感内容保留在原供应商'};
  const decisionStatus={ok:'判断已返回',disabled:'未启用',missing_key:'未配置密钥',fallback:'服务异常，已回退',
    cancelled:'已取消',sensitive_input_skipped:'敏感内容未发送至 Jev',generation_budget_reserved:'优先保留回答预算',rules_sufficient:'规则已明确，无需额外调用'};
  const choiceLabel={general:'日常伙伴',engineer:'工程搭档',researcher:'学术研究员',everyday:'轻事务助理',
    simple:'简单',complex:'复杂',uncertain:'不确定',relevant:'相关',irrelevant:'不相关'};
  const dialog = document.createElement('dialog');
  dialog.id = 'intelligence-dialog';
  dialog.setAttribute('aria-label', '智能策略');
  document.body.append(dialog);
  const button = document.createElement('button');
  button.id = 'pa-intelligence-button';
  button.textContent = '智能策略';
  document.querySelector('.pa-actions')?.append(button);
  let generation = 0, boundTopic = '', tab = 'runs', state, config;
  const topic = () => window.currentTopic?.id || '';
  const valid = ticket => ticket === generation && boundTopic === topic() && dialog.open;
  const note = text => { const el = dialog.querySelector('.ix-notice'); if (el) el.textContent = text; };
  async function api(path, body, tid = boundTopic) {
    const url = '/api/intelligence/' + path + (body === undefined ? (path.includes('?') ? '&' : '?') + 'topic_id=' + encodeURIComponent(tid) : '');
    const res = await fetch(url, body === undefined ? {} : {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({...body, topic_id:tid})});
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || '操作失败');
    return data;
  }
  function shell() {
    dialog.innerHTML = `<div class="ix-heading"><div><h2>智能策略</h2><p>按需选择模型，检查交付结果，积累经过审核的方法。</p></div><button id="ix-close">关闭</button></div>
      <nav class="ix-tabs" aria-label="智能策略分类">${[['runs','执行记录'],['config','策略配置'],['notes','经验库'],['prompts','提示词版本']].map(([id,title])=>`<button data-tab="${id}" aria-pressed="${tab===id}">${title}</button>`).join('')}</nav>
      <div class="ix-notice" role="status"></div><div id="ix-content"></div>`;
    dialog.querySelector('#ix-close').onclick = () => dialog.close();
    dialog.querySelectorAll('[data-tab]').forEach(b => b.onclick = () => {tab=b.dataset.tab; refresh();});
  }
  async function refresh() {
    const ticket = ++generation, tid = boundTopic;
    shell(); note('正在读取…');
    try {
      const result = await Promise.all([api('state', undefined, tid), api('config', undefined, tid)]);
      if (!valid(ticket)) return;
      [state, config] = result; note(''); render();
    } catch (e) { if (valid(ticket)) note(e.message); }
  }
  async function action(control, work) {
    const ticket = generation;
    control.disabled = true;
    try { await work(); if (valid(ticket)) await refresh(); }
    catch (e) { if (valid(ticket)) note(e.message); }
    finally { if (control.isConnected) control.disabled = false; }
  }
  button.onclick = async () => {
    if (!topic()) await window.newTopic();
    if (!topic()) return;
    boundTopic = topic(); dialog.showModal(); refresh();
  };
  dialog.addEventListener('close', () => {generation++;});
  setInterval(() => {if (dialog.open && topic() !== boundTopic) dialog.close();}, 350);
  function render() {
    const box = dialog.querySelector('#ix-content');
    if (tab === 'config') return renderConfig(box);
    if (tab === 'notes') return renderNotes(box);
    if (tab === 'prompts') return renderPrompts(box);
    box.innerHTML = `<p class="ix-help">当前对话最近 40 次运行。基础检查通过不等于全部需求完成；未配置价格时费用显示未知。</p>` +
      (state.runs.length ? state.runs.map(r => `<details class="ix-card" data-run="${escape(r.id)}"><summary><strong>${escape(new Date(r.created*1000).toLocaleString())}</strong><span>${escape(label[r.status]||r.status)}</span><span class="ix-badge">${escape(label[r.report?.verification?.status]||r.report?.verification?.status||'未验收')}</span></summary><div class="ix-run-detail">展开查看决策与验收记录</div></details>`).join('') : '<p class="ix-empty">开始一段对话后，这里会记录模型选择和验收结果。</p>');
    box.querySelectorAll('[data-run]').forEach(el => el.addEventListener('toggle', async () => {
      if (!el.open || el.dataset.loaded) return;
      const ticket = generation;
      const load = async (previous = null) => {
      try {
        const params = new URLSearchParams({id: el.dataset.run});
        if (previous) {
          params.set('snapshot', previous.snapshot);
          params.set('events_before', previous.pages.events.next_before || 0);
          params.set('traces_before', previous.pages.traces.next_before || 0);
        }
        const r = await api('run?' + params);
        if (previous) {
          r.events = [...r.events, ...previous.events];
          r.traces = [...r.traces, ...previous.traces];
        }
        if (!valid(ticket) || !el.isConnected) return;
        el.dataset.loaded = '1';
        const calls = r.events.filter(e=>e.kind==='model_call').map(e=>e.data);
        const decisions = r.events.filter(e=>e.kind==='decision'||e.kind==='quality_decision').map(e=>e.data);
        const v = r.report.verification || {};
        const more = Object.values(r.pages || {}).some(p => p.has_more);
        el.querySelector('.ix-run-detail').innerHTML = `<p>已显示 ${r.events.length}/${r.pages?.events?.total ?? r.events.length} 条事件、${r.traces?.length || 0}/${r.pages?.traces?.total ?? 0} 条调试记录。${more ? '当前为较新的记录。' : ''}</p>${more ? '<button class="ix-load-history">加载更早记录</button>' : ''}<p>外部请求 ${r.usage_summary?.external_requests ?? '—'} 次 · 本地缓存 ${r.usage_summary?.local_cache_hits ?? '—'} 次 · 用量未知 ${r.usage_summary?.missing_usage_calls ?? '—'} 次</p><p>配置版本 ${escape(r.report.config_revision ?? '—')} · 文件返工反馈 ${escape(r.report.repairs ?? 0)} 次 · 证据修订反馈 ${escape(r.report.quality_repairs ?? 0)} 次 · 缺失交付物反馈 ${escape(r.report.requirement_repairs ?? 0)} 次</p>`+
          decisions.map(d=>`<p>Jev${d.stage==='search'?' · 搜索相关性':''}：${escape(decisionStatus[d.status]||d.status)}${d.reason ? ' · '+escape(d.reason):''}</p>${Object.entries(d.answers||{}).map(([k,a])=>`<small>${k==='role'?'角色建议':k==='relevance'?'结果相关性':'复杂度'}：${escape(choiceLabel[a.choice]||a.choice)} · 置信度 ${Math.round(a.confidence*100)}%${a.accepted?'':' · 未采用，继续原策略'}</small>`).join('')}`).join('')+
          (v.automatic_requirements?.length?`<details><summary>从原要求自动提取的检查</summary><pre class="ix-method">${escape(JSON.stringify(v.automatic_requirements,null,2))}</pre></details>`:'')+
          (v.evidence&&v.evidence.status!=='not_applicable'?`<details><summary>事实依据审阅 · ${escape(label[v.evidence.status]||v.evidence.status)}</summary><pre class="ix-method">${escape(JSON.stringify(v.evidence,null,2))}</pre></details>`:'')+
          r.events.filter(e=>e.kind==='search_progress'||e.kind==='search_stopped').map(e=>`<details><summary>搜索进展 · ${escape(e.data.status||'停止重复搜索')}</summary><pre class="ix-method">${escape(JSON.stringify(e.data,null,2))}</pre></details>`).join('')+
          calls.map(c=>`<div class="ix-call"><strong>${escape(c.model)}</strong><span>${escape(reason[c.reason]||c.reason)} · ${escape(c.elapsed_ms)} ms</span>${(c.fallbacks||[]).map(f=>`<small>${escape(f.tier)}：${escape(reason[f.reason]||f.reason)}</small>`).join('')}<small>输入 ${escape(c.input_tokens ?? '未知')} / 输出 ${escape(c.output_tokens ?? '未知')} tokens · ${LabMoney.format(c.cost,c.currency,6,'人民币费用未知')}${c.error?' · 调用失败':''}</small></div>`).join('')+
          (r.contracts?.length?`<details><summary>查看已登记的验收标准</summary><pre class="ix-method">${escape(JSON.stringify(r.contracts,null,2))}</pre></details>`:'')+
          (r.contract_history?.length?`<details><summary>清单版本与纠错记录</summary>${r.contract_history.map(h=>`<p>${escape(h.path)} · v${escape(h.version)} · ${escape(h.reason)}</p><pre class="ix-method">${escape(JSON.stringify(h.spec,null,2))}</pre>`).join('')}</details>`:'')+
          `<details class="ix-traces"><summary>逐轮调试 · 接口返回的完整推理与输出（${r.traces?.length||0} 轮）</summary><p class="ix-help">这里显示服务实际返回的内容。工具语法文本仅供查看，不会执行；未开启记录的历史轮次无法补回。</p>${(r.traces||[]).map(t=>`<article class="ix-card"><strong>第 ${escape(t.call)} 次调用 · ${escape(t.model)} · ${t.stage==='finalize'?'收尾':'执行'}</strong><p>结束原因 ${escape(t.finish_reason)} · ${t.tools_available?'可调用工具':'已禁用工具'}${t.markup_blocked?' · 内部工具文本已拦截':''}</p><details open><summary>接口推理内容 · ${t.reasoning?.length||0} 字符</summary><pre class="ix-method ix-trace-text">${escape(t.reasoning|| (t.reasoning_requested?'接口未返回推理内容':'本次未请求推理内容'))}</pre></details><details><summary>接口正文（完整）</summary><pre class="ix-method ix-trace-text">${escape(t.content||'（空）')}</pre></details><details><summary>结构化工具调用与预算</summary><pre class="ix-method">${escape(JSON.stringify({tool_calls:t.tool_calls,usage:t.usage,budget:t.budget},null,2))}</pre></details></article>`).join('')||'<p>本轮没有逐轮调试记录；请先在策略配置中开启，新请求才会记录。</p>'}</details>`+
          r.events.filter(e=>e.kind==='contract_rejected').map(e=>`<p>未登记的清单：${escape(e.data.error)}</p>`).join('')+
          `<p>${escape(v.coverage||'')}</p>`+(v.files||[]).map(f=>`<div class="ix-call"><strong>${escape(f.path)} · ${escape(label[f.status]||f.status)}</strong><p>${escape((f.errors||[]).join('；')||(f.checks||[]).join('；'))}</p><p>${escape((f.warnings||[]).join('；'))}</p><small>${escape((f.limitations||[]).join('；'))}</small></div>`).join('');
        const older = el.querySelector('.ix-load-history');
        if (older) older.onclick = async () => {
          older.disabled = true;
          await load(r);
          if (older.isConnected) older.disabled = false;
        };
      } catch(e) { if(valid(ticket)) note(e.message); }
      };
      await load();
    }));
  }
  function input(labelText, name, value, type='text', extra='') {
    return `<label>${labelText}<input name="${name}" type="${type}" value="${escape(value)}" ${extra}></label>`;
  }
  function modelFields(name, title) {
    const s=config[name];
    return `<fieldset><legend>${title}</legend><p class="ix-help">${name==='economy'?'用于短问答、改写和独立摘要；不可用时回退普通模型。':'模型留空时继续使用原模型。'}地址与供应商相同时可复用原凭据。${s.has_api_key?'已配置独立密钥。':'未配置独立密钥。'}</p>${name==='economy'?'<button type="button" id="ix-qwen-preset">填入千问 Flash 推荐配置</button><p class="ix-help">需要阿里云百炼北京地域的 API Key，也可设置 DASHSCOPE_API_KEY 环境变量。留空可继续使用 DeepSeek。填入预设会清除本档旧密钥，避免发送给另一供应商。</p>':''}<div class="ix-grid">
      ${input('模型名称',name+'.model',s.model)}${input('供应商标识',name+'.provider',s.provider)}
      ${input('接口地址',name+'.base_url',s.base_url)}${input('API Key（空白保留）',name+'.api_key','', 'password','autocomplete="new-password"')}
      ${input('密钥环境变量',name+'.api_key_env',s.api_key_env)}
      <label>协议<select name="${name}.protocol"><option value="openai" ${s.protocol==='openai'?'selected':''}>OpenAI 兼容</option><option value="anthropic" ${s.protocol==='anthropic'?'selected':''}>Anthropic</option></select></label>
      ${input('上下文容量',name+'.context_window',s.context_window,'number','min="1024" max="2000000"')}
      ${input('单次最大输出',name+'.max_tokens',s.max_tokens,'number','min="128" max="65536"')}
      ${input('每百万输入价格（元，可空）',name+'.input_price',LabMoney.amount(s.input_price,s.currency)??'','number','min="0" step="any"')}
      ${input('每百万输出价格（元，可空）',name+'.output_price',LabMoney.amount(s.output_price,s.currency)??'','number','min="0" step="any"')}
      <input type="hidden" name="${name}.currency" value="CNY"><p class="ix-help">价格统一使用人民币。未配置人民币价格时，费用显示未知。</p>
      </div><div class="ix-checks"><label><input type="checkbox" name="${name}.tools" ${s.tools?'checked':''}>支持工具调用</label><label><input type="checkbox" name="${name}.vision" ${s.vision?'checked':''}>支持图片</label><label><input type="checkbox" name="${name}.clear_api_key">清除已保存密钥</label></div></fieldset>`;
  }
  function renderConfig(box) {
    box.innerHTML = `<form id="ix-config-form"><label>模型路由模式<select name="routing"><option value="off">关闭，使用原模型</option><option value="shadow">观察，只记录建议</option><option value="active">启用，按能力与任务选择</option></select></label>
      <p class="ix-help">配置在下一轮生效。观察模式不切换生成模型；Jev 开关独立控制，启用后会调用其 API。</p>
      <fieldset><legend>本地调试</legend><label class="ix-check"><input type="checkbox" name="debug.enabled" ${config.debug.enabled?'checked':''}>记录每轮接口返回的完整推理与输出</label><label class="ix-check"><input type="checkbox" name="debug.request_reasoning" ${config.debug.request_reasoning?'checked':''}>请求 DeepSeek 返回推理内容</label><p class="ix-help">开启记录后在执行记录展开“逐轮调试”。推理会消耗本轮输出和预算；只记录接口返回的内容，无法读取未返回的内部状态。关闭后新请求不再记录，已有记录保留。</p></fieldset>
      <fieldset><legend>Jev 快速判断</legend><label class="ix-check"><input type="checkbox" name="jev.enabled" ${config.jev.enabled?'checked':''}>启用 Jev（${config.jev.has_api_key?'已配置密钥':'尚未配置密钥'}）</label><div class="ix-grid">
      ${input('模型版本','jev.model',config.jev.model)}${input('API 地址','jev.base_url',config.jev.base_url)}
      ${input('API Key（空白保留）','jev.api_key','', 'password','autocomplete="new-password"')}
      ${input('密钥环境变量','jev.api_key_env',config.jev.api_key_env)}
      ${input('最低置信度','jev.min_confidence',config.jev.min_confidence,'number','min="0.5" max="1" step="0.01"')}
      ${input('候选概率最小间隔','jev.min_margin',config.jev.min_margin,'number','min="0" max="1" step="0.01"')}
      ${input('超时秒数','jev.timeout',config.jev.timeout,'number','min="0.2" max="10" step="0.1"')}
      </div><label class="ix-check"><input type="checkbox" name="jev.clear_api_key">清除已保存的 Jev 密钥</label></fieldset>
      ${config.economy?modelFields('economy','低成本模型（可选）'):'<p class="ix-help">重启本地服务后可配置低成本模型。</p>'}${modelFields('fast','普通执行模型')}${modelFields('strong','复杂任务与审阅模型')}
      <fieldset><legend>资料与执行质量</legend><label class="ix-check"><input type="checkbox" name="quality.enabled" ${config.quality.enabled?'checked':''}>搜索进展控制与资料型文档证据审阅</label>
      ${input('本轮最多搜索次数','quality.max_searches',config.quality.max_searches,'number','min="2" max="20"')}
      ${input('连续无新增来源的停止阈值','quality.max_stalled_searches',config.quality.max_stalled_searches,'number','min="1" max="5"')}
      ${input('最多事实审阅次数','quality.max_reviews',config.quality.max_reviews,'number','min="1" max="3"')}
      <p class="ix-help">审阅与判断计入同一请求预算；证据不足会明确标记，模型审阅不能保证事实绝对正确。</p></fieldset>
      <fieldset><legend>交付与经验</legend><label class="ix-check"><input type="checkbox" name="verification.enabled" ${config.verification.enabled?'checked':''}>自动检查本轮文件</label>
      ${input('最多自动返工次数','verification.repair_attempts',config.verification.repair_attempts,'number','min="0" max="2"')}
      <label class="ix-check"><input type="checkbox" name="experience.enabled" ${config.experience.enabled?'checked':''}>读取审核通过的角色经验</label>
      ${input('每轮最多读取经验数','experience.max_items',config.experience.max_items,'number','min="0" max="6"')}</fieldset>
      <button class="ix-primary" type="submit">保存策略</button></form>`;
    const form = box.querySelector('form'); form.elements.routing.value = config.routing;
    const presetButton = form.querySelector('#ix-qwen-preset');
    if(presetButton) presetButton.onclick = () => {
      const preset = {model:'qwen3.7-flash',provider:'dashscope',base_url:'https://dashscope.aliyuncs.com/compatible-mode/v1',
        api_key:'',api_key_env:'DASHSCOPE_API_KEY',protocol:'openai',context_window:32768,max_tokens:2048,input_price:0.2,output_price:0.8,tools:true,vision:false,clear_api_key:true};
      for (const [key,value] of Object.entries(preset)) {
        const field=form.elements['economy.'+key]; if(field.type==='checkbox') field.checked=value; else field.value=value;
      }
      note('千问推荐配置已填入；请填写百炼 Key 后保存。未填写时自动回退 DeepSeek。');
    };
    form.onsubmit = event => {event.preventDefault(); action(event.submitter, async()=>{
      const patch = {routing:form.elements.routing.value, fast:{}, strong:{}, jev:{}, verification:{}, experience:{}, debug:{}, quality:{}};
      if(config.economy) patch.economy={};
      for (const field of form.elements) {
        if (!field.name.includes('.')) continue;
        const [section, key] = field.name.split('.');
        patch[section][key] = field.type==='checkbox' ? field.checked : field.type==='number' ? (field.value===''?null:Number(field.value)):field.value;
      }
      // A newly entered credential replaces the cleared preset credential.
      if(patch.economy?.api_key) patch.economy.clear_api_key=false;
      await api('config', {config:patch, expected_revision:config.revision});
    });};
  }
  function renderNotes(box) {
    const eligible = state.runs.filter(r=>['basic_pass','contract_pass'].includes(r.report?.verification?.status));
    box.innerHTML = `<p class="ix-help">候选不会自动进入聊天。审核方法的适用条件和限制后再启用；默认仅当前伙伴使用。</p>
      <details class="ix-card"><summary>从通过验收的任务整理经验</summary><form id="ix-note-form"><label>验证记录<select name="run" required>${eligible.map(r=>`<option value="${escape(r.id)}">${escape(new Date(r.created*1000).toLocaleString())} · ${escape(label[r.report.verification.status])}</option>`).join('')}</select></label>
      ${input('经验标题','title','', 'text','required maxlength="120"')}<label>适用条件、步骤、验证与限制<textarea name="content" required maxlength="1600" rows="5"></textarea></label>
      ${input('标签（逗号分隔）','tags','')}<label>使用范围<select name="scope"><option value="agent">当前伙伴独享</option><option value="project">当前项目</option><option value="global">所有伙伴共享（勿包含私密信息）</option></select></label>
      <button type="submit" ${eligible.length?'':'disabled'}>保存待审核候选</button></form></details>`+
      (state.notes.length ? state.notes.map(n=>`<article class="ix-card" data-note="${escape(n.id)}"><strong>${escape(n.title)}</strong><span class="ix-badge">${escape(n.expired?'已过期':label[n.status])} · v${escape(n.version)}</span><small>${escape(n.scope)}</small><p class="ix-method">${escape(n.content)}</p><small>${escape(n.tags.join(' · '))}</small>
      <p class="ix-help">证据：${escape(label[n.evidence.status]||n.evidence.status)} · 关联经验 ${(n.links||[]).length} 条</p>
      <details><summary>有效期与替代关系</summary><label>启用至（留空表示长期有效）<input type="datetime-local" data-expiry></label><label>启用时替代同范围的旧经验<select data-supersedes><option value="">不替代</option>${state.notes.filter(x=>x.id!==n.id&&x.scope===n.scope&&x.status!=='retired').map(x=>`<option value="${escape(x.id)}">${escape(x.title)}</option>`).join('')}</select></label><button data-review="active">应用有效期与替代</button></details>
      <div class="ix-checks">${n.status!=='active'||n.expired?'<button data-review="active" data-approve>审核并启用</button>':''}${n.status!=='retired'?'<button data-review="retired">停用</button>':''}<button data-history>修订记录</button></div></article>`).join(''):'<p class="ix-empty">还没有经验。助手可在验收后提议，也可由你从任务记录整理。</p>');
    box.querySelector('form').onsubmit=e=>{e.preventDefault();const form=e.currentTarget;action(e.submitter,()=>api('experience/propose',{
      run_id:form.elements.run.value,title:form.elements.title.value,content:form.elements.content.value,
      tags:form.elements.tags.value.split(/[,，]/).map(x=>x.trim()).filter(Boolean),scope:form.elements.scope.value}));};
    box.querySelectorAll('[data-note]').forEach(el=>{
      const n=state.notes.find(x=>x.id===el.dataset.note);
      const expiry=el.querySelector('[data-expiry]');
      if(n.expires&&!n.expired){const d=new Date(n.expires*1000);expiry.value=new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16);}
      el.querySelectorAll('[data-review]').forEach(b=>b.onclick=()=>action(b,()=>api('experience/review',{
        id:n.id,expected_revision:n.version,status:b.dataset.review,
        expires:b.dataset.review==='active'&&expiry.value?new Date(expiry.value).getTime()/1000:null,
        supersedes:b.dataset.review==='active'?el.querySelector('[data-supersedes]').value:''})));
      el.querySelector('[data-history]').onclick=async()=>{
        const ticket=generation;
        try {const r=await api('experience/history?id='+encodeURIComponent(n.id));if(valid(ticket)) note(r.history.map(x=>`v${x.version}：${label[x.status]||x.status} · ${new Date(x.updated*1000).toLocaleString()}`).join('\n'));}
        catch(e){if(valid(ticket))note(e.message);}
      };
    });
  }
  function renderPrompts(box) {
    box.innerHTML = `<p class="ix-help">GEPA 在独立样例上优化工作方法。只有通过评测门槛的候选可启用，运行中的对话保持原版本。评测范围为交付规划，不代表整体任务成功率。</p><button id="ix-prompt-reset">恢复原有角色提示词</button>`+
      (state.prompts.length ? state.prompts.map(p=>`<article class="ix-card"><strong>${escape(p.id)}</strong><span class="ix-badge">${escape(label[p.status]||p.status)}</span><p class="ix-method">${escape(p.content)}</p><p>验证集 ${escape(p.report.validation_before)} → ${escape(p.report.validation_after)} · 独立测试 ${escape(p.report.test_before)} → ${escape(p.report.test_after)}</p><p class="ix-help">${p.report.demo?'模拟流程检查，不可启用':escape(p.report.scope||'')}</p><button data-prompt="${escape(p.id)}" ${p.report.eligible&&p.status!=='active'?'':'disabled'}>${p.status==='active'?'当前使用':'启用此版本'}</button></article>`).join(''):'<p class="ix-empty">还没有离线评测候选。完成 GEPA 评测后，可在这里查看、启用或回滚。</p>');
    box.querySelector('#ix-prompt-reset').onclick=e=>action(e.target,()=>api('prompts/activate',{id:''}));
    box.querySelectorAll('[data-prompt]').forEach(b=>b.onclick=()=>action(b,()=>api('prompts/activate',{id:b.dataset.prompt})));
  }
})();
