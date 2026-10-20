"use strict";
const $ = (s) => document.querySelector(s);
const escapeHTML = (s) =>
  String(s ?? "").replace(
    /[&<>"']/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        c
      ],
  );
const labels = {
  queued: "等待执行",
  running: "执行中",
  done: "已完成",
  partial: "待补充",
  failed: "执行失败",
  cancelled: "已取消",
  cancelling: "正在取消",
  interrupted: "待恢复",
  pending: "等待中",
  blocked: "被阻塞",
  split: "已拆分",
  supported: "证据支持",
  contradicted: "证据矛盾",
  insufficient: "证据不足",
  stale: "证据已过期",
};
const activeStates = new Set(["queued", "running", "cancelling"]);
const routeParams = new URLSearchParams(location.search);
const linkedTopic = routeParams.get("topic_id") || "";
const state = {
  sources: [],
  selected: new Set(),
  task: null,
  events: [],
  cursor: 0,
  status: null,
  polling: false,
  loadSeq: 0,
};
const badge = (value) =>
  `<span class="badge ${escapeHTML(value)}">${escapeHTML(labels[value] || value)}</span>`;

async function api(path, body) {
  const response = await fetch(
    "/api/research/" + path,
    body === undefined
      ? {}
      : {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(body),
        },
  );
  const data = await response.json();
  if (!response.ok) throw new Error(data.error || "请求失败");
  return data;
}
function notice(message) {
  $("#notice").textContent = message;
  $("#notice").hidden = !message;
}
async function action(button, callback) {
  if (button) button.disabled = true;
  try {
    await callback();
  } catch (error) {
    notice(error.message);
  } finally {
    if (button) button.disabled = false;
  }
}
function selectionCount() {
  $("#selection-count").textContent = `已选 ${state.selected.size} 份资料`;
}

