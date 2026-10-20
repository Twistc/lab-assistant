/* Persistent decisions, independent child work, and origin-bound result notices. */
(() => {
  "use strict";
  const esc = (value) => String(value ?? "").replace(/[&<>"']/g,
    (c) => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[c]);
  const current = () => window.currentTopic?.id || "";
  const statuses = {offered:"待你选择", queued:"排队中", preparing:"准备中", running:"进行中", cancelling:"取消中",
    succeeded:"已完成", partial:"本轮已暂停 · 需继续", failed:"执行失败", cancelled:"已取消", interrupted:"重启中断", local:"在这里继续", declined:"已略过"};
  const finished = new Set(["succeeded", "partial", "failed", "cancelled", "interrupted"]);
  const dismissalKey = "lab:collaboration-dismissals:v1";
  function readDismissals() {
    try {
      const saved = JSON.parse(localStorage.getItem(dismissalKey) || "{}");
      return Object.fromEntries(Object.entries(saved && typeof saved === "object" && !Array.isArray(saved) ? saved : {})
        .filter(([, state]) => finished.has(state)));
    } catch (_) { return null; }
  }
  let dismissals = readDismissals() || {};
  const dismissalId = (tid, task) => JSON.stringify([tid, task.id]);
  const isDismissed = (tid, task) => finished.has(task.state) && !task.pending_question && dismissals[dismissalId(tid, task)] === task.state;
  const panel = document.createElement("section");
  panel.id = "collaboration-panel";
  panel.setAttribute("aria-label", "协作任务与记忆选择");
  panel.hidden = true;
  document.querySelector("#personal-bar").after(panel);
  const notice = document.createElement("div");
  notice.id = "collaboration-notice";
  notice.setAttribute("role", "status");
  panel.after(notice);
  const button = document.createElement("button");
  button.id = "pa-collaboration-button";
  button.textContent = "后台协作";
  document.querySelector(".pa-actions").prepend(button);
  let observed = "", observedSeq = -1, generation = 0, loading = false, snapshot = null;
  let dialogTopic = "", dialogSeq = -1, dialogRequest = 0, noticeTimer;
  const cards = new Map();

  async function api(path, tid, body) {
    const response = await fetch("/api/personal/" + path + (body === undefined ? "?topic_id=" + encodeURIComponent(tid) : ""),
      body === undefined ? {} : {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({...body, topic_id:tid})});
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "请求失败");
    return data;
  }
  function show(tid, text, duration = 0) {
    if (current() !== tid) return;
    clearTimeout(noticeTimer);
    notice.textContent = text;
    if (duration) noticeTimer = setTimeout(() => { notice.textContent = ""; }, duration);
  }
  function switchView() {
    if (observed === current() && observedSeq === window.switchSeq) return;
    observed = current(); observedSeq = window.switchSeq; generation++;
    panel.replaceChildren(); cards.clear(); snapshot = null;
    panel.hidden = true; clearTimeout(noticeTimer); notice.textContent = "";
    if (dialog.open) dialog.close();
  }
  function card(id, signature, html) {
    let entry = cards.get(id);
    if (!entry) {
      const node = document.createElement("article");
      node.className = "co-card"; node.dataset.id = id;
      entry = {node, signature:""}; cards.set(id, entry); panel.append(node);
    }
    if (signature !== entry.signature) { entry.node.innerHTML = html; entry.signature = signature; }
  }
  function renderSnapshot(data, tid) {
      const seen = new Set();
      for (const decision of data.memory_choices) {
        seen.add(decision.id);
        const p = decision.payload;
        card(decision.id, decision.state, `<strong>这条记忆应该由谁记住？</strong><p>${esc(p.content)}</p>
          <div class="co-actions"><button data-memory="global">公共 · 所有伙伴</button><button data-memory="agent">仅这位伙伴</button>
          ${p.project_scope ? '<button data-memory="project">当前项目</button>' : ""}<button data-memory="skip">暂不保存</button></div>`);
      }
      for (const task of data.tasks.filter((t) => t.state !== "declined" && !isDismissed(tid, t)).slice(0, 10)) {
        seen.add(task.id);
        const q = task.pending_question;
        const signature = JSON.stringify([task.state, task.delivered_message_id, q?.question_id, task.title, task.error, task.target_label]);
        const parent = task.parent_topic_id === tid;
        let body = `<strong>${esc(task.target_label)} · ${esc(statuses[task.state])}</strong><p>${esc(task.title)}</p>`;
        if (task.state === "offered" && parent) {
          body += `<details><summary>审阅或修改交接说明</summary><textarea data-brief maxlength="6000" rows="4" aria-label="交接说明">${esc(task.brief)}</textarea>
            ${task.project_id && data.project?.id === task.project_id ? '<label><input type="checkbox" data-share> 同时共享当前项目的记忆与进度</label>' : ""}</details>
            <p class="co-help">只交接这里的说明。伙伴将在独立对话中工作，你可以继续与主助手聊天。</p>
            <div class="co-actions"><button data-choice="here">当前对话继续</button><button data-choice="delegate" class="co-primary">交给${esc(task.target_label.split(" · ").pop())}</button><button data-choice="dismiss">暂不处理</button></div>`;
        } else {
          if (task.state === "local" && parent) body += '<button data-local>继续在这里执行</button>';
          if (task.error) body += `<p class="co-help">${esc(task.error)}</p>`;
          if (task.state === "succeeded" && !task.delivered_message_id && parent) body += '<p class="co-help">成果已保存，等主助手本轮回复结束后送达。</p>';
          body += '<div class="co-actions">';
          if (task.child_topic_id) body += `<button data-open="${esc(parent ? task.child_topic_id : task.parent_topic_id)}">${parent ? "查看伙伴对话 / 文件" : "回到主对话"}</button>`;
          if (["queued", "preparing", "running"].includes(task.state)) body += '<button data-cancel>取消任务</button>';
          if (finished.has(task.state) && !q) body += '<button data-dismiss class="co-dismiss" title="收起后，可在顶部“后台协作”的任务记录中查看">收起任务卡</button>';
          body += '</div>';
        }
        if (q) {
          body += `<div class="co-question"><strong>伙伴需要你补充</strong><p>${esc(q.question)}</p><div class="co-actions">
            ${(q.options || []).map((opt) => `<button data-answer="${esc(opt)}" data-question="${esc(q.question_id)}">${esc(opt)}</button>`).join("")}</div>
            <input data-answer-text maxlength="4000" aria-label="回答伙伴" placeholder="也可以直接输入回答"><button data-answer-submit data-question="${esc(q.question_id)}">发送给伙伴</button></div>`;
        }
        card(task.id, signature, body);
      }
      for (const [id, entry] of cards) if (!seen.has(id)) { entry.node.remove(); cards.delete(id); }
      panel.hidden = !cards.size;
      renderHistory(data, tid);
  }
  async function refresh() {
    switchView();
    const tid = observed, version = generation, viewSeq = window.switchSeq;
    if (!tid || loading) return;
    loading = true;
    try {
      const data = await api("collaboration", tid);
      if (current() !== tid || version !== generation || window.switchSeq !== viewSeq) return;
      snapshot = data;
      renderSnapshot(data, tid);
    } catch (error) { show(tid, error.message); }
    finally { loading = false; if (current() !== tid) queueMicrotask(refresh); }
  }

  function setDismissed(tid, id, hidden) {
    const task = snapshot?.tasks.find((t) => t.id === id);
    if (!task || !finished.has(task.state) || task.pending_question) return;
    dismissals = readDismissals() || dismissals;
    if (hidden) dismissals[dismissalId(tid, task)] = task.state;
    else delete dismissals[dismissalId(tid, task)];
    let saved = true;
    try { localStorage.setItem(dismissalKey, JSON.stringify(dismissals)); } catch (_) { saved = false; }
    renderSnapshot(snapshot, tid);
    show(tid, saved ? (hidden ? "已收起任务卡，可从顶部“后台协作”的任务记录查看结果或重新显示。" : "任务卡已重新显示。")
      : "本次显示已更新，但浏览器未能保存设置，刷新后可能恢复原样。", saved ? 5000 : 0);
  }

  async function openConversation(tid, seq, target) {
    await window.loadTopics();
    if (current() === tid && window.switchSeq === seq) await window.switchTopic(target);
  }

  function continueHere(tid, task) {
    show(tid, "主助手会在当前对话继续完成任务。");
    // Stable request ID makes a refresh/double click replay the same execution.
    fetch("/api/chat", {method:"POST", headers:{"Content-Type":"application/json"},
      body:JSON.stringify({topic_id:tid, request_id:"local:" + task.id, local_delegation_id:task.id,
        message:"请在当前对话继续完成任务。", attachments:[]})})
      .then(async (response) => { const data = await response.json(); if (!response.ok) throw new Error(data.error || "执行失败");
        if (current() === tid) { await window.loadNewMessages(tid); if (current() === tid) { window.render(); window.saveCache(); } } })
      .catch((error) => show(tid, error.message));
    if (current() === tid) {
      setTimeout(() => { if (current() === tid) window.checkTopicWorking(); }, 150);
    }
  }
  panel.addEventListener("click", async (event) => {
    const button = event.target.closest("button"), article = button?.closest(".co-card");
    if (!button || !article) return;
    if (observed !== current() || observedSeq !== window.switchSeq) { refresh(); return; }
    const tid = observed, seq = window.switchSeq, id = article.dataset.id;
    button.disabled = true;
    try {
      if (button.hasAttribute("data-dismiss")) {
        setDismissed(tid, id, true);
        document.querySelector("#pa-collaboration-button").focus({preventScroll:true});
        return;
      } else if (button.dataset.open) {
        await openConversation(tid, seq, button.dataset.open);
        return;
      } else if (button.dataset.memory) {
        await api("memory/resolve", tid, {id, choice:button.dataset.memory});
        show(tid, button.dataset.memory === "skip" ? "这条信息暂不保存。" : "记忆已保存，后续对话会按所选范围使用。");
      } else if (button.dataset.choice) {
        const task = await api("delegation/decide", tid, {id, choice:button.dataset.choice,
          brief:article.querySelector("[data-brief]").value, share_project:!!article.querySelector("[data-share]")?.checked});
        if (task.state === "local") continueHere(tid, task);
        else show(tid, task.state === "queued" ? "已交给伙伴。你可以继续聊天，完成后会在这个对话收到回报。" : "已略过这次建议。");
      } else if (button.hasAttribute("data-local")) {
        continueHere(tid, snapshot.tasks.find((t) => t.id === id));
      } else if (button.hasAttribute("data-cancel")) {
        await api("delegation/cancel", tid, {id});
      } else if (button.dataset.question) {
        await api("delegation/answer", tid, {id, question_id:button.dataset.question,
          answer:button.dataset.answer || article.querySelector("[data-answer-text]").value});
      }
      await refresh();
    } catch (error) { show(tid, error.message); }
    finally { button.disabled = false; }
  });

  const dialog = document.createElement("dialog");
  dialog.className = "agent-dialog"; dialog.id = "collaboration-dialog";
  dialog.setAttribute("aria-labelledby", "co-dialog-title");
  document.body.append(dialog);
  function renderHistory(data, tid) {
    if (!dialog.open || dialogTopic !== tid || dialogSeq !== window.switchSeq) return;
    const list = dialog.querySelector("[data-task-history]");
    if (!list) return;
    const signature = JSON.stringify(data.tasks.map(task => [task.id, task.state, task.title, task.target_label,
      task.error, task.child_topic_id, task.delivered_message_id, !!task.pending_question, isDismissed(tid, task)]));
    if (list.dataset.signature === signature) return;
    list.dataset.signature = signature;
    list.innerHTML = data.tasks.length ? data.tasks.map(task => {
      const parent = task.parent_topic_id === tid, hidden = isDismissed(tid, task);
      return `<article class="co-history-item" data-task-id="${esc(task.id)}">
        <strong>${esc(task.target_label)} · ${esc(statuses[task.state] || task.state)}${hidden ? '<span class="co-history-muted"> · 卡片已收起</span>' : ""}</strong>
        <p>${esc(task.title)}</p>${task.error ? `<p class="co-help">${esc(task.error)}</p>` : ""}
        ${finished.has(task.state) && parent && !task.delivered_message_id ? '<p class="co-help">成果会在主助手本轮回复结束后送达。</p>' : ""}
        <div class="co-actions">${task.child_topic_id ? `<button data-open="${esc(parent ? task.child_topic_id : task.parent_topic_id)}">${parent ? "查看伙伴对话 / 文件" : "回到主对话"}</button>` : ""}
        ${finished.has(task.state) && !task.pending_question ? `<button data-card-visibility="${hidden ? "show" : "hide"}">${hidden ? "重新显示任务卡" : "收起任务卡"}</button>` : ""}</div></article>`;
    }).join("") : '<p class="ag-help">这个对话还没有协作任务。</p>';
  }
  dialog.addEventListener("click", async event => {
    const control = event.target.closest("[data-card-visibility], [data-open]");
    if (!control) return;
    const tid = dialogTopic, seq = dialogSeq;
    if (current() !== tid || window.switchSeq !== seq) { dialog.close(); return; }
    control.disabled = true;
    try {
      if (control.dataset.cardVisibility) {
        const id = control.closest("[data-task-id]").dataset.taskId;
        setDismissed(tid, id, control.dataset.cardVisibility === "hide");
        [...dialog.querySelectorAll("[data-task-id]")].find(row => row.dataset.taskId === id)
          ?.querySelector("[data-card-visibility]")?.focus({preventScroll:true});
      } else {
        await openConversation(tid, seq, control.dataset.open);
        dialog.close();
      }
    } catch (error) { show(tid, error.message); }
    finally { control.disabled = false; }
  });
  button.onclick = async () => {
    switchView();
    const tid = current(), seq = window.switchSeq, request = ++dialogRequest;
    if (!tid) { notice.textContent = "请先与主助手新建一段对话。"; return; }
    try {
      const [state, catalog, data] = await Promise.all([api("state", tid), api("agents", tid), api("collaboration", tid)]);
      if (current() !== tid || window.switchSeq !== seq || request !== dialogRequest) return;
      dialogTopic = tid; dialogSeq = seq; snapshot = data;
      const available = catalog.agents.filter((a) => a.id !== "general");
      dialog.innerHTML = `<div class="ag-heading"><h2 id="co-dialog-title">后台协作</h2><button type="button" data-close>关闭</button></div>
        <section class="co-history"><h3>任务记录</h3><p class="ag-help">这里展示当前对话最近的协作记录。收起卡片不会删除结果或文件。</p><div data-task-history></div></section>
        ${state.agent.id === "general" ? `<details class="co-offer-form" ${data.tasks.length ? "" : "open"}><summary>请伙伴帮忙 · 新建协作</summary>
        <p class="ag-help">选择伙伴、说明目标。确认后会出现交接卡，你可以审阅再启动。</p><form>
        <label class="ag-field">伙伴<select name="target_agent_id">${available.map((a) => `<option value="${esc(a.id)}">${esc(a.name + (a.nickname ? " · " + a.nickname : ""))}</option>`).join("")}</select></label>
        <label class="ag-field">任务名称<input name="title" required maxlength="120"></label>
        <label class="ag-field">目标与交接说明<textarea name="brief" required rows="5" maxlength="6000"></textarea></label>
        <button type="submit">生成交接卡</button><p data-error role="status"></p></form></details>`
          : '<p class="ag-help">日常伙伴负责发起后台协作，这里可以查看当前伙伴的任务记录。</p>'}`;
      dialog.querySelector("[data-close]").onclick = () => dialog.close();
      const requestId = window.ChatIdentity.requestId();
      const form = dialog.querySelector("form");
      if (form) form.onsubmit = async (event) => {
        event.preventDefault();
        if (current() !== tid || window.switchSeq !== seq) { dialog.close(); return; }
        const submit = event.submitter;
        if (submit) submit.disabled = true;
        try {
          await api("delegation/offer", tid, {...Object.fromEntries(new FormData(form)), request_id:requestId});
          if (form.isConnected && dialogTopic === tid && dialogSeq === seq) dialog.close();
          await refresh();
        } catch (error) { if (form.isConnected) form.querySelector("[data-error]").textContent = error.message; }
        finally { if (submit) submit.disabled = false; }
      };
      dialog.showModal();
      renderSnapshot(data, tid);
    } catch (error) { show(tid, error.message); }
  };
  window.addEventListener("storage", event => {
    if (event.key !== dismissalKey && event.key !== null) return;
    dismissals = readDismissals() || {};
    switchView();
    if (snapshot && observed === current()) renderSnapshot(snapshot, observed);
  });
  setInterval(() => { if (observed !== current() || observedSeq !== window.switchSeq) { switchView(); refresh(); } }, 250);
  setInterval(refresh, 1500);
  refresh();
})();
