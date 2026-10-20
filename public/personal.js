/* Personal-agent shell around the Lab Assistant chat, without a second chat runtime. */
(() => {
  "use strict";
  const $ = (selector) => document.querySelector(selector);
  const escape = (value) =>
    String(value ?? "").replace(
      /[&<>"']/g,
      (c) =>
        ({
          "&": "&amp;",
          "<": "&lt;",
          ">": "&gt;",
          '"': "&quot;",
          "'": "&#39;",
        })[c],
    );
  const statuses = {
    queued: "排队中",
    running: "研究中",
    cancelling: "取消中",
    done: "已完成",
    partial: "待补充",
    failed: "失败",
    cancelled: "已取消",
    interrupted: "待恢复",
  };
  let currentId = "",
    currentState = null,
    dialogTopic = "",
    loading = false;
  const bar = document.createElement("section");
  bar.id = "personal-bar";
  bar.setAttribute("aria-label", "个人助手与模块");
  bar.innerHTML = `<div class="pa-top"><div class="pa-brand"><i aria-hidden="true">◉</i><span id="pa-active-role">日常伙伴 · 小圆</span><span id="pa-main-tag" class="pa-main-tag">主助手</span></div><nav class="pa-actions" aria-label="助手模块"><button id="pa-agent-button" title="管理角色">伙伴设置</button><button id="pa-handoff-button">交接对话</button><button id="pa-project-button">项目进度</button><button id="pa-memory-button">记忆</button><button id="pa-context-button">上下文</button><button id="pa-research-button" class="pa-research">研究工作台 ↗</button></nav></div><div id="pa-role-detail" class="pa-role-detail">日常交流与任务协调，有需要时让专业伙伴一起帮忙。</div><div id="pa-context" class="pa-sub"></div><div id="pa-handoff-info" class="pa-sub"></div><div id="pa-research-status"></div><div id="pa-notice" role="status"></div>`;
  $("#mainPanel > header").after(bar);
  const dialog = document.createElement("dialog");
  dialog.id = "personal-dialog";
  dialog.setAttribute("aria-labelledby", "pa-dialog-title");
  document.body.append(dialog);
  const topicId = () => window.currentTopic?.id || "";
  const notice = (message) => {
    $("#pa-notice").textContent = message;
  };
  const researchURL = (taskId = "") =>
    "/research?topic_id=" +
    encodeURIComponent(topicId()) +
    (taskId ? "&task_id=" + encodeURIComponent(taskId) : "");

  async function api(path, body, tid = dialogTopic || topicId()) {
    const url =
      "/api/personal/" +
      path +
      (body === undefined
        ? (path.includes("?") ? "&" : "?") +
          "topic_id=" +
          encodeURIComponent(tid)
        : "");
    const response = await fetch(
      url,
      body === undefined
        ? {}
        : {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ ...body, topic_id: tid }),
          },
    );
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "请求失败");
    return data;
  }
  async function ensureTopic() {
    if (!topicId()) await window.newTopic();
    return topicId();
  }
  async function refresh() {
    const tid = topicId();
    if (!tid || loading) return;
    loading = true;
    try {
      const state = await api("state", undefined, tid);
      if (topicId() !== tid) return;
      currentState = state;
      $("#pa-active-role").textContent = window.CompanionSidebar.label(state.agent) + (state.agent.status === "archived" ? " · 已归档" : "");
      $("#pa-main-tag").hidden = state.agent.id !== "general";
      $("#pa-agent-button").title = "管理「" + window.CompanionSidebar.name(state.agent) + "」与其他伙伴";
      $("#pa-role-detail").textContent = state.agent.purpose;
      $("#pa-handoff-info").textContent = state.handoff ? "已接收角色交接 · 可在“当前上下文”查看交接说明" : "";
      const project = state.project;
      $("#pa-context").textContent = project
        ? `${project.title} · ${project.phase || "尚未记录阶段"}${project.next_step ? " · 下一步：" + project.next_step : ""}`
        : "";
      $("#pa-research-status").innerHTML = state.research
        .slice(0, 3)
        .map(
          (task) =>
            `<button data-pa-task="${escape(task.id)}">${escape(task.stale ? "资料已变化 · 待核查" : statuses[task.status] || task.status)} · ${escape(task.question.slice(0, 44))}</button>`,
        )
        .join("");
      notice("");
    } catch (error) {
      notice(error.message);
    } finally {
      loading = false;
      if (topicId() && topicId() !== tid) queueMicrotask(refresh);
    }
  }
  function heading(title, help) {
    return `<div class="pa-heading"><h2 id="pa-dialog-title">${title}</h2><button id="pa-close" aria-label="关闭">关闭</button></div><p class="pa-sub">${help}</p>`;
  }
  function mount(content) {
    dialog.innerHTML =
      content + '<div class="pa-message" role="status" id="pa-message"></div>';
    $("#pa-close").onclick = () => dialog.close();
    if (!dialog.open) dialog.showModal();
  }
  async function action(button, fn) {
    button.disabled = true;
    try {
      await fn();
    } catch (error) {
      const target = $("#pa-message");
      if (target) target.textContent = error.message;
      else notice(error.message);
    } finally {
      button.disabled = false;
    }
  }
  async function openProject() {
    dialogTopic = await ensureTopic();
    if (!dialogTopic) return;
    const state = await api("state");
    if (topicId() !== dialogTopic) return;
    const project = state.project || {};
    mount(
      heading(
        "项目与进度",
        "一个项目可以跨多个对话。关联已有项目后，助手会读取目标、当前阶段和下一步。",
      ) +
        `
      <label class="pa-field">关联已有项目<select id="pa-project-select"><option value="">独立对话（不关联项目）</option>${state.projects.map((p) => `<option value="${escape(p.id)}" ${project.id === p.id ? "selected" : ""}>${escape(p.title)}</option>`).join("")}</select></label>
      <div class="pa-row"><button id="pa-attach">应用关联</button><button id="pa-new-project">新建项目对话</button></div>
      <h3>${project.id ? "当前项目检查点" : "为当前对话创建项目"}</h3>
      <form id="pa-project-form"><label class="pa-field">项目名称<input id="pa-project-title" required maxlength="160" value="${escape(project.title)}" placeholder="例如：Agent 实习准备"></label>
      <label class="pa-field">长期目标<textarea id="pa-project-goal" required maxlength="2000" placeholder="这个项目最终想完成什么">${escape(project.goal)}</textarea></label>
      <label class="pa-field">已完成的阶段<textarea id="pa-project-phase" maxlength="500" placeholder="记录实际进展">${escape(project.phase)}</textarea></label>
      <label class="pa-field">下一步<textarea id="pa-project-next" maxlength="1200" placeholder="换一个对话时，从这里继续">${escape(project.next_step)}</textarea></label>
      <label class="pa-field">项目状态<select id="pa-project-status"><option value="active">进行中</option><option value="paused">已暂停</option><option value="done">已完成</option></select></label>
      <button type="submit" class="pa-primary">保存项目进度</button></form>`,
    );
    $("#pa-project-status").value = project.status || "active";
    $("#pa-attach").onclick = (event) =>
      action(event.target, async () => {
        await api("project/attach", {
          project_id: $("#pa-project-select").value,
        });
        await openProject();
        await refresh();
      });
    $("#pa-new-project").onclick = (event) =>
      action(event.target, async () => {
        dialog.close();
        await window.newTopic();
        await openProject();
        await refresh();
      });
    $("#pa-project-form").onsubmit = (event) => {
      event.preventDefault();
      action(event.submitter, async () => {
        await api("project", {
          title: $("#pa-project-title").value,
          goal: $("#pa-project-goal").value,
          phase: $("#pa-project-phase").value,
          next_step: $("#pa-project-next").value,
          status: $("#pa-project-status").value,
          expected_revision: project.revision || 0,
        });
        await openProject();
        await refresh();
        $("#pa-message").textContent = "已保存。可在新对话中关联这个项目继续。";
      });
    };
  }
  async function openMemories() {
    dialogTopic = await ensureTopic();
    if (!dialogTopic) return;
    const state = await api("state");
    if (topicId() !== dialogTopic) return;
    const scopeKind = (scope) => scope === "global" ? "global" : scope.startsWith("agent:") ? "agent" : "project";
    const scopeLabel = (scope) => ({global:"公共 · 所有角色", agent:state.agent.name + "独享", project:"当前项目共享"})[scopeKind(scope)];
    const effective = new Set(state.context_preview.effective_memory_ids);
    const injected = new Set(state.context_preview.memories.map((memory) => memory.id));
    mount(
      heading(
        "偏好与记忆",
        "默认只让当前角色记住；公共记忆用于所有角色，项目记忆用于关联该项目的对话。同名键优先使用项目记忆，其次角色记忆，最后公共记忆。",
      ) +
        `
      <label class="pa-field">查看范围<select id="pa-memory-filter"><option value="all">全部可见记忆</option><option value="agent">当前角色独享</option><option value="global">公共记忆</option><option value="project">项目记忆</option></select></label>
      <div id="pa-memory-list">${state.memories.length ? state.memories.map((m) => `<article class="pa-entry ${effective.has(m.id) ? "" : "pa-memory-muted"}" data-pa-scope="${scopeKind(m.scope)}"><strong>${escape(m.key)}</strong> <small>${escape(scopeLabel(m.scope))} · v${m.version}</small><p>${escape(m.content)}</p><div class="pa-memory-flags">${!effective.has(m.id) ? "被更具体范围的同名记忆覆盖" : injected.has(m.id) ? "下一次回复会读取" : "按需读取 · 当前上下文已达记忆长度上限"}</div><div class="pa-row"><button data-pa-edit="${escape(m.id)}">修改</button><button data-pa-history="${escape(m.id)}">修订记录</button>${scopeKind(m.scope) === "agent" ? `<button data-pa-share="${escape(m.id)}">复制到公共</button>` : ""}<button data-pa-forget="${escape(m.id)}">停止使用</button></div></article>`).join("") : '<p class="pa-sub">还没有保存个人记忆。可以在这里添加，也可以在聊天中明确说“请记住……”。</p>'}</div>
      <h3 id="pa-memory-form-title">添加记忆</h3><form id="pa-memory-form"><label class="pa-field">记忆键<input id="pa-memory-key" maxlength="80" required placeholder="例如：回答语言"></label>
      <label class="pa-field">记忆内容<textarea id="pa-memory-content" maxlength="1200" required placeholder="例如：默认用中文解释，先给结论再举例"></textarea></label>
      <div class="pa-row"><label class="pa-field">适用范围<select id="pa-memory-scope"><option value="agent">当前角色独享</option><option value="global">公共 · 所有角色</option><option value="project" ${state.project ? "" : "disabled"}>当前项目共享</option></select></label><label class="pa-field">类型<select id="pa-memory-kind"><option value="preference">偏好</option><option value="constraint">约束</option><option value="fact">事实</option></select></label></div>
      <div class="pa-row"><button type="submit" class="pa-primary">保存记忆</button><button type="button" id="pa-memory-reset">取消修改</button></div></form><pre id="pa-memory-history"></pre>`,
    );
    let editing = null;
    $("#pa-memory-filter").onchange = (event) => {
      for (const row of dialog.querySelectorAll("[data-pa-scope]")) {
        row.hidden = event.target.value !== "all" && row.dataset.paScope !== event.target.value;
      }
    };
    $("#pa-memory-reset").onclick = () => {
      editing = null;
      $("#pa-memory-form").reset();
      $("#pa-memory-key").disabled = false;
      $("#pa-memory-scope").disabled = false;
      $("#pa-memory-form-title").textContent = "添加记忆";
    };
    $("#pa-memory-list").onclick = (event) => {
      const button = event.target.closest("button");
      if (!button) return;
      const id =
        button.dataset.paEdit ||
        button.dataset.paHistory ||
        button.dataset.paShare ||
        button.dataset.paForget;
      const memory = state.memories.find((m) => m.id === id);
      if (!memory) return;
      if (button.dataset.paEdit || button.dataset.paShare) {
        const sharing = !!button.dataset.paShare;
        editing = sharing ? state.memories.find((m) => m.scope === "global" && m.key === memory.key) || null : memory;
        $("#pa-memory-key").value = memory.key;
        $("#pa-memory-key").disabled = !!editing;
        $("#pa-memory-content").value = memory.content;
        $("#pa-memory-kind").value = memory.kind;
        $("#pa-memory-scope").value =
          sharing ? "global" : scopeKind(memory.scope);
        $("#pa-memory-scope").disabled = true;
        $("#pa-memory-form-title").textContent = sharing ? "确认要公开共享的内容" : "修改记忆";
        $("#pa-message").textContent = sharing ? (editing ? "已有同名公共记忆，保存会更新它。请先确认下面的内容。" : "保存后所有角色都能读取这条公共记忆；原角色记忆仍保留。") : "";
        $("#pa-memory-content").focus();
      } else if (button.dataset.paForget) {
        action(button, async () => {
          await api("memory/delete", { id, expected_version: memory.version });
          await openMemories();
          await refresh();
        });
      } else {
        action(button, async () => {
          const data = await api("memory/history?id=" + encodeURIComponent(id));
          $("#pa-memory-history").textContent = data.history
            .map(
              (m) =>
                `v${m.version} · ${new Date(m.updated_at * 1000).toLocaleString()}\n${m.content}\n依据：${m.evidence}`,
            )
            .join("\n\n");
        });
      }
    };
    $("#pa-memory-form").onsubmit = (event) => {
      event.preventDefault();
      action(event.submitter, async () => {
        await api("memory", {
          key: $("#pa-memory-key").value,
          content: $("#pa-memory-content").value,
          scope: $("#pa-memory-scope").value,
          kind: $("#pa-memory-kind").value,
          expected_version: editing ? editing.version : 0,
        });
        await openMemories();
        await refresh();
        $("#pa-message").textContent = "已保存。下一次模型调用会读取最新记忆。";
      });
    };
  }
  async function openContext() {
    dialogTopic = await ensureTopic();
    if (!dialogTopic) return;
    const state = await api("state");
    if (topicId() !== dialogTopic) return;
    const preview = state.context_preview;
    mount(heading("当前角色上下文", "这里展示下一条消息会读取的角色配置与个人状态。你可以检查信息来自哪里，再决定是否修改或共享。") +
      `<h3>${escape(state.agent.name)} · 配置 v${state.agent.revision}</h3><p class="pa-sub">${escape(state.agent.purpose)}<br>${escape(state.agent.personality)}</p>
      <pre>${escape(state.agent.instructions)}</pre><h3>本轮带入的记忆</h3>
      <p class="pa-sub">优先级：本轮要求 → 项目 → 角色 → 公共。${preview.omitted_memories ? `另有 ${preview.omitted_memories} 条按需读取。` : ""}</p>
      ${preview.memories.map((m) => `<article class="pa-entry"><strong>${escape(m.key)}</strong><small> · ${m.scope === "global" ? "公共" : m.scope.startsWith("agent:") ? "角色独享" : "项目共享"} · v${m.version}</small><p>${escape(m.content)}</p></article>`).join("") || '<p class="pa-sub">暂无已保存记忆。</p>'}
      ${state.project ? `<h3>当前项目 · ${escape(state.project.title)}</h3><p class="pa-sub">${escape(state.project.goal)}<br>阶段：${escape(state.project.phase)}<br>下一步：${escape(state.project.next_step)}</p>` : ""}
      ${state.handoff ? `<h3>用户确认的交接说明</h3><pre>${escape(state.handoff.brief)}</pre><button id="pa-handoff-source">回到来源对话</button>` : ""}`);
    $("#pa-handoff-source")?.addEventListener("click", () => {
      dialog.close();
      window.switchTopic(state.handoff.source_topic_id);
    });
  }
  $("#pa-agent-button").onclick = () => window.PersonalAgents.openManager().catch((error) => notice(error.message));
  $("#pa-handoff-button").onclick = async () => {
    if (!topicId()) { notice("请先选择要交接的对话。"); return; }
    await window.newTopic({handoffFrom: topicId()});
  };
  $("#pa-context-button").onclick = () => openContext().catch((error) => notice(error.message));
  $("#pa-project-button").onclick = () =>
    openProject().catch((error) => notice(error.message));
  $("#pa-memory-button").onclick = () =>
    openMemories().catch((error) => notice(error.message));
  $("#pa-research-button").onclick = async () => {
    try {
      if (!await ensureTopic()) return;
      location.assign(researchURL());
    } catch (error) {
      notice(error.message);
    }
  };
  $("#pa-research-status").onclick = (event) => {
    const button = event.target.closest("[data-pa-task]");
    if (button) location.assign(researchURL(button.dataset.paTask));
  };
  const wantedTopic = new URLSearchParams(location.search).get("topic_id");
  const mobile = window.matchMedia("(max-width: 768px)");
  const fitSidebar = () => {
    if (mobile.matches) window.closeSidebar(false);
  };
  mobile.addEventListener("change", fitSidebar);
  fitSidebar();
  async function init() {
    if (wantedTopic) {
      await window.loadTopics();
      await window.switchTopic(wantedTopic);
    }
    fitSidebar();
    currentId = topicId();
    await refresh();
  }
  init().catch((error) => notice(error.message));
  window.addEventListener("lab-assistant:roles-changed", () => { refresh(); window.loadTopics(); });
  window.addEventListener("lab-assistant:topic-created", () => refresh());
  setInterval(() => {
    if (currentId !== topicId()) {
      currentId = topicId();
      currentState = null;
      if (dialog.open && dialogTopic !== currentId) dialog.close();
      $("#pa-research-status").replaceChildren();
      const selected = window.currentTopic;
      const role = {id: selected?.agent_id || "general", name: selected?.agent_name || "日常伙伴", nickname: selected?.agent_nickname || ""};
      $("#pa-active-role").textContent = window.CompanionSidebar.label(role);
      $("#pa-main-tag").hidden = role.id !== "general";
      $("#pa-role-detail").textContent = "";
      $("#pa-handoff-info").textContent = "";
      $("#pa-context").textContent = "";
      refresh();
    }
  }, 500);
  setInterval(() => {
    if (!document.hidden) refresh();
  }, 5000);
})();