async function refreshSources(selectNew = false) {
  const before = new Set(state.sources.map((s) => s.id));
  const data = await api("sources");
  state.sources = data.sources.filter((s) => s.status === "active");
  const available = new Set(state.sources.map((s) => s.id));
  state.selected = new Set(
    [...state.selected].filter((id) => available.has(id)),
  );
  if (selectNew)
    state.sources
      .filter((s) => !before.has(s.id))
      .forEach((s) => state.selected.add(s.id));
  $("#source-count").textContent = state.sources.length;
  $("#source-list").innerHTML = state.sources.length
    ? state.sources
        .map(
          (s) =>
            `<div class="source-item"><label><input type="checkbox" data-source="${escapeHTML(s.id)}" ${state.selected.has(s.id) ? "checked" : ""}><span class="source-name">${escapeHTML(s.name)}</span></label><div class="source-meta">v${s.version} · ${Number(s.chars).toLocaleString()} 字符</div><div class="source-links"><button class="quiet" data-edit="${escapeHTML(s.id)}">编辑 / 更新</button><button class="quiet" data-memory="${escapeHTML(s.id)}">查看记忆</button></div></div>`,
        )
        .join("")
    : '<p class="empty-small">还没有资料。可以导入文件，或载入演示资料。</p>';
  selectionCount();
}
async function refreshTasks() {
  const data = await api("tasks");
  $("#task-list").innerHTML = data.tasks.length
    ? data.tasks
        .map(
          (t) =>
            `<button class="task-item ${t.id === state.task?.id ? "selected" : ""}" data-task="${escapeHTML(t.id)}"><span class="task-question">${escapeHTML(t.question)}</span><small>${escapeHTML(labels[t.status] || t.status)}${t.stale ? " · 资料已变化" : ""} · ${new Date(t.created_at * 1000).toLocaleDateString("zh-CN")}</small></button>`,
        )
        .join("")
    : '<p class="empty-small">研究记录会保存在这里。</p>';
}
async function loadTask(id) {
  const seq = ++state.loadSeq;
  const sameTask = state.task?.id === id;
  const after = sameTask ? state.cursor : 0;
  const [task, events] = await Promise.all([
    api("task?id=" + encodeURIComponent(id)),
    api(`events?task_id=${encodeURIComponent(id)}&after=${after}`),
  ]);
  if (seq !== state.loadSeq) return;
  state.task = task;
  if (!sameTask) {
    state.events = [];
    state.cursor = 0;
  }
  localStorage.setItem("lab-assistant-current-task", id);
  state.events.push(...events.events);
  if (events.events.length) state.cursor = events.events.at(-1).id;
  renderTask();
}
function renderTask() {
  const t = state.task;
  $("#welcome").hidden = true;
  $("#workspace").hidden = false;
  $("#task-title").textContent = t.question;
  $("#task-status").className = "badge " + t.status;
  $("#task-status").textContent = labels[t.status] || t.status;
  $("#cancel-button").hidden = !activeStates.has(t.status);
  $("#resume-button").hidden = activeStates.has(t.status);
  $("#resume-button").textContent = t.stale
    ? "重新核查资料变化"
    : t.status === "done"
      ? "再次核查"
      : "继续 / 重试";
  $("#export-button").hidden = !t.report.markdown;
  $("#stale-banner").hidden = !t.stale;
  $("#task-error").hidden = !t.error;
  $("#task-error").textContent = t.error;
  const m = t.metrics;
  const metrics = [
    ["模型调用", m.model_calls ?? "—"],
    ["累计 Token", m.total_tokens?.toLocaleString() ?? "—"],
    [
      "本次耗时",
      m.elapsed_seconds !== undefined ? m.elapsed_seconds + " s" : "—",
    ],
    [
      "工具上下文回收",
      m.offloaded_chars !== undefined
        ? m.offloaded_chars.toLocaleString() + " 字符"
        : "—",
    ],
  ];
  $("#metrics").innerHTML = metrics
    .map(
      ([name, value]) =>
        `<div class="metric"><strong>${escapeHTML(value)}</strong><span>${name}</span></div>`,
    )
    .join("");
  $("#node-progress").textContent = t.nodes.length
    ? `${t.nodes.filter((n) => n.status === "done").length} / ${t.nodes.length} 已完成`
    : "正在规划";
  $("#nodes").innerHTML = t.nodes.length
    ? t.nodes
        .map(
          (n, i) =>
            `<div class="node ${escapeHTML(n.status)}"><span class="node-number">${n.status === "done" ? "✓" : i + 1}</span><div class="node-title">${escapeHTML(n.task)}</div>${badge(n.status)}</div>`,
        )
        .join("")
    : '<p class="muted">模型正在生成研究步骤，任务会在后台继续执行。</p>';
  $("#claim-count").textContent = t.claims.length
    ? `${t.claims.filter((c) => c.verdict === "supported").length} / ${t.claims.length} 条通过检查`
    : "";
  $("#claims").innerHTML = t.claims.length
    ? t.claims
        .map(
          (c) =>
            `<article class="claim"><div class="claim-head">${badge(c.verdict)}<p class="claim-text">${escapeHTML(c.text)}</p></div><p class="claim-reason">${escapeHTML(c.reason)}</p>${c.evidence.map((e) => `<details class="citation"><summary>${escapeHTML(e.name)} · v${e.version} · 字符 ${e.start}–${e.end}</summary><blockquote>${escapeHTML(e.quote)}</blockquote><button data-evidence="${escapeHTML(e.memory_id)}">查看完整原文片段 ↗</button></details>`).join("")}</article>`,
        )
        .join("")
    : `<p class="muted">${activeStates.has(t.status) ? "完成研究与审阅后，结论和原文引用会显示在这里。" : "暂时没有通过核查的结论。可查看执行记录或调整问题后重试。"}</p>`;
  const uncertainties = t.report.uncertainties || [];
  $("#uncertainties").innerHTML = uncertainties.length
    ? `<div class="uncertainties"><b>尚待确认</b><ul>${uncertainties.map((u) => `<li>${escapeHTML(u)}</li>`).join("")}</ul></div>`
    : "";
  const eventNames = {
    planning: "拆解研究问题",
    plan_ready: "计划已生成",
    node_started: "开始执行步骤",
    retrieval: "检索资料",
    tool_result: "工具返回",
    node_completed: "步骤完成",
    review_started: "开始证据核查",
    review_completed: "证据核查完成",
    rework: "根据审核意见返工",
    source_changed: "资料版本发生变化",
    nodes_invalidated: "受影响步骤已重置",
    finished: "本次执行结束",
  };
  const toolNames = {
    search_memory: "检索摘要",
    read_memory: "展开原文",
    restore_result: "恢复归档结果",
  };
  $("#events").innerHTML = state.events
    .map(
      (e) =>
        `<div class="event"><time>${new Date(e.created_at * 1000).toLocaleTimeString("zh-CN")}</time>${escapeHTML(eventNames[e.kind] || e.kind)} ${escapeHTML(e.payload.title || toolNames[e.payload.tool] || e.payload.message || "")}${e.payload.ref ? ` <button data-output="${escapeHTML(e.payload.ref)}">查看结果</button>` : ""}</div>`,
    )
    .join("");
}

