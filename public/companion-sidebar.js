/* Role-owned conversation navigation. UI selection never changes topic ownership. */
(() => {
  "use strict";
  const storageKey = "lab:companion-navigation:v1";
  const defaults = [
    {id: "general", name: "日常伙伴", nickname: "小圆", purpose: "日常交流 · 为你协调每一件事"},
    {id: "engineer", name: "工程搭档", nickname: "小希", purpose: "代码开发 · 一起解决问题"},
    {id: "researcher", name: "学术研究员", nickname: "小知", purpose: "资料阅读 · 找到可靠依据"},
    {id: "everyday", name: "轻事务助理", nickname: "小简", purpose: "文字整理 · 让琐事更轻松"},
  ];
  const icons = {
    general: '<path d="M5 12a7 7 0 0 1 14 0v5a2 2 0 0 1-2 2h-3"/><rect x="3" y="10" width="4" height="7" rx="2"/><rect x="17" y="10" width="4" height="7" rx="2"/><path d="M10 19h4"/>',
    engineer: '<path d="m8 7-5 5 5 5m8-10 5 5-5 5m-3-14-2 18"/>',
    researcher: '<path d="M9 3h6m-5 0v6l-6 10a1.3 1.3 0 0 0 1 2h14a1.3 1.3 0 0 0 1-2L14 9V3M7 15h10"/>',
    everyday: '<path d="M12 3v3m0 12v3M3 12h3m12 0h3M5.6 5.6l2.1 2.1m8.6 8.6 2.1 2.1m0-12.8-2.1 2.1m-8.6 8.6-2.1 2.1"/><circle cx="12" cy="12" r="3"/>',
    custom: '<path d="m12 3 2.5 6.5L21 12l-6.5 2.5L12 21l-2.5-6.5L3 12l6.5-2.5Z"/>',
  };
  const escape = value => String(value ?? "").replace(/[&<>"']/g,
    c => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"})[c]);
  const icon = id => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${icons[id] || icons.custom}</svg>`;
  const name = agent => agent.id === "general" && agent.name === "通用伙伴" ? "日常伙伴" : agent.name;
  const label = agent => name(agent) + (agent.nickname ? " · " + agent.nickname : "");
  let profiles = [], expanded = Object.create(null), previousTopic = null, revision = 0;
  let lastRender = null, signature = "";
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || "{}");
    if (saved && typeof saved === "object" && !Array.isArray(saved)) {
      for (const [id, value] of Object.entries(saved)) if (typeof value === "boolean") expanded[id] = value;
    }
  } catch (_) {}
  function save() { try { localStorage.setItem(storageKey, JSON.stringify(expanded)); } catch (_) {} }

  function groupTopics(topics) {
    const groups = new Map((profiles.length ? profiles : defaults).map(agent => [agent.id, {...agent, topics: []}]));
    for (const topic of topics) {
      const id = topic.agent_id || "general";
      if (!groups.has(id)) groups.set(id, {id, name: topic.agent_name || "历史伙伴", nickname: topic.agent_nickname || "",
        status: topic.agent_status || "archived", topics: []});
      groups.get(id).topics.push(topic);
    }
    const order = id => { const index = defaults.findIndex(a => a.id === id); return index < 0 ? 4 : index; };
    return [...groups.values()].filter(a => a.status !== "archived" || a.topics.length).sort((a, b) =>
      (a.id === "general" ? -1 : b.id === "general" ? 1 :
        Number(a.status === "archived") - Number(b.status === "archived") || order(a.id) - order(b.id) || name(a).localeCompare(name(b), "zh-CN")));
  }
  function rerender() {
    signature = "";
    if (lastRender && !window._searchMode) render(...lastRender);
    if (window.chatBox && !window.messages?.length) {
      window._lastRenderSig = "";
      window.render?.();
    }
  }
  async function refreshProfiles() {
    const current = ++revision;
    try {
      const response = await fetch("/api/personal/agents?include_archived=1");
      if (!response.ok) throw new Error("伙伴列表暂时不可用");
      const data = await response.json();
      if (current !== revision || !Array.isArray(data.agents)) return;
      profiles = data.agents;
      rerender();
    } catch (_) { /* Keep topic metadata and built-ins available on transient errors. */ }
  }
  function sectionTitle(text, manage = false) {
    const node = document.createElement("div");
    node.className = "companion-section-title";
    node.innerHTML = `<span>${text}</span>${manage ? '<button type="button" data-companion-action="manage" title="管理与自定义伙伴" aria-label="管理与自定义伙伴">管理 <span aria-hidden="true">↗</span></button>' : ""}`;
    return node;
  }
  function render(container, topics, currentTopic, createRow) {
    lastRender = [container, topics, currentTopic, createRow];
    const selectedId = currentTopic?.id || "";
    const selected = topics.find(t => t.id === selectedId) || currentTopic;
    const selectedAgent = selected?.agent_id || "general";
    const selectionChanged = selectedId !== previousTopic;
    if (selectionChanged) {
      if (selectedId) expanded[selectedAgent] = true;
      previousTopic = selectedId;
      save();
    }
    const groups = groupTopics(topics);
    const next = JSON.stringify([groups, selectedId, expanded, window.showTaskCostPref]);
    if (signature === next && container.querySelector(".companion-group")) return;
    const focused = document.activeElement;
    const focusKey = focused && container.contains(focused) ? {action: focused.dataset.companionAction, agent: focused.dataset.agentId} : null;
    const scroll = container.scrollTop;
    const panelScroll = new Map([...container.querySelectorAll('.companion-conversations')].map(panel =>
      [panel.id, panel.scrollTop]));
    const fragment = document.createDocumentFragment();
    let peersHeading = false, archiveHeading = false;
    for (const agent of groups) {
      const primary = agent.id === "general", archived = agent.status === "archived";
      if (primary) fragment.append(sectionTitle("你的主助手"));
      else if (archived && !archiveHeading) { fragment.append(sectionTitle("已归档伙伴")); archiveHeading = true; }
      else if (!archived && !peersHeading) { fragment.append(sectionTitle("专属伙伴", true)); peersHeading = true; }
      const isOpen = expanded[agent.id] ?? primary;
      const group = document.createElement("section");
      group.className = "companion-group" + (primary ? " companion-primary" : "") +
        (selectedId && selectedAgent === agent.id ? " is-current" : "") + (archived ? " is-archived" : "");
      group.dataset.agentId = agent.id;
      const panelId = "companion-chats-" + encodeURIComponent(agent.id);
      const running = agent.topics.filter(t => t.working_status && !["done", "failed"].includes(t.working_status)).length;
      const detail = primary ? "日常交流与任务协调" : agent.purpose || "专属对话与独享记忆";
      group.innerHTML = `<button type="button" class="companion-toggle" data-companion-action="toggle" data-agent-id="${escape(agent.id)}" aria-expanded="${isOpen}" aria-controls="${escape(panelId)}">
        <span class="companion-icon ${primary ? "main-icon" : ""}">${icon(agent.id)}</span>
        <span class="companion-info"><span class="companion-name">${escape(name(agent))}${primary ? '<span class="companion-badge">主助手</span>' : ""}</span>
        <span class="companion-caption">${escape(agent.nickname || "你的伙伴")} <span aria-hidden="true">·</span> ${agent.topics.length} 段对话${running ? ` · ${running} 进行中` : ""}</span></span>
        <svg class="companion-chevron" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="m7 5 5 5-5 5"/></svg></button>
        ${primary ? `<p class="companion-description">${escape(detail)}<br><span>有需要时，让专业伙伴一起帮忙。</span></p>` : ""}`;
      const panel = document.createElement("div");
      panel.className = "companion-conversations";
      panel.id = panelId;
      panel.hidden = !isOpen;
      if (!archived) {
        const button = document.createElement("button");
        button.type = "button";
        button.className = "companion-new";
        button.dataset.companionAction = "new";
        button.dataset.agentId = agent.id;
        button.setAttribute("aria-label", "与" + label(agent) + "新建对话");
        button.innerHTML = '<span aria-hidden="true">＋</span> 新对话';
        panel.append(button);
      }
      for (const topic of agent.topics) panel.append(createRow(topic));
      if (!agent.topics.length) {
        const empty = document.createElement("p");
        empty.className = "companion-empty";
        empty.textContent = "从第一段对话，开始熟悉彼此。";
        panel.append(empty);
      }
      group.append(panel);
      fragment.append(group);
    }
    if (!peersHeading) fragment.append(sectionTitle("伙伴设置", true));
    window.closeTopicSwipe?.();
    container.replaceChildren(fragment);
    for (const panel of container.querySelectorAll('.companion-conversations')) {
      panel.scrollTop = panelScroll.get(panel.id) || 0;
    }
    container.scrollTop = scroll;
    if (selectionChanged && selectedId) {
      const activeGroup = [...container.querySelectorAll('.companion-group')].find(group => group.dataset.agentId === selectedAgent);
      if (activeGroup) {
        const header = activeGroup.querySelector('.companion-toggle');
        const viewport = container.getBoundingClientRect(), bounds = header.getBoundingClientRect();
        if (selectedAgent === 'general') container.scrollTop = 0;
        else if (bounds.top < viewport.top || bounds.bottom > viewport.bottom) {
          container.scrollTop += bounds.top - viewport.top - 10;
        }
        const panel = activeGroup.querySelector('.companion-conversations');
        const row = panel.querySelector('.topic-item.active');
        if (row) {
          const inner = panel.getBoundingClientRect(), item = row.getBoundingClientRect();
          if (item.top < inner.top) panel.scrollTop += item.top - inner.top;
          else if (item.bottom > inner.bottom) panel.scrollTop += item.bottom - inner.bottom;
        }
      }
    }
    signature = next;
    if (focusKey?.action) {
      [...container.querySelectorAll("[data-companion-action]")].find(el =>
        el.dataset.companionAction === focusKey.action && el.dataset.agentId === focusKey.agent)?.focus({preventScroll: true});
    }
  }
  async function handleAction(event) {
    const button = event.target.closest("[data-companion-action]");
    if (!button || !document.querySelector("#topicList").contains(button)) return;
    const id = button.dataset.agentId;
    try {
      if (button.dataset.companionAction === "toggle") {
        expanded[id] = button.getAttribute("aria-expanded") !== "true";
        save(); rerender();
      } else if (button.dataset.companionAction === "new") {
        button.disabled = true;
        expanded[id] = true; save();
        await window.newTopic({agent_id: id});
      } else await window.PersonalAgents.openManager();
    } catch (error) {
      const notice = document.querySelector("#pa-notice");
      if (notice) notice.textContent = error.message;
    } finally { button.disabled = false; }
  }
  const starters = {
    general: ["梳理今天的计划", "一起想一个办法", "推进手上的项目"],
    engineer: ["分析一个报错", "讨论代码设计", "制定开发计划"],
    researcher: ["梳理研究问题", "比较几份资料", "检查论点与证据"],
    everyday: ["整理一段文字", "润色一封邮件", "列一份待办清单"],
  };
  function welcomeHTML(topic) {
    const id = topic?.agent_id || "general";
    const agent = profiles.find(a => a.id === id) || defaults.find(a => a.id === id) || {id, name: topic?.agent_name || "你的伙伴"};
    const headings = {general: "把想法，变成下一步。", engineer: "把问题拆开，一起解决。", researcher: "保持好奇，也找到依据。", everyday: "把小事做好，让今天轻一点。"};
    return `<div class="empty workspace-welcome no-rise"><div><div class="welcome-mark">${icon(id)}</div>
      <div class="welcome-eyebrow">${escape(label(agent))} · ${id === "general" ? "你的主助手" : "与你一起"}</div>
      <h2 class="empty-slogan">${headings[id] || "一起，让事情向前一步。"}</h2>
      <p class="welcome-description">${id === "general" ? "聊聊今天的想法，或把一件想做的事交给我。" : escape(agent.purpose || "从一个问题开始，我会陪你一起梳理。")}</p>
      <div class="welcome-starters">${(starters[id] || starters.general).map((text, i) => `<button type="button" data-starter="${escape(text)}"><span class="starter-number">0${i + 1}</span>${escape(text)}<span aria-hidden="true">↗</span></button>`).join("")}</div>
      <div class="empty-sugs"></div><small class="empty-hint">每位伙伴的对话，都留在左侧自己的空间里。</small></div></div>`;
  }
  document.body.classList.add("lab-workspace");
  document.querySelector("#topicList").addEventListener("click", handleAction);
  document.querySelector("#chatBox").addEventListener("click", event => {
    const button = event.target.closest("[data-starter]");
    if (!button) return;
    const input = document.querySelector("#msgInput");
    if (input.value.trim()) { input.focus(); return; }
    input.value = button.dataset.starter;
    input.dispatchEvent(new Event("input", {bubbles: true}));
    window.saveDraft?.(); input.focus();
  });
  window.CompanionSidebar = {render, refreshProfiles, welcomeHTML, label, name};
  window.addEventListener("lab-assistant:roles-changed", refreshProfiles);
  refreshProfiles();
  if (window.topicList) window.renderTopics?.();
  if (window.chatBox && !window.messages?.length) { window._lastRenderSig = ""; window.render?.(); }
})();
