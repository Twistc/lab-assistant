/* First visit is browser-local, while the public edition's workspace is shared. */
(() => {
  "use strict";
  const KEY = "lab-assistant:onboarding:v1";
  const $ = (s) => document.querySelector(s);
  let step = 0;
  let previousFocus = null;
  let info = {shared: false};
  const dialog = document.createElement("dialog");
  dialog.id = "lab-guide";
  dialog.setAttribute("aria-labelledby", "lab-guide-title");
  document.body.append(dialog);
  const steps = () => [
    {tag: "01 / 认识你的助手", title: "你好，这里是 lab助手", body:
      `<p>由 lxy 独立开发的 Lab Assistant。从一句话开始，把答疑、代码整理和资料研究交给合适的伙伴。</p>
       <div class="lab-guide-roles"><span>小圆 · 日常伙伴 / 主助手</span><span>小希 · 工程搭档</span><span>小知 · 学术研究</span><span>小简 · 轻事务</span></div>
       <p class="lab-guide-note">${info.shared ? "这是好友共享空间，无需注册。所有访问者都能看到对话、文件和记忆；请勿上传私人或敏感信息。" : "每个角色拥有独享记忆，也可以共享公共信息与项目进度。"}</p>`},
    {tag: "02 / 选角色与后台协作", title: "有人陪你聊，也有人帮你做", body:
      `<p>左侧最上方是主助手“日常伙伴 · 小圆”，下面是各位专属伙伴。点击伙伴展开自己的对话记录，点击组内“新对话”就能直接与这位伙伴开始。不确定选谁，就先找小圆。</p>
       <p>复杂任务可以交给小希或小知。你确认交接卡后，伙伴在后台工作，你可以继续聊天；完成结果会回到发起对话。</p>
       <div class="lab-guide-example">试着说：帮我设计一个读书笔记工具，先梳理需求，再建议由哪位伙伴接手。</div>`},
    {tag: "03 / 记忆与项目进度", title: "让下次对话接得上这次", body:
      `<p>顶部“记忆”可以保存、纠正或停用记忆；“项目进度”记录目标、当前阶段和下一步。“上下文”能查看实际生效的信息。</p>
       <p>助手会判断记忆属于公共、角色还是项目；拿不准时会让你选择。</p>
       <p class="lab-guide-note">${info.shared ? "公共记忆在这个共享空间的所有角色间生效。“角色独享”只限制助手自动读取，并不对其他访客保密。" : "例如所有角色都用中文回答，而只有工程搭档遵循某项代码风格。"}</p>`},
    {tag: "04 / 研究与成果", title: "给结论找到可以检查的依据", body:
      `<p>打开“研究工作台”，导入文本或 PDF，也可以载入演示资料。选中资料并提问，就能查看研究进度、引用原文和报告。</p>
       <p>从对话进入研究后，结果会关联这段对话；资料更新后可以重新核查。</p>
       <p class="lab-guide-note">${info.shared ? "文件保存在服务器的对话工作区，可上传、生成和下载。共享版暂不运行系统命令或代码测试。" : "文件、代码和任务进度都可以在个人助手中继续处理。"}</p>`},
  ];
  function seen() { try { return localStorage.getItem(KEY) === "done"; } catch (_) { return false; } }
  function close() {
    try { localStorage.setItem(KEY, "done"); } catch (_) {}
    dialog.close();
    if (previousFocus?.isConnected) previousFocus.focus();
  }
  function render() {
    const item = steps()[step];
    dialog.innerHTML = `<div class="lab-guide-heading"><span>${item.tag}</span><button id="lab-guide-skip" aria-label="关闭新手指引">稍后再看 ×</button></div>
      <img class="lab-guide-avatar" src="/assistant-avatar.jpg" alt="lab助手头像">
      <h2 id="lab-guide-title" tabindex="-1">${item.title}</h2><div class="lab-guide-body">${item.body}</div>
      <div class="lab-guide-footer"><span aria-label="第 ${step + 1} 步，共 4 步">${step + 1} / 4</span>
      <div><button id="lab-guide-prev" ${step === 0 ? "disabled" : ""}>上一步</button>
      <button id="lab-guide-next" class="lab-guide-primary">${step === 3 ? "开始体验" : "下一步"}</button></div></div>
      <p class="lab-guide-footnote">以后可从顶部“新手指引”再次查看。</p>`;
    $("#lab-guide-skip").onclick = close;
    $("#lab-guide-prev").onclick = () => { step--; render(); $("#lab-guide-title").focus(); };
    $("#lab-guide-next").onclick = () => {
      if (step === 3) { close(); return; }
      step++; render(); $("#lab-guide-title").focus();
    };
  }
  function open() {
    previousFocus = document.activeElement;
    step = 0;
    render();
    if (!dialog.open) dialog.showModal();
    $("#lab-guide-title").focus();
  }
  dialog.addEventListener("cancel", (event) => { event.preventDefault(); close(); });
  window.addEventListener("storage", (event) => { if (event.key === KEY && event.newValue === "done" && dialog.open) dialog.close(); });
  const button = document.createElement("button");
  button.id = "lab-guide-open";
  button.className = "quiet";
  button.textContent = "新手指引";
  button.onclick = open;
  ($(".pa-actions") || $(".topbar nav"))?.append(button);
  window.LabAssistant = {openGuide: open};
  window.LabAssistant.ready = fetch("/api/app-info").then((r) => {
    if (!r.ok) throw new Error("应用信息加载失败");
    return r.json();
  }).then((data) => {
    info = data;
    document.documentElement.classList.toggle("lab-shared", info.shared);
    if (info.shared) {
      const banner = document.createElement("div");
      banner.id = "lab-shared-note";
      banner.textContent = "好友共享空间 · 对话、文件和记忆对所有访客可见";
      ($("#personal-bar") || $(".topbar"))?.append(banner);
      const sourceNote = $(".sidebar-note");
      if (sourceNote) sourceNote.textContent = "资料保存在服务器的共享空间。研究时，选中的内容会发送给已配置的模型。";
      // Browser appearance is still editable; admin actions are enforced closed
      // at the HTTP/tool layer, including direct requests and nested tool calls.
      if (typeof window.pushSettingsView === "function") {
        const original = window.pushSettingsView;
        window.pushSettingsView = function (name) {
          if (!["theme", "interface"].includes(name)) {
            window.alert("共享版的模型和服务器设置由站点维护者管理。"); return;
          }
          return original.apply(this, arguments);
        };
      }
    }
    // Never cover a dialog the user has already opened during initial loading.
    if (!seen() && !document.querySelector("dialog[open]")) open();
    return info;
  }).catch(() => { /* A failed settings request must not break chat. Manual guide stays available. */ });
})();