async function editSource(id) {
  const s = id
    ? await api("source?id=" + encodeURIComponent(id))
    : { id: "", name: "", origin: "", content: "" };
  $("#editor-title").textContent = id ? "更新资料" : "添加资料";
  $("#source-id").value = s.id;
  $("#source-name").value = s.name;
  $("#source-origin").value = s.origin;
  $("#source-content").value = s.content;
  $("#delete-source").hidden = !id;
  $("#editor-dialog").showModal();
}
async function inspectMemory(id) {
  const source = state.sources.find((s) => s.id === id);
  const data = await api("memory?source_id=" + encodeURIComponent(id));
  $("#inspect-title").textContent = source.name + " · 记忆层次";
  $("#inspect-body").innerHTML =
    '<p class="muted">概述按需构建。展开原文可以核对细节；资料更新后，这些记忆会使用新的版本。</p>' +
    data.nodes
      .map(
        (n) =>
          `<div class="memory-node"><span class="badge">${n.kind === "summary" ? "第 " + n.level + " 层摘要" : "原文片段"}</span> <span class="muted">v${n.version} · ${n.start}–${n.end}</span><pre>${escapeHTML(n.summary)}</pre><button data-evidence="${escapeHTML(n.id)}">${n.kind === "summary" ? "查看子节点" : "展开原文"}</button></div>`,
      )
      .join("");
  $("#inspect-dialog").showModal();
}
async function inspectEvidence(id) {
  const m = await api("evidence?id=" + encodeURIComponent(id) + "&history=1");
  $("#inspect-title").textContent =
    `${m.name} · v${m.version}${m.current ? "" : " · 历史版本"}`;
  $("#inspect-body").innerHTML =
    `<p class="muted">${m.kind === "chunk" ? "原文" : "摘要"} · 字符 ${m.start}–${m.end}</p>${!m.current ? '<div class="stale-banner">此内容属于历史版本，不能当作当前资料使用。</div>' : ""}<pre class="original-text">${escapeHTML(m.content || m.summary)}</pre>${m.children.map((child) => `<button class="secondary" data-evidence="${escapeHTML(child)}">展开 ${escapeHTML(child)}</button>`).join(" ")}`;
  if (!$("#inspect-dialog").open) $("#inspect-dialog").showModal();
}
async function refreshStatus() {
  state.status = await api("status");
  $("#model-status").textContent = state.status.configured
    ? state.status.model
    : "请配置模型密钥";
}

document.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.hasAttribute("data-close")) {
    button.closest("dialog").close();
    return;
  }
  if (button.dataset.edit)
    action(button, () => editSource(button.dataset.edit));
  if (button.dataset.memory)
    action(button, () => inspectMemory(button.dataset.memory));
  if (button.dataset.evidence)
    action(button, () => inspectEvidence(button.dataset.evidence));
  if (button.dataset.task)
    action(button, async () => {
      await loadTask(button.dataset.task);
      await refreshTasks();
    });
  if (button.dataset.output)
    action(button, async () => {
      const result = await api(
        `output?task_id=${encodeURIComponent(state.task.id)}&ref=${encodeURIComponent(button.dataset.output)}`,
      );
      $("#inspect-title").textContent = "工具原始结果";
      $("#inspect-body").innerHTML =
        '<pre class="original-text">' + escapeHTML(result.content) + "</pre>";
      $("#inspect-dialog").showModal();
    });
});
$("#source-list").addEventListener("change", (event) => {
  const id = event.target.dataset.source;
  if (id) {
    event.target.checked ? state.selected.add(id) : state.selected.delete(id);
    selectionCount();
  }
});
$("#upload-button").onclick = () => $("#file-input").click();
$("#paste-button").onclick = () =>
  action($("#paste-button"), () => editSource());
$("#file-input").onchange = () =>
  action($("#upload-button"), async () => {
    for (const file of $("#file-input").files) {
      if (file.size > 8000000) throw new Error("单个文件最多 8 MB");
      if (file.name.toLowerCase().endsWith(".pdf")) {
        const bytes = new Uint8Array(await file.arrayBuffer());
        let binary = "";
        for (let i = 0; i < bytes.length; i += 8192)
          binary += String.fromCharCode(...bytes.subarray(i, i + 8192));
        await api("sources", { name: file.name, file_base64: btoa(binary) });
      } else
        await api("sources", { name: file.name, content: await file.text() });
    }
    $("#file-input").value = "";
    await refreshSources(true);
    notice("资料已导入，请输入研究问题。");
  });
$("#demo-button").onclick = () =>
  action($("#demo-button"), async () => {
    await api("demo", {});
    await refreshSources(true);
    state.sources
      .filter((s) => s.id.startsWith("demo_"))
      .forEach((s) => state.selected.add(s.id));
    await refreshSources();
    $("#question").value =
      "比较 Atlas 和 Beacon 的检索预算与缓存有效期，给出原文依据。资料是否足以判断谁的任务成功率更高？";
    notice("已载入虚构演示资料。点击“开始研究”进行真实模型体验。");
  });
