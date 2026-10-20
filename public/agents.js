/* Durable role selection, profile editing and explicit cross-role handoff. */
(() => {
  "use strict";
  const label = (agent) => (agent.id === "general" && agent.name === "通用伙伴" ? "日常伙伴" : agent.name) + (agent.nickname ? " · " + agent.nickname : "");
  const escape = (value) => String(value ?? "").replace(/[&<>"']/g,
    (c) => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[c]);
  const picker = document.createElement("dialog");
  picker.id = "agent-picker";
  picker.className = "agent-dialog";
  picker.setAttribute("aria-labelledby", "agent-picker-title");
  const manager = document.createElement("dialog");
  manager.id = "agent-manager";
  manager.className = "agent-dialog";
  manager.setAttribute("aria-labelledby", "agent-manager-title");
  document.body.append(picker, manager);
  let profiles = [], pendingChoice = null;

  async function api(path, body) {
    const response = await fetch(path, body === undefined ? {} : {
      method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "请求失败");
    return data;
  }
  async function catalog() {
    profiles = (await api("/api/personal/agents?include_archived=1")).agents;
    return profiles.filter((agent) => agent.status === "active").sort((a, b) => a.id === "general" ? -1 : b.id === "general" ? 1 : 0);
  }
  function header(id, title, help) {
    return `<div class="ag-heading"><h2 id="${id}">${title}</h2><button type="button" data-ag-close>关闭</button></div><p class="ag-help">${help}</p>`;
  }
  function message(dialog, text) {
    dialog.querySelector("[data-ag-message]").textContent = text;
  }
  async function action(dialog, button, work) {
    button.disabled = true;
    try { await work(); }
    catch (error) { message(dialog, error.message); }
    finally { button.disabled = false; }
  }
  picker.addEventListener("close", () => {
    if (pendingChoice) { const done = pendingChoice; pendingChoice = null; done(null); }
  });

  async function chooseForNewTopic(options = {}) {
    const agents = await catalog();
    const sourceId = options.handoffFrom || "";
    const source = sourceId ? await api("/api/personal/state?topic_id=" + encodeURIComponent(sourceId)) : null;
    let last = "general";
    try { last = localStorage.getItem("lab-assistant:last-agent") || last; } catch (_) {}
    const selected = (source ? agents.find((a) => a.id !== source.agent.id) : agents.find((a) => a.id === last)) || agents[0];
    picker.innerHTML = header("agent-picker-title", source ? "交给另一位伙伴" : "选择这次对话的伙伴",
      source ? "确认要交接的内容，交给所选角色在新对话中继续。" : "每位伙伴有自己的职责、性格和记忆，也能记住你公开共享的信息。") +
      `<form id="agent-pick-form"><div class="agent-grid">${agents.map((agent) => `
        <label class="agent-card"><input type="radio" name="agent" value="${escape(agent.id)}" ${agent.id === selected.id ? "checked" : ""}>
          <span class="ag-card-body"><strong>${escape(label(agent))}</strong><span>${escape(agent.purpose)}</span><small>${escape(agent.personality)}</small></span></label>`).join("")}</div>
      ${source ? `<label class="ag-field">交接说明<textarea id="agent-handoff-brief" required maxlength="6000" rows="5" placeholder="写下目标、已经确认的结果，以及希望这位伙伴接着做什么。只分享这里的内容。"></textarea></label>
        ${source.project ? `<label class="ag-check"><input id="agent-share-project" type="checkbox">同时关联项目「${escape(source.project.title)}」，共享项目记忆、进度与研究记录</label>` : ""}
        <p class="ag-help">角色独享记忆和完整聊天记录不会复制过去。新对话拥有独立工作区。</p>` :
        '<p class="ag-help">角色在这段对话中保持固定。你可以随时新建对话，换一位伙伴。</p>'}
      <div class="ag-actions"><button type="button" id="agent-open-manager">管理与自定义角色</button><button type="submit" class="ag-primary" id="agent-start">${source ? "确认交接并新建对话" : "开始对话"}</button></div></form><p data-ag-message role="status"></p>`;
    picker.querySelector("[data-ag-close]").onclick = () => picker.close();
    picker.querySelector("#agent-open-manager").onclick = () => openManager().catch((e) => message(picker, e.message));
    const result = new Promise((resolve) => { pendingChoice = resolve; });
    picker.querySelector("form").onsubmit = (event) => {
      event.preventDefault();
      const agentId = new FormData(event.target).get("agent");
      const payload = {agent_id: agentId};
      if (source) Object.assign(payload, {source_topic_id: sourceId,
        handoff_brief: picker.querySelector("#agent-handoff-brief").value.trim(),
        share_project: !!picker.querySelector("#agent-share-project")?.checked});
      try { localStorage.setItem("lab-assistant:last-agent", agentId); } catch (_) {}
      const done = pendingChoice; pendingChoice = null;
      picker.close();
      if (done) done(payload);
    };
    picker.showModal();
    return result;
  }

  async function openManager(editId = "") {
    await catalog();
    const editing = profiles.find((agent) => agent.id === editId);
    manager.innerHTML = header("agent-manager-title", "我的角色", "职责决定关注什么，性格决定如何交流。修改配置会在该角色下一条新消息时生效。") +
      `<div class="ag-profile-list">${profiles.map((agent) => `<article class="ag-profile"><div><strong>${escape(label(agent))}</strong>
        <small>${agent.status === "archived" ? "已归档" : "可用"} · v${agent.revision}</small><p>${escape(agent.purpose)}</p></div>
        <div class="ag-actions"><button data-ag-edit="${escape(agent.id)}">编辑</button><button data-ag-history="${escape(agent.id)}">修订记录</button>
        ${agent.id !== "general" ? `<button data-ag-archive="${escape(agent.id)}">${agent.status === "archived" ? "恢复" : "归档"}</button>` : ""}</div></article>`).join("")}</div>
      <div class="ag-heading"><h3>${editing ? "编辑「" + escape(editing.name) + "」" : "创建自己的伙伴"}</h3>${editing ? '<button id="agent-reset">新建角色</button>' : ""}</div>
      <form id="agent-profile-form"><label class="ag-field">名字<input name="name" required maxlength="32" value="${escape(editing?.name)}" placeholder="例如：论文审稿人"></label>
      <label class="ag-field">小昵称<input name="nickname" maxlength="16" value="${escape(editing?.nickname)}" placeholder="例如：小希"></label>
      <label class="ag-field">职责<input name="purpose" required maxlength="240" value="${escape(editing?.purpose)}" placeholder="这位伙伴主要帮你做什么"></label>
      <label class="ag-field">性格与表达<textarea name="personality" required maxlength="600" rows="2" placeholder="例如：严谨但友善，直接指出问题，解释修改理由">${escape(editing?.personality)}</textarea></label>
      <label class="ag-field">工作约定<textarea name="instructions" maxlength="3000" rows="4" placeholder="例如：先检查论点和证据是否匹配，再检查措辞；不知道的地方明确标出来">${escape(editing?.instructions)}</textarea></label>
      <p class="ag-help">每个角色自动拥有独享记忆。公共记忆由所有角色共享；归档会保留原有对话、记忆和修订记录。</p>
      <button type="submit" class="ag-primary">${editing ? "保存角色" : "创建角色"}</button></form>
      <p data-ag-message role="status"></p><pre id="agent-history"></pre>`;
    manager.querySelector("[data-ag-close]").onclick = () => manager.close();
    manager.querySelector("#agent-reset")?.addEventListener("click", () => openManager().catch((e) => message(manager, e.message)));
    manager.querySelector(".ag-profile-list").onclick = (event) => {
      const button = event.target.closest("button");
      if (!button) return;
      const id = button.dataset.agEdit || button.dataset.agHistory || button.dataset.agArchive;
      const role = profiles.find((agent) => agent.id === id);
      action(manager, button, async () => {
        if (button.dataset.agEdit) {
          await openManager(id);
          manager.querySelector("#agent-profile-form").scrollIntoView({block: "start"});
        } else if (button.dataset.agHistory) {
          const data = await api("/api/personal/agents/history?id=" + encodeURIComponent(id));
          manager.querySelector("#agent-history").textContent = data.history.map((row) =>
            `v${row.revision} · ${new Date(row.updated_at * 1000).toLocaleString()} · ${row.status === "archived" ? "已归档" : "可用"}\n${label(row)}\n职责：${row.purpose}\n性格：${row.personality}\n约定：${row.instructions}`).join("\n\n");
        } else {
          await api("/api/personal/agents", {...role, agent_id: id, expected_revision: role.revision,
            status: role.status === "archived" ? "active" : "archived"});
          await openManager();
          message(manager, "已更新。已有对话与记忆仍然保留。");
          window.dispatchEvent(new Event("lab-assistant:roles-changed"));
        }
      });
    };
    manager.querySelector("form").onsubmit = (event) => {
      event.preventDefault();
      const fields = Object.fromEntries(new FormData(event.target));
      action(manager, event.submitter, async () => {
        const saved = await api("/api/personal/agents", {...fields,
          ...(editing ? {agent_id: editing.id, expected_revision: editing.revision, status: editing.status} : {})});
        await openManager(saved.id);
        message(manager, "已保存。新建对话时可以选择这位伙伴。");
        window.dispatchEvent(new Event("lab-assistant:roles-changed"));
      });
    };
    if (!manager.open) manager.showModal();
  }

  // A profile may be created/archived while the picker is open. Preserve the
  // handoff form and refresh just the choices, so unsaved handoff text survives.
  manager.addEventListener("close", async () => {
    if (!picker.open) return;
    try {
      const active = await catalog();
      const grid = picker.querySelector(".agent-grid");
      const previous = picker.querySelector('input[name="agent"]:checked')?.value;
      const selected = active.some((a) => a.id === previous) ? previous : active[0].id;
      grid.innerHTML = active.map((agent) => `<label class="agent-card"><input type="radio" name="agent" value="${escape(agent.id)}" ${agent.id === selected ? "checked" : ""}><span class="ag-card-body"><strong>${escape(label(agent))}</strong><span>${escape(agent.purpose)}</span><small>${escape(agent.personality)}</small></span></label>`).join("");
    } catch (error) { message(picker, error.message); }
  });
  window.PersonalAgents = {chooseForNewTopic, openManager};
})();