$("#editor-form").onsubmit = (event) => {
  event.preventDefault();
  action(event.submitter, async () => {
    const result = await api("sources", {
      source_id: $("#source-id").value || undefined,
      name: $("#source-name").value,
      origin: $("#source-origin").value,
      content: $("#source-content").value,
    });
    $("#editor-dialog").close();
    state.selected.add(result.id);
    await refreshSources(true);
    await refreshTasks();
    if (state.task) await loadTask(state.task.id);
    notice(
      result.changed
        ? "资料已保存为 v" + result.version + "，相关记忆已更新状态。"
        : "正文未变化，保留当前版本。",
    );
  });
};
$("#delete-source").onclick = () =>
  action($("#delete-source"), async () => {
    if (!confirm("删除这份资料？引用它的历史报告会标记为过期。")) return;
    await api("sources/delete", { id: $("#source-id").value });
    $("#editor-dialog").close();
    await refreshSources();
    await refreshTasks();
    if (state.task) await loadTask(state.task.id);
  });
$("#run-button").onclick = () =>
  action($("#run-button"), async () => {
    notice("");
    if (!state.selected.size) throw new Error("请先选择至少一份资料。");
    if (!$("#question").value.trim()) throw new Error("请输入研究问题。");
    const task = await api("tasks", {
      question: $("#question").value,
      source_ids: [...state.selected],
      mode: $("#mode").value,
      topic_id: linkedTopic,
    });
    await loadTask(task.id);
    await refreshTasks();
  });
$("#refresh-button").onclick = () =>
  action($("#refresh-button"), async () => {
    await refreshSources();
    await refreshTasks();
    if (state.task) await loadTask(state.task.id);
  });
$("#cancel-button").onclick = () =>
  action($("#cancel-button"), async () => {
    await api("task/cancel", { id: state.task.id });
    await loadTask(state.task.id);
  });
$("#resume-button").onclick = () =>
  action($("#resume-button"), async () => {
    await api("task/resume", { id: state.task.id });
    await loadTask(state.task.id);
  });
$("#export-button").onclick = () => {
  const text =
    (state.task.stale ? "> 资料已更新，以下为历史报告，请重新核查。\n\n" : "") +
    state.task.report.markdown;
  const url = URL.createObjectURL(
    new Blob([text], { type: "text/markdown;charset=utf-8" }),
  );
  const a = document.createElement("a");
  a.href = url;
  a.download = state.task.id + ".md";
  a.click();
  URL.revokeObjectURL(url);
};
$("#settings-button").onclick = () =>
  action($("#settings-button"), async () => {
    await refreshStatus();
    const s = state.status;
    $("#setting-model").value = s.model;
    $("#setting-base").value = s.base_url;
    $("#settings-form").elements.api_key.value = "";
    $("#setting-calls").value = s.settings.max_model_calls;
    $("#setting-tokens").value = s.settings.max_total_tokens;
    $("#setting-seconds").value = s.settings.max_seconds;
    $("#setting-rework").value = s.settings.max_rework_rounds;
    $("#settings-dialog").showModal();
  });
$("#settings-form").onsubmit = (event) => {
  event.preventDefault();
  action(event.submitter, async () => {
    await api("settings", Object.fromEntries(new FormData(event.target)));
    $("#settings-dialog").close();
    await refreshStatus();
    notice("模型与预算设置已保存。");
  });
};
$("#docs-button").onclick = () =>
  action($("#docs-button"), async () => {
    const doc = await api("docs");
    $("#inspect-title").textContent = "技术文档";
    $("#inspect-body").innerHTML =
      '<pre class="doc-text">' + escapeHTML(doc.text) + "</pre>";
    $("#inspect-dialog").showModal();
  });
async function init() {
  if (linkedTopic) {
    $("#personal-return").href =
      "/?topic_id=" + encodeURIComponent(linkedTopic);
    $("#conversation-link").hidden = false;
  }
  await Promise.all([refreshStatus(), refreshSources(true), refreshTasks()]);
  const id =
    routeParams.get("task_id") ||
    (linkedTopic ? null : localStorage.getItem("lab-assistant-current-task"));
  if (id) {
    try {
      await loadTask(id);
    } catch {
      localStorage.removeItem("lab-assistant-current-task");
    }
  }
}
init().catch((error) => notice(error.message));
setInterval(async () => {
  if (state.polling || !state.task || !activeStates.has(state.task.status))
    return;
  state.polling = true;
  try {
    await loadTask(state.task.id);
    if (!activeStates.has(state.task.status)) await refreshTasks();
  } catch (error) {
    notice("连接中断，正在重连；后台任务会继续执行。");
  } finally {
    state.polling = false;
  }
}, 2000);
