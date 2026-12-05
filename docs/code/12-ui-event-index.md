# 全量界面控件与事件索引

本文由 `scripts/build_code_atlas.py` 从当前工作区静态提取。链接定位当前源文件；生成日期不表示这些功能均已运行验收。


先读《个人助手按钮链路》《研究与个人面板按钮链路》，再用本表定位具体控件。这里覆盖静态 HTML、可静态还原的 JavaScript 字符串/模板、label/action 菜单对象、onclick/onchange/onsubmit 赋值、事件委托和项目接入的 X6 图事件。重复行可能是同一动作在不同界面的入口。`${…}` 表示运行时内容；仅列出按钮定义不能证明对应服务可用。

## 控件定义

| 页面 / 控件 | 标签 / 标识 | 内联动作或 data 属性 | 生成函数 | 源码 |
|---|---|---|---|---|
| public/agents.js / button | 关闭 | `data-ag-close` | `header` | [31](<../../public/agents.js#L31>) |
| public/agents.js / button | 管理与自定义角色 | `见事件绑定 / 表单提交` | `chooseForNewTopic` | [53](<../../public/agents.js#L53>) |
| public/agents.js / button | ${…} | `见事件绑定 / 表单提交` | `chooseForNewTopic` | [53](<../../public/agents.js#L53>) |
| public/agents.js / button | ${…} | `见事件绑定 / 表单提交` | `openManager` | [85](<../../public/agents.js#L85>) |
| public/agents.js / button | 编辑 | `data-ag-edit` | `openManager / callback@86` | [86](<../../public/agents.js#L86>) |
| public/agents.js / button | 修订记录 | `data-ag-history` | `openManager / callback@86` | [86](<../../public/agents.js#L86>) |
| public/agents.js / button | ${…} | `data-ag-archive` | `openManager / callback@86` | [89](<../../public/agents.js#L89>) |
| public/agents.js / button | 新建角色 | `见事件绑定 / 表单提交` | `openManager` | [90](<../../public/agents.js#L90>) |
| public/cmn-viz.html / div | 晶体网络 | `data-view` | `HTML` | [336](<../../public/cmn-viz.html#L336>) |
| public/cmn-viz.html / div | 实体关系 | `data-view` | `HTML` | [337](<../../public/cmn-viz.html#L337>) |
| public/cmn-viz.html / div | 金字塔结构 | `data-view` | `HTML` | [338](<../../public/cmn-viz.html#L338>) |
| public/cmn-viz.html / button | 缩小 | `见事件绑定 / 表单提交` | `HTML` | [341](<../../public/cmn-viz.html#L341>) |
| public/cmn-viz.html / button | 放大 | `见事件绑定 / 表单提交` | `HTML` | [343](<../../public/cmn-viz.html#L343>) |
| public/cmn-viz.html / button | 适应屏幕 | `见事件绑定 / 表单提交` | `HTML` | [344](<../../public/cmn-viz.html#L344>) |
| public/cmn-viz.html / button | 重置 | `见事件绑定 / 表单提交` | `HTML` | [345](<../../public/cmn-viz.html#L345>) |
| public/cmn-viz.html / button | 刷新 | `见事件绑定 / 表单提交` | `HTML` | [346](<../../public/cmn-viz.html#L346>) |
| public/collaboration.js / button | 公共 · 所有伙伴 | `data-memory` | `renderSnapshot` | [72](<../../public/collaboration.js#L72>) |
| public/collaboration.js / button | 仅这位伙伴 | `data-memory` | `renderSnapshot` | [72](<../../public/collaboration.js#L72>) |
| public/collaboration.js / button | 暂不保存 | `data-memory` | `renderSnapshot` | [72](<../../public/collaboration.js#L72>) |
| public/collaboration.js / button | 当前项目 | `data-memory` | `renderSnapshot` | [74](<../../public/collaboration.js#L74>) |
| public/collaboration.js / textarea | 交接说明 | `data-brief` | `renderSnapshot` | [83](<../../public/collaboration.js#L83>) |
| public/collaboration.js / button | 当前对话继续 | `data-choice` | `renderSnapshot` | [83](<../../public/collaboration.js#L83>) |
| public/collaboration.js / button | 交给${…} | `data-choice` | `renderSnapshot` | [83](<../../public/collaboration.js#L83>) |
| public/collaboration.js / button | 暂不处理 | `data-choice` | `renderSnapshot` | [83](<../../public/collaboration.js#L83>) |
| public/collaboration.js / button | 继续在这里执行 | `data-local` | `renderSnapshot` | [88](<../../public/collaboration.js#L88>) |
| public/collaboration.js / button | ${…} | `data-open` | `renderSnapshot` | [92](<../../public/collaboration.js#L92>) |
| public/collaboration.js / button | 取消任务 | `data-cancel` | `renderSnapshot` | [93](<../../public/collaboration.js#L93>) |
| public/collaboration.js / button | 收起后，可在顶部“后台协作”的任务记录中查看 | `data-dismiss` | `renderSnapshot` | [94](<../../public/collaboration.js#L94>) |
| public/collaboration.js / input | 回答伙伴 | `data-answer-text` | `renderSnapshot` | [98](<../../public/collaboration.js#L98>) |
| public/collaboration.js / button | 发送给伙伴 | `data-answer-submit, data-question` | `renderSnapshot` | [98](<../../public/collaboration.js#L98>) |
| public/collaboration.js / button | ${…} | `data-answer, data-question` | `renderSnapshot / callback@99` | [99](<../../public/collaboration.js#L99>) |
| public/collaboration.js / button | ${…} | `data-open` | `renderHistory / callback@200` | [206](<../../public/collaboration.js#L206>) |
| public/collaboration.js / button | ${…} | `data-card-visibility` | `renderHistory / callback@200` | [207](<../../public/collaboration.js#L207>) |
| public/collaboration.js / button | 关闭 | `data-close` | `button.onclick` | [238](<../../public/collaboration.js#L238>) |
| public/collaboration.js / div |  | `data-task-history` | `button.onclick` | [238](<../../public/collaboration.js#L238>) |
| public/collaboration.js / button | 生成交接卡 | `见事件绑定 / 表单提交` | `button.onclick` | [240](<../../public/collaboration.js#L240>) |
| public/companion-sidebar.js / button | 管理与自定义伙伴 | `data-companion-action` | `sectionTitle` | [68](<../../public/companion-sidebar.js#L68>) |
| public/companion-sidebar.js / button | ${…} ${…}${…} ${…} · ${…} 段对话${…} | `data-companion-action, data-agent-id` | `render` | [105](<../../public/companion-sidebar.js#L105>) |
| public/companion-sidebar.js / button | 0${…}${…}↗ | `data-starter` | `welcomeHTML / callback@198` | [198](<../../public/companion-sidebar.js#L198>) |
| public/index.html / button | ❤ 支持 | `onclick: showDonationModal()` | `HTML` | [1220](<../../public/index.html#L1220>) |
| public/index.html / div | overlay | `onclick: toggleSidebar()` | `HTML` | [1222](<../../public/index.html#L1222>) |
| public/index.html / button | 清除 | `见事件绑定 / 表单提交` | `HTML` | [1231](<../../public/index.html#L1231>) |
| public/index.html / button | 选择伙伴，新建对话 | `onclick: newTopic()` | `HTML` | [1233](<../../public/index.html#L1233>) |
| public/index.html / button | 移动端 | `onclick: openSettings('mobile')` | `HTML` | [1238](<../../public/index.html#L1238>) |
| public/index.html / button | 设置 | `onclick: openSettings()` | `HTML` | [1239](<../../public/index.html#L1239>) |
| public/index.html / button | 状态 | `onclick: openSysMemory()` | `HTML` | [1240](<../../public/index.html#L1240>) |
| public/index.html / button | .sp-back | `onclick: spBackClick()` | `HTML` | [1245](<../../public/index.html#L1245>) |
| public/index.html / div | 📋 变更日志 ✕ | `onclick: closeChangelog(event)` | `HTML` | [1252](<../../public/index.html#L1252>) |
| public/index.html / div | 📋 变更日志 ✕ | `onclick: event.stopPropagation()` | `HTML` | [1253](<../../public/index.html#L1253>) |
| public/index.html / button | ✕ | `onclick: document.getElementById('changelogModal').classList.remove('show')` | `HTML` | [1256](<../../public/index.html#L1256>) |
| public/index.html / div | 状态 ✕ | `onclick: closeSysMemory(event)` | `HTML` | [1261](<../../public/index.html#L1261>) |
| public/index.html / div | 状态 ✕ | `onclick: event.stopPropagation()` | `HTML` | [1262](<../../public/index.html#L1262>) |
| public/index.html / button | ✕ | `onclick: document.getElementById('sysMemoryModal').classList.remove('show')` | `HTML` | [1265](<../../public/index.html#L1265>) |
| public/index.html / div | 加载中… | `onclick: closeFlowChart(event)` | `HTML` | [1272](<../../public/index.html#L1272>) |
| public/index.html / div | 加载中… | `onclick: event.stopPropagation()` | `HTML` | [1273](<../../public/index.html#L1273>) |
| public/index.html / button | ☰ | `onclick: toggleSidebar()` | `HTML` | [1283](<../../public/index.html#L1283>) |
| public/index.html / span | 查看任务流程图 | `onclick: openFlowChart()` | `HTML` | [1286](<../../public/index.html#L1286>) |
| public/index.html / button | 工作区文件（Esc 关闭） | `onclick: toggleFileBrowser()` | `HTML` | [1291](<../../public/index.html#L1291>) |
| public/index.html / button | 调试面板 | `onclick: toggleDebugPanel()` | `HTML` | [1292](<../../public/index.html#L1292>) |
| public/index.html / button | 最小化 | `见事件绑定 / 表单提交` | `HTML` | [1295](<../../public/index.html#L1295>) |
| public/index.html / button | 最大化 | `见事件绑定 / 表单提交` | `HTML` | [1296](<../../public/index.html#L1296>) |
| public/index.html / button | 关闭 | `见事件绑定 / 表单提交` | `HTML` | [1297](<../../public/index.html#L1297>) |
| public/index.html / button | 回到底部 | `onclick: jumpBottom()` | `HTML` | [1302](<../../public/index.html#L1302>) |
| public/index.html / input | fileInput | `onchange: onFileSelect(this)` | `HTML` | [1303](<../../public/index.html#L1303>) |
| public/index.html / button | 添加附件 | `onclick: document.getElementById('fileInput').click()` | `HTML` | [1303](<../../public/index.html#L1303>) |
| public/index.html / textarea | 输入消息… | `onkeydown: onKey(event)` | `HTML` | [1303](<../../public/index.html#L1303>) |
| public/index.html / button | 发送 | `onclick: toggleSend()` | `HTML` | [1303](<../../public/index.html#L1303>) |
| public/index.html / button | 清空 | `onclick: clearDebugLogs()` | `HTML` | [1309](<../../public/index.html#L1309>) |
| public/index.html / button | ⏸ | `onclick: toggleDebugPause()` | `HTML` | [1310](<../../public/index.html#L1310>) |
| public/index.html / button | ✕ | `onclick: toggleDebugPanel()` | `HTML` | [1311](<../../public/index.html#L1311>) |
| public/index.html / button | RPC | `onclick: switchDebugTab('rpc')` | `HTML` | [1315](<../../public/index.html#L1315>) |
| public/index.html / button | API | `onclick: switchDebugTab('api')` | `HTML` | [1316](<../../public/index.html#L1316>) |
| public/index.html / button | 信息 | `onclick: switchDebugTab('info')` | `HTML` | [1317](<../../public/index.html#L1317>) |
| public/index.html / button | 领域 | `onclick: switchDebugTab('domain')` | `HTML` | [1318](<../../public/index.html#L1318>) |
| public/index.html / input | send | `onchange: applyDebugFilter()` | `HTML` | [1322](<../../public/index.html#L1322>) |
| public/index.html / input | recv | `onchange: applyDebugFilter()` | `HTML` | [1323](<../../public/index.html#L1323>) |
| public/index.html / input | tool | `onchange: applyDebugFilter()` | `HTML` | [1324](<../../public/index.html#L1324>) |
| public/index.html / input | error | `onchange: applyDebugFilter()` | `HTML` | [1325](<../../public/index.html#L1325>) |
| public/index.html / input | 请求 | `onchange: applyRawApiFilter()` | `HTML` | [1332](<../../public/index.html#L1332>) |
| public/index.html / input | 响应 | `onchange: applyRawApiFilter()` | `HTML` | [1333](<../../public/index.html#L1333>) |
| public/index.html / input | 只看内容 | `onchange: applyRawApiFilter()` | `HTML` | [1334](<../../public/index.html#L1334>) |
| public/index.html / input | 自动刷新 | `onchange: if(this.checked)fetchRawApiLogs()` | `HTML` | [1335](<../../public/index.html#L1335>) |
| public/index.html / button | 粘贴 | `onclick: pasteFiles()` | `HTML` | [1351](<../../public/index.html#L1351>) |
| public/index.html / button | 修改工作区 | `onclick: openPathPicker(fbWorkspaceAbs)` | `HTML` | [1352](<../../public/index.html#L1352>) |
| public/index.html / button | 队列 | `onclick: toggleXferPanel()` | `HTML` | [1353](<../../public/index.html#L1353>) |
| public/index.html / button | 思维导图 | `onclick: toggleMindMapView()` | `HTML` | [1354](<../../public/index.html#L1354>) |
| public/index.html / button | 资产视图（分组/重复/提及） | `onclick: toggleAssetView()` | `HTML` | [1355](<../../public/index.html#L1355>) |
| public/index.html / button | ✕ | `onclick: closeFileBrowser()` | `HTML` | [1356](<../../public/index.html#L1356>) |
| public/index.html / button | 删除 | `onclick: deleteSelectedFiles()` | `HTML` | [1360](<../../public/index.html#L1360>) |
| public/index.html / button | 重命名 | `onclick: renameSelectedFile()` | `HTML` | [1361](<../../public/index.html#L1361>) |
| public/index.html / button | 复制 | `onclick: copySelectedFiles()` | `HTML` | [1362](<../../public/index.html#L1362>) |
| public/index.html / button | 剪切 | `onclick: cutSelectedFiles()` | `HTML` | [1363](<../../public/index.html#L1363>) |
| public/index.html / button | 下载 | `onclick: downloadSelectedFiles()` | `HTML` | [1364](<../../public/index.html#L1364>) |
| public/index.html / button | 取消 | `onclick: clearFileSelection()` | `HTML` | [1365](<../../public/index.html#L1365>) |
| public/index.html / button | 清除已完成 | `onclick: xferClearDone()` | `HTML` | [1368](<../../public/index.html#L1368>) |
| public/index.html / button | 关闭 | `onclick: toggleXferPanel(false)` | `HTML` | [1368](<../../public/index.html#L1368>) |
| public/index.html / div | imgLightbox | `onclick: closeImgLightbox()` | `HTML` | [1395](<../../public/index.html#L1395>) |
| public/index.html / button | 上一个（←） | `onclick: fvPrev()` | `HTML` | [1400](<../../public/index.html#L1400>) |
| public/index.html / button | 下一个（→） | `onclick: fvNext()` | `HTML` | [1401](<../../public/index.html#L1401>) |
| public/index.html / button | 下载 | `onclick: fvDownload()` | `HTML` | [1402](<../../public/index.html#L1402>) |
| public/index.html / button | 关闭 | `onclick: closeViewer()` | `HTML` | [1403](<../../public/index.html#L1403>) |
| public/index.html / input | fbUploadInput | `onchange: onFbUploadSelect(this)` | `HTML` | [1408](<../../public/index.html#L1408>) |
| public/index.html / button | 上传到当前目录 | `onclick: document.getElementById('fbUploadInput').click()` | `HTML` | [1408](<../../public/index.html#L1408>) |
| public/index.html / div | 📂 选择工作区文件夹 ✕ | `onclick: event.stopPropagation()` | `HTML` | [1413](<../../public/index.html#L1413>) |
| public/index.html / button | ✕ | `onclick: closePathPicker()` | `HTML` | [1416](<../../public/index.html#L1416>) |
| public/index.html / button | 取消 | `onclick: closePathPicker()` | `HTML` | [1425](<../../public/index.html#L1425>) |
| public/index.html / button | 设为当前工作区 | `onclick: setWorkspace()` | `HTML` | [1426](<../../public/index.html#L1426>) |
| public/index.html / div | ❤ 支持 AI ✕ | `onclick: closeDonationModal(event)` | `HTML` | [1431](<../../public/index.html#L1431>) |
| public/index.html / div | ❤ 支持 AI ✕ | `onclick: event.stopPropagation()` | `HTML` | [1432](<../../public/index.html#L1432>) |
| public/index.html / button | ✕ | `onclick: document.getElementById('donationModal').classList.remove('show')` | `HTML` | [1435](<../../public/index.html#L1435>) |
| public/index.html / button | 📋 复制 | `onclick: copyWalletAddress()` | `HTML` | [1453](<../../public/index.html#L1453>) |
| public/index.html / button | 🔑 配置密钥 | `onclick: submitFreeApiKey()` | `HTML` | [1473](<../../public/index.html#L1473>) |
| public/index.html / div | 📤 本次发送给 API 的内容 📋 ✕ | `onclick: closeReqModal(event)` | `HTML` | [1480](<../../public/index.html#L1480>) |
| public/index.html / div | 📤 本次发送给 API 的内容 📋 ✕ | `onclick: event.stopPropagation()` | `HTML` | [1481](<../../public/index.html#L1481>) |
| public/index.html / button | 复制全部内容 | `onclick: copyReqBody()` | `HTML` | [1484](<../../public/index.html#L1484>) |
| public/index.html / button | ✕ | `onclick: document.getElementById('reqModal').classList.remove('show')` | `HTML` | [1485](<../../public/index.html#L1485>) |
| public/index.html / button | 代理模式（站点禁止内嵌时用） | `onclick: wpAct('proxy')` | `HTML` | [10939](<../../public/index.html#L10939>) |
| public/index.html / button | 独立小窗打开 | `onclick: wpAct('window')` | `HTML` | [10940](<../../public/index.html#L10940>) |
| public/index.html / button | 用系统浏览器打开 | `onclick: wpAct('browser')` | `HTML` | [10941](<../../public/index.html#L10941>) |
| public/index.html / button | 最小化 | `onclick: wpMinimize(true)` | `HTML` | [10942](<../../public/index.html#L10942>) |
| public/index.html / button | 关闭 | `onclick: closeWebPip()` | `HTML` | [10943](<../../public/index.html#L10943>) |
| public/index.html / div | ✕ | `onclick: wpMinimize(false)` | `HTML` | [10953](<../../public/index.html#L10953>) |
| public/index.html / span | ✕ | `onclick: event.stopPropagation();wpChipClose()` | `HTML` | [10954](<../../public/index.html#L10954>) |
| public/index.html / button | 重命名 | `data-tid` | `createTopicRow` | [2245](<../../public/index.html#L2245>) |
| public/index.html / button | 删除 | `data-tid` | `createTopicRow` | [2245](<../../public/index.html#L2245>) |
| public/index.html / button | 展开或收起过程 | `onclick: toggleProc(${…})` | `render` | [2481](<../../public/index.html#L2481>) |
| public/index.html / button | 复制完整思考内容；运行中复制当前已返回的内容 | `onclick: copyProcThinking(this,${…})` | `render` | [2481](<../../public/index.html#L2481>) |
| public/index.html / div | ▶🔧 ${…} 个工具调用${…} | `onclick: this.parentElement.classList.toggle('open')` | `render` | [2501](<../../public/index.html#L2501>) |
| public/index.html / img | .msg-att-img | `onclick: openImgLightbox('${…}')` | `render` | [2524](<../../public/index.html#L2524>) |
| public/index.html / div | 💭 任务过程 | `onclick: lazyThink(this)` | `render` | [2541](<../../public/index.html#L2541>) |
| public/index.html / button | 复制思考内容 | `onclick: copyProcThinking(this,${…})` | `render` | [2541](<../../public/index.html#L2541>) |
| public/index.html / button | 复制这条消息 | `onclick: copyMsg(this,${…})` | `render` | [2543](<../../public/index.html#L2543>) |
| public/index.html / a | 点击重发 | `onclick: resendByUid(${…})` | `render` | [2546](<../../public/index.html#L2546>) |
| public/index.html / button | ${…} | `onclick: submitAskUserAnswer(${…})` | `renderAskUserCard` | [3151](<../../public/index.html#L3151>) |
| public/index.html / input | 或直接输入回答… | `onkeydown: if(event.key==='Enter')submitAskUserAnswer(-1)` | `renderAskUserCard` | [3155](<../../public/index.html#L3155>) |
| public/index.html / button | 发送 | `onclick: submitAskUserAnswer(-1)` | `renderAskUserCard` | [3155](<../../public/index.html#L3155>) |
| public/index.html / button | ${…}${…}${…} | `onclick: switchTopic('${…}')` | `fillEmptySuggestions / callback@3583` | [3584](<../../public/index.html#L3584>) |
| public/index.html / span | ✕ | `onclick: removeAttach(${…})` | `renderAttachPreview` | [3876](<../../public/index.html#L3876>) |
| public/index.html / span | ${…} | `onclick: navigateToDir('${…}')` | `renderFileBrowser` | [4614](<../../public/index.html#L4614>) |
| public/index.html / span | ${…} | `onclick: navigateToDir('${…}')` | `renderFileBrowser` | [4617](<../../public/index.html#L4617>) |
| public/index.html / button | 回到工作区 | `onclick: navigateToWorkspace()` | `renderFileBrowser` | [4626](<../../public/index.html#L4626>) |
| public/index.html / button | 重试 | `onclick: xferRetry(${…})` | `renderXfer` | [4881](<../../public/index.html#L4881>) |
| public/index.html / button | 用代理加载 | `onclick: wpAct('proxy')` | `wpShowState` | [5021](<../../public/index.html#L5021>) |
| public/index.html / button | 独立小窗 | `onclick: wpAct('window')` | `wpShowState` | [5021](<../../public/index.html#L5021>) |
| public/index.html / button | 浏览器打开 | `onclick: wpAct('browser')` | `wpShowState` | [5021](<../../public/index.html#L5021>) |
| public/index.html / button | 独立小窗 | `onclick: wpAct('window')` | `wpShowState` | [5029](<../../public/index.html#L5029>) |
| public/index.html / button | 回到网页 | `onclick: wpAct('retry')` | `wpShowState` | [5029](<../../public/index.html#L5029>) |
| public/index.html / button | 重试 | `onclick: wpAct('retry')` | `wpShowState` | [5036](<../../public/index.html#L5036>) |
| public/index.html / button | 用代理加载 | `onclick: wpAct('proxy')` | `wpShowState` | [5036](<../../public/index.html#L5036>) |
| public/index.html / button | 独立小窗 | `onclick: wpAct('window')` | `wpShowState` | [5036](<../../public/index.html#L5036>) |
| public/index.html / button | 浏览器打开 | `onclick: wpAct('browser')` | `wpShowState` | [5036](<../../public/index.html#L5036>) |
| public/index.html / button | 加入下载队列 | `onclick: fvDownload()` | `fvRender` | [5222](<../../public/index.html#L5222>) |
| public/index.html / button | 加入下载队列 | `onclick: fvDownload()` | `fvRender` | [5238](<../../public/index.html#L5238>) |
| public/index.html / button | 返回文件列表 | `onclick: closeAssetView()` | `renderAssetPanel` | [5280](<../../public/index.html#L5280>) |
| public/index.html / div | ${…}${…}${…}${…}${…} | `onclick: openAssetViewerIdx(${…})` | `renderAssetPanel / callback@5283 / callback@5287` | [5293](<../../public/index.html#L5293>) |
| public/index.html / menu-item | 在文件资源管理器中显示 | `action: function(){ fbMenuHide(); fbRevealFile(rel, true); }` | `fbShowContextMenu` | [5596](<../../public/index.html#L5596>) |
| public/index.html / menu-item | 添加到对话${…} | `action: function(){<br>      fbMenuHide();<br>      if(multi&&selFiles.length){<br>        for(var k=0;k<selFiles.length;k++) pendingAttachments.push({filename:fbFullPath(selFiles[k].name),size:selFiles[k].size\|\|0});<br>      }else{<br>        pendingAttachments.push({filename:rel,size:f.size\|\|0});<br>      }<br>      renderAttachPreview();<br>    }` | `fbShowContextMenu` | [5597](<../../public/index.html#L5597>) |
| public/index.html / menu-item | 在新标签页中打开 | `action: function(){ fbMenuHide(); window.open(fvUrl(name),'_blank'); }` | `fbShowContextMenu` | [5606](<../../public/index.html#L5606>) |
| public/index.html / menu-item | 复制路径 | `action: function(){ fbMenuHide(); fbRevealFile(rel, false); }` | `fbShowContextMenu` | [5607](<../../public/index.html#L5607>) |
| public/index.html / menu-item | 重命名 | `action: function(){ fbMenuHide(); fbSelected=[idx]; updateFileSelectionUI(); fbAnchor=idx; renameSelectedFile(); }` | `fbShowContextMenu` | [5608](<../../public/index.html#L5608>) |
| public/index.html / menu-item | 删除${…} | `action: function(){<br>      fbMenuHide();<br>      if(multi) deleteSelectedFiles();<br>      else deleteMissionFile(name);<br>    }` | `fbShowContextMenu` | [5609](<../../public/index.html#L5609>) |
| public/index.html / span | ${…} | `onclick: ppCrumbClick(${…})` | `renderBreadcrumb` | [5689](<../../public/index.html#L5689>) |
| public/index.html / div |  | `onclick: setTheme('black');loadThemeSettings()` | `loadThemeSettings` | [5969](<../../public/index.html#L5969>) |
| public/index.html / div |  | `onclick: setTheme('gray');loadThemeSettings()` | `loadThemeSettings` | [5974](<../../public/index.html#L5974>) |
| public/index.html / div |  | `onclick: setTheme('white');loadThemeSettings()` | `loadThemeSettings` | [5979](<../../public/index.html#L5979>) |
| public/index.html / button | 📋 列表 | `onclick: toggleFragView()` | `openSysMemory` | [6403](<../../public/index.html#L6403>) |
| public/index.html / div | 📋 ${…}${…} | `onclick: viewSkill('${…}')` | `openSysMemory` | [6424](<../../public/index.html#L6424>) |
| public/index.html / button | 取消 | `见事件绑定 / 表单提交` | `fcShowNodeEditor` | [6620](<../../public/index.html#L6620>) |
| public/index.html / button | 确定 | `见事件绑定 / 表单提交` | `fcShowNodeEditor` | [6620](<../../public/index.html#L6620>) |
| public/index.html / menu-item | 重命名 | `action: function(){ var attrs=cell.getAttrs(); var t=(attrs&&attrs.label&&attrs.label.text)?attrs.label.text.replace(/\n/g,' '):''; fcShowNodeEditor(cell, t, origId); }` | `fcShowContextMenu` | [6676](<../../public/index.html#L6676>) |
| public/index.html / menu-item | 复制 ID | `action: function(){ try{ navigator.clipboard.writeText(origId); }catch(_){} fcHideContextMenu(); }` | `fcShowContextMenu` | [6677](<../../public/index.html#L6677>) |
| public/index.html / menu-item | 删除节点 | `action: async function(){<br>      if(!await uiConfirm({title:'删除节点', message:'删除此节点？相关连线也会被移除。', okText:'删除', danger:true})) return;<br>      cell.remove();<br>      var sb=document.getElementById('fcSaveBtn');<br>      if(sb){ sb.textContent='💾 保存*'; sb.style.color='#f2b84b'; }<br>      fcHideContextMenu();<br>    }` | `fcShowContextMenu` | [6678](<../../public/index.html#L6678>) |
| public/index.html / menu-item | 改为单向箭头 | `action: function(){ cell.setData({ edgeType:'flow' }, { overwrite:true }); fcApplyEdgeStyle(cell,'flow'); fcMarkDirty(); fcHideContextMenu(); }` | `fcShowEdgeMenu` | [6749](<../../public/index.html#L6749>) |
| public/index.html / menu-item | 改为双向箭头 | `action: function(){ cell.setData({ edgeType:'bidir' }, { overwrite:true }); fcApplyEdgeStyle(cell,'bidir'); fcMarkDirty(); fcHideContextMenu(); }` | `fcShowEdgeMenu` | [6750](<../../public/index.html#L6750>) |
| public/index.html / menu-item | 删除连线 | `action: function(){ cell.remove(); fcMarkDirty(); fcHideContextMenu(); }` | `fcShowEdgeMenu` | [6751](<../../public/index.html#L6751>) |
| public/index.html / button | 画布设置 | `onclick: fcToggleSettings()` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / button | 切换编辑模式 | `onclick: fcToggleEdit()` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / button | 保存修改 | `onclick: fcSave()` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / button | 关闭 | `onclick: document.getElementById('flowChartModal').classList.remove('show')` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / select | 主题 | `onchange: fcApplyTheme(this.value)` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / select | 布局 | `onchange: fcApplyLayout(this.value)` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / select | 连线 | `onchange: fcApplyRouter(this.value)` | `openFlowChart` | [7621](<../../public/index.html#L7621>) |
| public/index.html / button | ← 返回 | `onclick: openSysMemory()` | `viewSkill` | [7773](<../../public/index.html#L7773>) |
| public/index.html / button | ${…} | `onclick: saveSuggestionFreq('${…}')` | `renderSuggestionSettings / callback@7836` | [7836](<../../public/index.html#L7836>) |
| public/index.html / input |  | `onchange: saveSuggestionEnabled(this.checked)` | `renderSuggestionSettings` | [7838](<../../public/index.html#L7838>) |
| public/index.html / button | 立即生成（消耗约 2k tok） | `onclick: generateSuggestionsNow()` | `renderSuggestionSettings` | [7838](<../../public/index.html#L7838>) |
| public/index.html / button | 📁 选择图片 | `onclick: document.getElementById('avatarFileInput').click()` | `loadAvatarSettings` | [7955](<../../public/index.html#L7955>) |
| public/index.html / button | 🔄 重置为默认 | `onclick: resetAvatar()` | `loadAvatarSettings` | [7959](<../../public/index.html#L7959>) |
| public/index.html / button | 全选 | `onclick: cfgToolsToggleAll(true)` | `loadCompressConfig` | [8073](<../../public/index.html#L8073>) |
| public/index.html / button | 全不选 | `onclick: cfgToolsToggleAll(false)` | `loadCompressConfig` | [8074](<../../public/index.html#L8074>) |
| public/index.html / button | 保存设置 | `onclick: saveCompressConfig()` | `loadCompressConfig` | [8091](<../../public/index.html#L8091>) |
| public/index.html / button | 清空 | `onclick: uiConfirm({title:'清空回收站',message:'永久清空回收站？此操作不可撤销。',okText:'清空',danger:true}).then(function(ok){if(ok)recycleClearAll();})` | `loadRecycleBin` | [8194](<../../public/index.html#L8194>) |
| public/index.html / button | 恢复 | `onclick: recycleRestore('${…}')` | `loadRecycleBin` | [8204](<../../public/index.html#L8204>) |
| public/index.html / div | 主题› | `onclick: pushSettingsView('theme')` | `renderSettingsMenu` | [8233](<../../public/index.html#L8233>) |
| public/index.html / div | 头像设置› | `onclick: pushSettingsView('avatar')` | `renderSettingsMenu` | [8234](<../../public/index.html#L8234>) |
| public/index.html / div | 界面› | `onclick: pushSettingsView('interface')` | `renderSettingsMenu` | [8235](<../../public/index.html#L8235>) |
| public/index.html / div | AI自动建议› | `onclick: pushSettingsView('suggestions')` | `renderSettingsMenu` | [8236](<../../public/index.html#L8236>) |
| public/index.html / div | 模型配置› | `onclick: pushSettingsView('model')` | `renderSettingsMenu` | [8239](<../../public/index.html#L8239>) |
| public/index.html / div | 策略设置› | `onclick: pushSettingsView('compress')` | `renderSettingsMenu` | [8240](<../../public/index.html#L8240>) |
| public/index.html / div | 系统› | `onclick: pushSettingsView('system')` | `renderSettingsMenu` | [8244](<../../public/index.html#L8244>) |
| public/index.html / div | Web设置› | `onclick: pushSettingsView('web')` | `renderSettingsMenu` | [8245](<../../public/index.html#L8245>) |
| public/index.html / div | 回收站› | `onclick: pushSettingsView('recycle')` | `renderSettingsMenu` | [8246](<../../public/index.html#L8246>) |
| public/index.html / div | 变更日志› | `onclick: pushSettingsView('changelog')` | `renderSettingsMenu` | [8249](<../../public/index.html#L8249>) |
| public/index.html / button | 清空缓存 | `onclick: clearLlmCache()` | `renderSettingsMenu` | [8254](<../../public/index.html#L8254>) |
| public/index.html / div | 时间机器› | `onclick: pushSettingsView('versions')` | `renderSettingsMenu` | [8255](<../../public/index.html#L8255>) |
| public/index.html / div | 连接设置› | `onclick: Native.showSettings()` | `renderSettingsMenu` | [8256](<../../public/index.html#L8256>) |
| public/index.html / span | 手动填写｜点一下可向站点重新查询 | `onclick: cpQueryBalance('${…}')` | `cpBalBadge` | [8330](<../../public/index.html#L8330>) |
| public/index.html / span | 点一下查询余额 | `onclick: cpQueryBalance('${…}')` | `cpBalBadge` | [8335](<../../public/index.html#L8335>) |
| public/index.html / span | ${…} | `onclick: cpQueryBalance('${…}')` | `cpBalBadge` | [8339](<../../public/index.html#L8339>) |
| public/index.html / span | ${…} | `onclick: cpQueryBalance('${…}')` | `cpBalBadge` | [8342](<../../public/index.html#L8342>) |
| public/index.html / button | 编辑 | `onclick: openCustomProviderForm('${…}')` | `cpSectionHtml` | [8410](<../../public/index.html#L8410>) |
| public/index.html / button | 删除 | `onclick: deleteCustomProvider('${…}')` | `cpSectionHtml` | [8411](<../../public/index.html#L8411>) |
| public/index.html / button | + 添加第三方模型源 | `onclick: openCustomProviderForm(null)` | `cpSectionHtml` | [8416](<../../public/index.html#L8416>) |
| public/index.html / span | ${…} | `onclick: cpProtoSet('${…}')` | `cpProtoBtns` | [8454](<../../public/index.html#L8454>) |
| public/index.html / button | ${…} | `onclick: cpQueryBalanceForm()` | `cpBalFormHtml` | [8531](<../../public/index.html#L8531>) |
| public/index.html / span | 全选 | `onclick: cpSelectAll(true)` | `cpModelsHtml` | [8636](<../../public/index.html#L8636>) |
| public/index.html / span | 全不选 | `onclick: cpSelectAll(false)` | `cpModelsHtml` | [8637](<../../public/index.html#L8637>) |
| public/index.html / button | 添加 | `onclick: cpAddManualModel()` | `cpModelsHtml` | [8639](<../../public/index.html#L8639>) |
| public/index.html / span | ${…} | `onclick: cpToggleModel(${…})` | `cpModelChips` | [8651](<../../public/index.html#L8651>) |
| public/index.html / span | ${…} | `onclick: cpApplyPreset(${…})` | `renderCustomProviderForm` | [8703](<../../public/index.html#L8703>) |
| public/index.html / span | 清除密钥 | `onclick: cpClearKey()` | `renderCustomProviderForm` | [8714](<../../public/index.html#L8714>) |
| public/index.html / button | ${…} | `onclick: cpProbe()` | `renderCustomProviderForm` | [8728](<../../public/index.html#L8728>) |
| public/index.html / button | 保存 | `onclick: cpSave()` | `renderCustomProviderForm` | [8730](<../../public/index.html#L8730>) |
| public/index.html / button | 返回 | `onclick: loadModelConfig()` | `renderCustomProviderForm` | [8731](<../../public/index.html#L8731>) |
| public/index.html / button | ${…} | `onclick: switchModel('${…}','${…}')` | `loadModelConfig` | [8932](<../../public/index.html#L8932>) |
| public/index.html / button | 配置该模型源 | `onclick: openCustomProviderForm('${…}')` | `loadModelConfig` | [8938](<../../public/index.html#L8938>) |
| public/index.html / button | 配置密钥 | `onclick: toggleKeyEdit('${…}','${…}','${…}','${…}')` | `loadModelConfig` | [8940](<../../public/index.html#L8940>) |
| public/index.html / button | 清除所有密钥 | `onclick: clearAllKeys()` | `loadModelConfig` | [8957](<../../public/index.html#L8957>) |
| public/index.html / button | 保存 | `onclick: saveKey('${…}','${…}','${…}')` | `toggleKeyEdit` | [8991](<../../public/index.html#L8991>) |
| public/index.html / button | 删除 | `onclick: deleteKey('${…}','${…}')` | `toggleKeyEdit` | [8991](<../../public/index.html#L8991>) |
| public/index.html / button | 关闭（后台继续加载） | `见事件绑定 / 表单提交` | `localLlmProgressOverlay` | [9110](<../../public/index.html#L9110>) |
| public/index.html / button | 启动 | `onclick: startLocalLlmFromPanel()` | `localServiceSectionHtml` | [9186](<../../public/index.html#L9186>) |
| public/index.html / button | 停止 | `onclick: stopLocalLlm()` | `localServiceSectionHtml` | [9186](<../../public/index.html#L9186>) |
| public/index.html / button | 修改上下文长度 | `onclick: editLocalLlmCtx()` | `localServiceSectionHtml` | [9186](<../../public/index.html#L9186>) |
| public/index.html / button | 设置 mmproj | `onclick: editLocalLlmMmproj()` | `localServiceSectionHtml` | [9186](<../../public/index.html#L9186>) |
| public/index.html / button | — | `onclick: toggleVisionFallback()` | `localServiceSectionHtml` | [9186](<../../public/index.html#L9186>) |
| public/index.html / button | 保存设置 | `onclick: saveWebConfig()` | `loadWebConfig` | [9460](<../../public/index.html#L9460>) |
| public/index.html / div | ${…}${…} | `onclick: selectArchive(this,'${…}')` | `renderItem` | [9548](<../../public/index.html#L9548>) |
| public/index.html / button | 📥 回滚到选中版本 | `onclick: restoreArchive()` | `loadVersions` | [9559](<../../public/index.html#L9559>) |
| public/index.html / div | .sp-fh-head | `onclick: toggleFhCard(this,${…})` | `loadAiFileHistory` | [9590](<../../public/index.html#L9590>) |
| public/index.html / button | 恢复到此之前 | `onclick: restoreAiFileIdx(${…},${…})` | `toggleFhCard` | [9628](<../../public/index.html#L9628>) |
| public/index.html / div | ${…}${…}${…} | `onclick: toggleDebugEntry(this)` | `renderDebugLogs` | [10336](<../../public/index.html#L10336>) |
| public/index.html / div | 📤 请求${…}${…}📋 | `onclick: toggleRawApiEntry(this)` | `renderRawApiLogs` | [10490](<../../public/index.html#L10490>) |
| public/index.html / button | 复制全部 | `onclick: event.stopPropagation();copyApiBody(this)` | `renderRawApiLogs` | [10490](<../../public/index.html#L10490>) |
| public/index.html / div | 📥 响应${…}HTTP ${…}📋 | `onclick: toggleRawApiEntry(this)` | `renderRawApiLogs` | [10506](<../../public/index.html#L10506>) |
| public/index.html / button | 复制全部 | `onclick: event.stopPropagation();copyApiBody(this)` | `renderRawApiLogs` | [10506](<../../public/index.html#L10506>) |
| public/index.html / div | .debug-entry | `onclick: this.classList.toggle('expanded')` | `loadDebugDomain` | [10680](<../../public/index.html#L10680>) |
| public/index.html / select | ${…} | `onchange: _pairRefresh()` | `renderMobilePairing / callback@10895` | [10901](<../../public/index.html#L10901>) |
| public/index.html / button | 复制连接串 | `onclick: _pairCopy(this)` | `renderMobilePairing / callback@10895` | [10901](<../../public/index.html#L10901>) |
| public/index.html / button | 刷新二维码 | `onclick: _pairRefresh()` | `renderMobilePairing / callback@10895` | [10901](<../../public/index.html#L10901>) |
| public/intelligence.js / button | 关闭 | `见事件绑定 / 表单提交` | `shell` | [36](<../../public/intelligence.js#L36>) |
| public/intelligence.js / button | ${…} | `data-tab` | `shell / callback@37` | [37](<../../public/intelligence.js#L37>) |
| public/intelligence.js / button | 填入千问 Flash 推荐配置 | `见事件绑定 / 表单提交` | `modelFields` | [101](<../../public/intelligence.js#L101>) |
| public/intelligence.js / button | 保存策略 | `见事件绑定 / 表单提交` | `renderConfig` | [114](<../../public/intelligence.js#L114>) |
| public/intelligence.js / button | 保存待审核候选 | `见事件绑定 / 表单提交` | `renderNotes` | [161](<../../public/intelligence.js#L161>) |
| public/intelligence.js / input |  | `data-expiry` | `renderNotes / callback@166` | [166](<../../public/intelligence.js#L166>) |
| public/intelligence.js / select | 不替代${…} | `data-supersedes` | `renderNotes / callback@166` | [166](<../../public/intelligence.js#L166>) |
| public/intelligence.js / button | 应用有效期与替代 | `data-review` | `renderNotes / callback@166` | [166](<../../public/intelligence.js#L166>) |
| public/intelligence.js / button | 修订记录 | `data-history` | `renderNotes / callback@166` | [166](<../../public/intelligence.js#L166>) |
| public/intelligence.js / button | 审核并启用 | `data-review, data-approve` | `renderNotes / callback@166` | [169](<../../public/intelligence.js#L169>) |
| public/intelligence.js / button | 停用 | `data-review` | `renderNotes / callback@166` | [169](<../../public/intelligence.js#L169>) |
| public/intelligence.js / button | 恢复原有角色提示词 | `见事件绑定 / 表单提交` | `renderPrompts` | [189](<../../public/intelligence.js#L189>) |
| public/intelligence.js / button | ${…} | `data-prompt` | `renderPrompts / callback@190` | [190](<../../public/intelligence.js#L190>) |
| public/mindmap.js / button | 添加节点 | `onclick: mmAddNodeBtn()` | `_renderMindMapUI` | [657](<../../public/mindmap.js#L657>) |
| public/mindmap.js / button | 切换编辑模式 | `onclick: mmToggleEdit()` | `_renderMindMapUI` | [658](<../../public/mindmap.js#L658>) |
| public/mindmap.js / button | 撤销 (Ctrl+Z) | `onclick: mmUndo()` | `_renderMindMapUI` | [659](<../../public/mindmap.js#L659>) |
| public/mindmap.js / button | 重做 (Ctrl+Shift+Z) | `onclick: mmRedo()` | `_renderMindMapUI` | [660](<../../public/mindmap.js#L660>) |
| public/mindmap.js / span | 点击适应画布 | `onclick: mmZoomToFit()` | `_renderMindMapUI` | [663](<../../public/mindmap.js#L663>) |
| public/mindmap.js / button | 布局/连线/适应等设置 | `onclick: mmShowSettingsMenu(event)` | `_renderMindMapUI` | [664](<../../public/mindmap.js#L664>) |
| public/mindmap.js / button | 删除 | `见事件绑定 / 表单提交` | `mmShowEditor` | [1486](<../../public/mindmap.js#L1486>) |
| public/mindmap.js / button | 取消 | `见事件绑定 / 表单提交` | `mmShowEditor` | [1486](<../../public/mindmap.js#L1486>) |
| public/mindmap.js / button | 确定 | `见事件绑定 / 表单提交` | `mmShowEditor` | [1486](<../../public/mindmap.js#L1486>) |
| public/mindmap.js / menu-item | 批量删除 | `action: function () {<br>      mmHideMenu();<br>      if (!confirm('确定删除选中的 ' + nodeCount + ' 个节点及其连线？')) return;<br>      cells.forEach(function (c) { try { c.remove(); } catch (_) {} });<br>      try { _mmGraph.cleanSelection(); } catch (_) {}<br>      mmMarkDirty();<br>      mmToast('已删除 ' + nodeCount + ' 个节点');<br>    }` | `mmShowBatchMenu` | [1705](<../../public/mindmap.js#L1705>) |
| public/mindmap.js / menu-item | 改类型 ▸ | `submenu: Object.keys(MM_TYPES).map(function (k) {<br>      return { label: MM_TYPES[k].name, action: function () {<br>        mmHideMenu();<br>        cells.forEach(function (c) { mmChangeNodeType(c, k); });<br>        mmToast('已批量改为「' + MM_TYPES[k].name + '」');<br>      } };<br>    })` | `mmShowBatchMenu` | [1713](<../../public/mindmap.js#L1713>) |
| public/mindmap.js / menu-item | MM_TYPES[k].name | `action: function () {<br>        mmHideMenu();<br>        cells.forEach(function (c) { mmChangeNodeType(c, k); });<br>        mmToast('已批量改为「' + MM_TYPES[k].name + '」');<br>      }` | `mmShowBatchMenu / callback@1713` | [1714](<../../public/mindmap.js#L1714>) |
| public/mindmap.js / menu-item | 改颜色 ▸ | `submenu: MM_EDGE_COLORS.concat([null]).map(function (c) {<br>      return { label: c === null ? '默认色' : '● ' + c, colorName: c === null ? '默认色' : mmColorName(c), action: function () {<br>        mmHideMenu();<br>        cells.forEach(function (cell) { mmChangeNodeColor(cell, c); });<br>        mmToast(c ? '已批量设置颜色' : '已恢复默认色');<br>      } };<br>    })` | `mmShowBatchMenu` | [1720](<../../public/mindmap.js#L1720>) |
| public/mindmap.js / menu-item | c === null ? '默认色' : '● ' + c | `action: function () {<br>        mmHideMenu();<br>        cells.forEach(function (cell) { mmChangeNodeColor(cell, c); });<br>        mmToast(c ? '已批量设置颜色' : '已恢复默认色');<br>      }` | `mmShowBatchMenu / callback@1720` | [1721](<../../public/mindmap.js#L1721>) |
| public/mindmap.js / menu-item | 排列后续枝干 | `action: function () {<br>      mmHideMenu();<br>      var count = 0;<br>      cells.forEach(function (c) { try { mmLayoutSubtree(c, true); count++; } catch (_) {} });<br>      if (count > 0) mmToast('已排列 ' + count + ' 处后续枝干');<br>      mmMarkDirty();<br>    }` | `mmShowBatchMenu` | [1727](<../../public/mindmap.js#L1727>) |
| public/mindmap.js / menu-item | 取消选择 | `action: function () {<br>      mmHideMenu();<br>      try { _mmGraph.cleanSelection(); } catch (_) {}<br>    }` | `mmShowBatchMenu` | [1735](<../../public/mindmap.js#L1735>) |
| public/mindmap.js / menu-item | 编辑 | `action: function () { mmShowEditor(cell); }` | `mmShowMenu` | [1787](<../../public/mindmap.js#L1787>) |
| public/mindmap.js / menu-item | 添加子节点 | `action: function () { mmHideMenu(); mmAddChildNode(cell); }` | `mmShowMenu` | [1788](<../../public/mindmap.js#L1788>) |
| public/mindmap.js / menu-item | 排列后续枝干 | `action: function () { mmHideMenu(); mmLayoutSubtree(cell); }` | `mmShowMenu` | [1789](<../../public/mindmap.js#L1789>) |
| public/mindmap.js / menu-item | 改类型 ▸ | `submenu: Object.keys(MM_TYPES).map(function (k) {<br>      return { label: ((d.type \|\| 'idea') === k ? '✓ ' : '') + MM_TYPES[k].name, action: function () { mmHideMenu(); mmChangeNodeType(cell, k); } };<br>    })` | `mmShowMenu` | [1790](<../../public/mindmap.js#L1790>) |
| public/mindmap.js / menu-item | ((d.type \|\| 'idea') === k ? '✓ ' : '') + MM_TYPES[k].name | `action: function () { mmHideMenu(); mmChangeNodeType(cell, k); }` | `mmShowMenu / callback@1790` | [1791](<../../public/mindmap.js#L1791>) |
| public/mindmap.js / menu-item | 改颜色 ▸ | `submenu: MM_EDGE_COLORS.concat(['#e8eaed', null]).map(function (c) {<br>      return { label: (d.color === c ? '✓ ' : '') + (c === null ? '默认色' : '● ' + c), colorName: c === null ? '默认色' : mmColorName(c), action: function () { mmHideMenu(); mmChangeNodeColor(cell, c); } };<br>    })` | `mmShowMenu` | [1793](<../../public/mindmap.js#L1793>) |
| public/mindmap.js / menu-item | (d.color === c ? '✓ ' : '') + (c === null ? '默认色' : '● ' + c) | `action: function () { mmHideMenu(); mmChangeNodeColor(cell, c); }` | `mmShowMenu / callback@1793` | [1794](<../../public/mindmap.js#L1794>) |
| public/mindmap.js / menu-item | 折叠/展开子节点 | `action: function () { mmHideMenu(); mmToggleCollapse(cell); }` | `mmShowMenu` | [1796](<../../public/mindmap.js#L1796>) |
| public/mindmap.js / menu-item | 让lab助手展开 | `action: function () { mmHideMenu(); mmAskMainChat('expand', cell); }` | `mmShowMenu` | [1798](<../../public/mindmap.js#L1798>) |
| public/mindmap.js / menu-item | 让lab助手分析 | `action: function () { mmHideMenu(); mmAskMainChat('analyze', cell); }` | `mmShowMenu` | [1799](<../../public/mindmap.js#L1799>) |
| public/mindmap.js / menu-item | 让lab助手找关联 | `action: function () { mmHideMenu(); mmAskMainChat('relate', cell); }` | `mmShowMenu` | [1800](<../../public/mindmap.js#L1800>) |
| public/mindmap.js / menu-item | 复制 ID | `action: function () { var dd = cell.getData() \|\| {}; try { navigator.clipboard.writeText(dd.id \|\| cell.id); } catch (_) {} mmHideMenu(); }` | `mmShowMenu` | [1802](<../../public/mindmap.js#L1802>) |
| public/mindmap.js / menu-item | 删除 | `action: function () { cell.remove(); mmMarkDirty(); mmHideMenu(); }` | `mmShowMenu` | [1803](<../../public/mindmap.js#L1803>) |
| public/mindmap.js / menu-item | 打开流程图 | `action: function () { mmHideMenu(); openFlowChart(); }` | `mmShowMenu` | [1809](<../../public/mindmap.js#L1809>) |
| public/mindmap.js / menu-item | 添加节点 | `action: function () { mmHideMenu(); mmAddNodeAt(gx, gy); }` | `mmShowBlankMenu` | [1845](<../../public/mindmap.js#L1845>) |
| public/mindmap.js / menu-item | (k === curRouter ? '✓ ' : '') + MM_ROUTERS[k].name | `action: function () {<br>      var d = cell.getData() \|\| {};<br>      d.router = k; cell.setData(d);<br>      _mmSyncEdgeField(cell, { router: k });  // 直接同步到 _mmData，确保保存<br>      // 增量更新单条边（router 变化时 _mmSyncEdgeCell 会重建该边），不重建整个 graph<br>      _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: d.style, router: k, color: d.color, dash: d.dash });<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu / callback@1888` | [1889](<../../public/mindmap.js#L1889>) |
| public/mindmap.js / menu-item | ${…}跟随全局 | `action: function () {<br>    var d = cell.getData() \|\| {};<br>    d.router = null; cell.setData(d);<br>    _mmSyncEdgeField(cell, { router: null });<br>    // router 从有变 null（跟随全局），需要重建边应用全局 router<br>    _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: d.style, router: null, color: d.color, dash: d.dash });<br>    mmMarkDirty();<br>  }` | `mmShowEdgeMenu` | [1899](<../../public/mindmap.js#L1899>) |
| public/mindmap.js / menu-item | ${…}● ${…} | `action: function () {<br>      var d = cell.getData() \|\| {};<br>      d.color = c; cell.setData(d);<br>      _mmSyncEdgeField(cell, { color: c });<br>      _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: d.style, router: d.router, color: c, dash: d.dash });<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu / callback@1909` | [1910](<../../public/mindmap.js#L1910>) |
| public/mindmap.js / menu-item | ${…}默认色 | `action: function () {<br>    var d = cell.getData() \|\| {};<br>    d.color = null; cell.setData(d);<br>    _mmSyncEdgeField(cell, { color: null });<br>    _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: d.style, router: d.router, color: null, dash: d.dash });<br>    mmMarkDirty();<br>  }` | `mmShowEdgeMenu` | [1918](<../../public/mindmap.js#L1918>) |
| public/mindmap.js / menu-item | ${…}实线 | `action: function () {<br>      var d = cell.getData() \|\| {}; d.dash = 'solid'; d.style = 'solid'; cell.setData(d);<br>      _mmSyncEdgeField(cell, { dash: 'solid', style: 'solid' });<br>      _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: 'solid', router: d.router, color: d.color, dash: 'solid' });<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu` | [1928](<../../public/mindmap.js#L1928>) |
| public/mindmap.js / menu-item | ${…}虚线 | `action: function () {<br>      var d = cell.getData() \|\| {}; d.dash = 'dashed'; d.style = 'dashed'; cell.setData(d);<br>      _mmSyncEdgeField(cell, { dash: 'dashed', style: 'dashed' });<br>      _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: 'dashed', router: d.router, color: d.color, dash: 'dashed' });<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu` | [1934](<../../public/mindmap.js#L1934>) |
| public/mindmap.js / menu-item | 连线样式 ▸ | `submenu: routerItems` | `mmShowEdgeMenu` | [1944](<../../public/mindmap.js#L1944>) |
| public/mindmap.js / menu-item | 颜色 ▸ | `submenu: colorItems` | `mmShowEdgeMenu` | [1945](<../../public/mindmap.js#L1945>) |
| public/mindmap.js / menu-item | 线型 ▸ | `submenu: lineStyleItems` | `mmShowEdgeMenu` | [1946](<../../public/mindmap.js#L1946>) |
| public/mindmap.js / menu-item | ${…}双向箭头 | `action: function () {<br>      var d = cell.getData() \|\| {};<br>      var nb = !curBidir;<br>      d.bidir = nb; cell.setData(d);<br>      _mmSyncEdgeField(cell, { bidir: nb });<br>      _mmSyncEdgeCell(cell, { id: d.id, source: cell.getSourceCellId(), target: cell.getTargetCellId(), label: d.label, style: d.style, router: d.router, color: d.color, dash: d.dash, bidir: nb });<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu` | [1947](<../../public/mindmap.js#L1947>) |
| public/mindmap.js / menu-item | 编辑标签 | `action: function () {<br>      mmShowLabelEditor(cell, edata.label \|\| '', function (nl) {<br>        var d = cell.getData() \|\| {};<br>        d.label = nl; cell.setData(d);<br>        _mmSyncEdgeField(cell, { label: nl });<br>        // 直接更新 label 渲染（文字色跟随当前线颜色）<br>        if (nl) {<br>          try {<br>            cell.setLabels([{ position: 0.5, markup: [{ tagName: 'rect', selector: 'bg' }, { tagName: 'text', selector: 'label' }], attrs: { label: { text: nl, fontSize: 12, fill: '#000', fontWeight: 600, textAnchor: 'middle', textVerticalAnchor: 'middle' }, bg: { ref: 'label', refX: -3, refY: -2, refWidth: 6, refHeight: 4, fill: d.color \|\| '#e8eaed', stroke: 'none' } } }]);<br>          } catch (_) {}<br>        } else {<br>          try { cell.setLabels([]); } catch (_) {}<br>        }<br>        mmMarkDirty();<br>      });<br>    }` | `mmShowEdgeMenu` | [1956](<../../public/mindmap.js#L1956>) |
| public/mindmap.js / menu-item | 删除连线 | `action: function () {<br>      cell.remove();<br>      mmMarkDirty();<br>    }` | `mmShowEdgeMenu` | [1972](<../../public/mindmap.js#L1972>) |
| public/mindmap.js / menu-item | (k === _mmLayoutKey ? '✓ ' : '') + MM_LAYOUTS[k].name | `action: function () { mmHideMenu(); mmApplyLayout(k); }` | `mmShowSettingsMenu / callback@2768` | [2769](<../../public/mindmap.js#L2769>) |
| public/mindmap.js / menu-item | (k === _mmRouterKey ? '✓ ' : '') + MM_ROUTERS[k].name | `action: function () { mmHideMenu(); mmApplyRouter(k); }` | `mmShowSettingsMenu / callback@2772` | [2773](<../../public/mindmap.js#L2773>) |
| public/mindmap.js / menu-item | 自动布局 | `action: function () { mmHideMenu(); mmAutoLayout(); }` | `mmShowSettingsMenu` | [2777](<../../public/mindmap.js#L2777>) |
| public/mindmap.js / menu-item | 适应画布 | `action: function () { mmHideMenu(); mmZoomToFit(); }` | `mmShowSettingsMenu` | [2778](<../../public/mindmap.js#L2778>) |
| public/mindmap.js / menu-item | 布局算法 ▸ | `submenu: layoutItems` | `mmShowSettingsMenu` | [2780](<../../public/mindmap.js#L2780>) |
| public/mindmap.js / menu-item | 连线样式 ▸ | `submenu: routerItems` | `mmShowSettingsMenu` | [2781](<../../public/mindmap.js#L2781>) |
| public/mindmap.js / button | 取消 | `onclick: mmCancelConnect()` | `mmUpdateMobileBar` | [2857](<../../public/mindmap.js#L2857>) |
| public/mindmap.js / menu-item | 编辑 | `action: function () { mmShowEditor(_mmSelectedCell); }` | `mmUpdateMobileBar` | [2862](<../../public/mindmap.js#L2862>) |
| public/mindmap.js / menu-item | 连线 | `action: function () { _mmConnectMode = true; mmUpdateMobileBar(); }` | `mmUpdateMobileBar` | [2863](<../../public/mindmap.js#L2863>) |
| public/mindmap.js / menu-item | 子节点 | `action: function () { mmAddChildNode(_mmSelectedCell); }` | `mmUpdateMobileBar` | [2864](<../../public/mindmap.js#L2864>) |
| public/mindmap.js / menu-item | 排列 | `action: function () { mmLayoutSubtree(_mmSelectedCell); }` | `mmUpdateMobileBar` | [2865](<../../public/mindmap.js#L2865>) |
| public/mindmap.js / menu-item | 菜单 | `action: function () {<br>      var fe = { clientX: window.innerWidth / 2, clientY: window.innerHeight / 2, preventDefault: function () {} };<br>      mmShowMenu(fe, _mmSelectedCell);<br>    }` | `mmUpdateMobileBar` | [2866](<../../public/mindmap.js#L2866>) |
| public/mindmap.js / menu-item | 删除 | `action: function () { _mmSelectedCell.remove(); mmMarkDirty(); mmClearSelection(); }` | `mmUpdateMobileBar` | [2870](<../../public/mindmap.js#L2870>) |
| public/mindmap.js / menu-item | 样式 | `action: function () {<br>      var fe = { clientX: window.innerWidth / 2, clientY: window.innerHeight / 2, preventDefault: function () {} };<br>      mmShowEdgeMenu(fe, _mmSelectedCell);<br>    }` | `mmUpdateMobileBar` | [2873](<../../public/mindmap.js#L2873>) |
| public/mindmap.js / menu-item | 标签 | `action: function () {<br>      mmShowLabelEditor(_mmSelectedCell, (_mmSelectedCell.getData() \|\| {}).label \|\| '', function (nl) {<br>        var d = _mmSelectedCell.getData() \|\| {};<br>        d.label = nl; _mmSelectedCell.setData(d);<br>        _mmSyncEdgeField(_mmSelectedCell, { label: nl });<br>        if (nl) {<br>          try { _mmSelectedCell.setLabels([{ position: 0.5, markup: [{ tagName: 'rect', selector: 'bg' }, { tagName: 'text', selector: 'label' }], attrs: { label: { text: nl, fontSize: 12, fill: '#000', fontWeight: 600, textAnchor: 'middle', textVerticalAnchor: 'middle' }, bg: { ref: 'label', refX: -3, refY: -2, refWidth: 6, refHeight: 4, fill: d.color \|\| '#e8eaed', stroke: 'none' } } }]); } catch (_) {}<br>        } else { try { _mmSelectedCell.setLabels([]); } catch (_) {} }<br>        mmMarkDirty();<br>      });<br>    }` | `mmUpdateMobileBar` | [2877](<../../public/mindmap.js#L2877>) |
| public/mindmap.js / menu-item | 删除 | `action: function () { _mmSelectedCell.remove(); mmMarkDirty(); mmClearSelection(); }` | `mmUpdateMobileBar` | [2888](<../../public/mindmap.js#L2888>) |
| public/mindmap.js / button | ${…} | `onclick: mmBarAction(${…})` | `mmUpdateMobileBar / callback@2890` | [2891](<../../public/mindmap.js#L2891>) |
| public/mindmap.js / button | 取消 | `见事件绑定 / 表单提交` | `mmShowLabelEditor` | [2947](<../../public/mindmap.js#L2947>) |
| public/mindmap.js / button | 确定 | `见事件绑定 / 表单提交` | `mmShowLabelEditor` | [2947](<../../public/mindmap.js#L2947>) |
| public/onboarding.js / button | 关闭新手指引 | `见事件绑定 / 表单提交` | `render` | [39](<../../public/onboarding.js#L39>) |
| public/onboarding.js / button | 上一步 | `见事件绑定 / 表单提交` | `render` | [39](<../../public/onboarding.js#L39>) |
| public/onboarding.js / button | ${…} | `见事件绑定 / 表单提交` | `render` | [39](<../../public/onboarding.js#L39>) |
| public/personal.js / button | 管理角色 | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | 交接对话 | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | 项目进度 | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | 记忆 | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | 上下文 | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | 研究工作台 ↗ | `见事件绑定 / 表单提交` | `callback@2` | [34](<../../public/personal.js#L34>) |
| public/personal.js / button | ${…} · ${…} | `data-pa-task` | `refresh / callback@96` | [97](<../../public/personal.js#L97>) |
| public/personal.js / button | 关闭 | `见事件绑定 / 表单提交` | `heading` | [109](<../../public/personal.js#L109>) |
| public/personal.js / button | 应用关联 | `见事件绑定 / 表单提交` | `openProject` | [136](<../../public/personal.js#L136>) |
| public/personal.js / button | 新建项目对话 | `见事件绑定 / 表单提交` | `openProject` | [136](<../../public/personal.js#L136>) |
| public/personal.js / button | 保存项目进度 | `见事件绑定 / 表单提交` | `openProject` | [136](<../../public/personal.js#L136>) |
| public/personal.js / button | 保存记忆 | `见事件绑定 / 表单提交` | `openMemories` | [194](<../../public/personal.js#L194>) |
| public/personal.js / button | 取消修改 | `见事件绑定 / 表单提交` | `openMemories` | [194](<../../public/personal.js#L194>) |
| public/personal.js / button | 修改 | `data-pa-edit` | `openMemories / callback@200` | [200](<../../public/personal.js#L200>) |
| public/personal.js / button | 修订记录 | `data-pa-history` | `openMemories / callback@200` | [200](<../../public/personal.js#L200>) |
| public/personal.js / button | 停止使用 | `data-pa-forget` | `openMemories / callback@200` | [200](<../../public/personal.js#L200>) |
| public/personal.js / button | 复制到公共 | `data-pa-share` | `openMemories / callback@200` | [200](<../../public/personal.js#L200>) |
| public/personal.js / button | 回到来源对话 | `见事件绑定 / 表单提交` | `openContext` | [288](<../../public/personal.js#L288>) |
| public/research.html / button | 模型与预算 | `见事件绑定 / 表单提交` | `HTML` | [17](<../../public/research.html#L17>) |
| public/research.html / button | 技术文档 | `见事件绑定 / 表单提交` | `HTML` | [18](<../../public/research.html#L18>) |
| public/research.html / button | ＋ 导入文件 | `见事件绑定 / 表单提交` | `HTML` | [30](<../../public/research.html#L30>) |
| public/research.html / button | 粘贴文本 | `见事件绑定 / 表单提交` | `HTML` | [31](<../../public/research.html#L31>) |
| public/research.html / button | 载入两份演示资料 ↗ | `见事件绑定 / 表单提交` | `HTML` | [43](<../../public/research.html#L43>) |
| public/research.html / button | 刷新 | `见事件绑定 / 表单提交` | `HTML` | [48](<../../public/research.html#L48>) |
| public/research.html / button | 开始研究 ↗ | `见事件绑定 / 表单提交` | `HTML` | [84](<../../public/research.html#L84>) |
| public/research.html / button | 取消 | `见事件绑定 / 表单提交` | `HTML` | [115](<../../public/research.html#L115>) |
| public/research.html / button | 继续 / 重新核查 | `见事件绑定 / 表单提交` | `HTML` | [116](<../../public/research.html#L116>) |
| public/research.html / button | 导出报告 | `见事件绑定 / 表单提交` | `HTML` | [118](<../../public/research.html#L118>) |
| public/research.html / button | 关闭 ✕ | `data-close` | `HTML` | [159](<../../public/research.html#L159>) |
| public/research.html / button | 删除资料 | `见事件绑定 / 表单提交` | `HTML` | [176](<../../public/research.html#L176>) |
| public/research.html / button | 保存资料 | `见事件绑定 / 表单提交` | `HTML` | [178](<../../public/research.html#L178>) |
| public/research.html / button | 关闭 ✕ | `data-close` | `HTML` | [185](<../../public/research.html#L185>) |
| public/research.html / button | 关闭 ✕ | `data-close` | `HTML` | [193](<../../public/research.html#L193>) |
| public/research.html / button | 保存设置 | `见事件绑定 / 表单提交` | `HTML` | [239](<../../public/research.html#L239>) |
| public/research.js / input |  | `data-source` | `refreshSources / callback@93` | [94](<../../public/research.js#L94>) |
| public/research.js / button | 编辑 / 更新 | `data-edit` | `refreshSources / callback@93` | [94](<../../public/research.js#L94>) |
| public/research.js / button | 查看记忆 | `data-memory` | `refreshSources / callback@93` | [94](<../../public/research.js#L94>) |
| public/research.js / button | ${…}${…}${…} · ${…} | `data-task` | `refreshTasks / callback@105` | [106](<../../public/research.js#L106>) |
| public/research.js / button | 查看完整原文片段 ↗ | `data-evidence` | `renderTask / callback@186 / callback@187` | [187](<../../public/research.js#L187>) |
| public/research.js / button | 查看结果 | `data-output` | `renderTask / callback@216` | [217](<../../public/research.js#L217>) |
| public/research.js / button | ${…} | `data-evidence` | `inspectMemory / callback@242` | [243](<../../public/research.js#L243>) |
| public/research.js / button | 展开 ${…} | `data-evidence` | `inspectEvidence / callback@253` | [253](<../../public/research.js#L253>) |

## 事件绑定与委托

| 事件 / 目标 | 处理器（节选，完整见源码地图） | 源码 |
|---|---|---|
| `click picker.querySelector("[data-ag-close]").onclick` | `() => picker.close()` | [public/agents.js:63](<../../public/agents.js#L63>) |
| `click picker.querySelector("#agent-open-manager").onclick` | `() => openManager().catch((e) => message(picker, e.message))` | [public/agents.js:64](<../../public/agents.js#L64>) |
| `submit picker.querySelector("form").onsubmit` | `(event) => { event.preventDefault(); const agentId = new FormData(event.target).get("agent"); const payload = {agent_id: agentId}; if (source) Object.assign(payload, {source_topic_id: sourceId, handoff_brief: picker.querySelector("#agent-handoff-brief").value.trim(), share_project: !!picker.querySelector("#agent-share-project")?.checked}); try { localStorage.setItem("lab-assistant:las` | [public/agents.js:66](<../../public/agents.js#L66>) |
| `click manager.querySelector("[data-ag-close]").onclick` | `() => manager.close()` | [public/agents.js:99](<../../public/agents.js#L99>) |
| `click manager.querySelector("#agent-reset")` | `() => openManager().catch((e) => message(manager, e.message))` | [public/agents.js:100](<../../public/agents.js#L100>) |
| `click manager.querySelector(".ag-profile-list").onclick` | `(event) => { const button = event.target.closest("button"); if (!button) return; const id = button.dataset.agEdit \|\| button.dataset.agHistory \|\| button.dataset.agArchive; const role = profiles.find((agent) => agent.id === id); action(manager, button, async () => { if (button.dataset.agEdit) { await openManager(id); manager.querySelector("#agent-profile-form").scrollIntoView({bl` | [public/agents.js:101](<../../public/agents.js#L101>) |
| `submit manager.querySelector("form").onsubmit` | `(event) => { event.preventDefault(); const fields = Object.fromEntries(new FormData(event.target)); action(manager, event.submitter, async () => { const saved = await api("/api/personal/agents", {...fields, ...(editing ? {agent_id: editing.id, expected_revision: editing.revision, status: editing.status} : {})}); await openManager(saved.id); message(manager, "已保存。新建对话时可以选择这位伙伴。"` | [public/agents.js:123](<../../public/agents.js#L123>) |
| `wheel container` | `(e) => { if (!graph) return; e.preventDefault(); const factor = e.deltaY > 0 ? 0.9 : 1.1; const current = graph.zoom(); const next = Math.max(0.2, Math.min(3, current * factor)); const point = graph.clientToLocal(e.clientX, e.clientY); graph.zoomTo(next, { center: point }); updateZoomDisplay(); }` | [public/cmn-viz.html:430](<../../public/cmn-viz.html#L430>) |
| `node:click graph` | `({ node }) => { showDetail(node.getData()); }` | [public/cmn-viz.html:441](<../../public/cmn-viz.html#L441>) |
| `blank:click graph` | `() => { hideDetail(); }` | [public/cmn-viz.html:444](<../../public/cmn-viz.html#L444>) |
| `click document.getElementById('detail-close')` | `hideDetail` | [public/cmn-viz.html:657](<../../public/cmn-viz.html#L657>) |
| `click el` | `() => { selectedFile = el.dataset.path; list.querySelectorAll('.file-item').forEach(x => x.classList.remove('active')); el.classList.add('active'); loadView('pyramid'); }` | [public/cmn-viz.html:858](<../../public/cmn-viz.html#L858>) |
| `click document.querySelector('.tabs')` | `(e) => { const tab = e.target.closest('.tab'); if (!tab) return; const view = tab.dataset.view; currentView = view; // 先更新 currentView，renderSidebar 依赖它 // 统一切换 tab active 状态（pyramid 不走 loadView，需在此切换） document.querySelectorAll('.tab').forEach(t => { t.classList.toggle('active', t.dataset.view === view); }); renderSidebar(); if (view === 'pyramid') { document.getElementById('em` | [public/cmn-viz.html:871](<../../public/cmn-viz.html#L871>) |
| `click document.getElementById('btn-refresh')` | `() => { if (currentView === 'pyramid' && !selectedFile) { loadFileList(); } else { loadView(currentView); } }` | [public/cmn-viz.html:891](<../../public/cmn-viz.html#L891>) |
| `click document.getElementById('btn-zoom-in')` | `() => { if (!graph) return; graph.zoomTo(graph.zoom() * 1.2); updateZoomDisplay(); }` | [public/cmn-viz.html:899](<../../public/cmn-viz.html#L899>) |
| `click document.getElementById('btn-zoom-out')` | `() => { if (!graph) return; graph.zoomTo(graph.zoom() * 0.8); updateZoomDisplay(); }` | [public/cmn-viz.html:904](<../../public/cmn-viz.html#L904>) |
| `click document.getElementById('btn-fit')` | `() => { if (!graph) return; graph.zoomToFit({ padding: 30, maxScale: 1.5 }); updateZoomDisplay(); }` | [public/cmn-viz.html:909](<../../public/cmn-viz.html#L909>) |
| `click document.getElementById('btn-reset')` | `() => { if (!graph) return; graph.zoomTo(1); graph.centerContent(); updateZoomDisplay(); }` | [public/cmn-viz.html:914](<../../public/cmn-viz.html#L914>) |
| `click panel` | `async (event) => { const button = event.target.closest("button"), article = button?.closest(".co-card"); if (!button \|\| !article) return; if (observed !== current() \|\| observedSeq !== window.switchSeq) { refresh(); return; } const tid = observed, seq = window.switchSeq, id = article.dataset.id; button.disabled = true; try { if (button.hasAttribute("data-dismiss")) { setDismisse` | [public/collaboration.js:153](<../../public/collaboration.js#L153>) |
| `click dialog` | `async event => { const control = event.target.closest("[data-card-visibility], [data-open]"); if (!control) return; const tid = dialogTopic, seq = dialogSeq; if (current() !== tid \|\| window.switchSeq !== seq) { dialog.close(); return; } control.disabled = true; try { if (control.dataset.cardVisibility) { const id = control.closest("[data-task-id]").dataset.taskId; setDismissed(` | [public/collaboration.js:210](<../../public/collaboration.js#L210>) |
| `click button.onclick` | `async () => { switchView(); const tid = current(), seq = window.switchSeq, request = ++dialogRequest; if (!tid) { notice.textContent = "请先与主助手新建一段对话。"; return; } try { const [state, catalog, data] = await Promise.all([api("state", tid), api("agents", tid), api("collaboration", tid)]); if (current() !== tid \|\| window.switchSeq !== seq \|\| request !== dialogRequest) return; dialog` | [public/collaboration.js:229](<../../public/collaboration.js#L229>) |
| `click dialog.querySelector("[data-close]").onclick` | `() => dialog.close()` | [public/collaboration.js:247](<../../public/collaboration.js#L247>) |
| `submit form.onsubmit` | `async (event) => { event.preventDefault(); if (current() !== tid \|\| window.switchSeq !== seq) { dialog.close(); return; } const submit = event.submitter; if (submit) submit.disabled = true; try { await api("delegation/offer", tid, {...Object.fromEntries(new FormData(form)), request_id:requestId}); if (form.isConnected && dialogTopic === tid && dialogSeq === seq) dialog.close();` | [public/collaboration.js:250](<../../public/collaboration.js#L250>) |
| `click document.querySelector("#topicList")` | `handleAction` | [public/companion-sidebar.js:202](<../../public/companion-sidebar.js#L202>) |
| `click document.querySelector("#chatBox")` | `event => { const button = event.target.closest("[data-starter]"); if (!button) return; const input = document.querySelector("#msgInput"); if (input.value.trim()) { input.focus(); return; } input.value = button.dataset.starter; input.dispatchEvent(new Event("input", {bubbles: true})); window.saveDraft?.(); input.focus(); }` | [public/companion-sidebar.js:203](<../../public/companion-sidebar.js#L203>) |
| `click tokenDisplay.onclick` | `null` | [public/index.html:1883](<../../public/index.html#L1883>) |
| `click tokenDisplay.onclick` | `function(){ showReqModal(); }` | [public/index.html:1884](<../../public/index.html#L1884>) |
| `input searchInputEl` | `function(){ var v=searchInputEl.value; if(searchWrapEl) searchWrapEl.classList.toggle('has-val', !!v); if(_searchTimer){ clearTimeout(_searchTimer); _searchTimer=null; } if(!v.trim()){ ssExit(); return; } _searchTimer=setTimeout(function(){ ssRun(v.trim()); }, 220); }` | [public/index.html:2068](<../../public/index.html#L2068>) |
| `keydown searchInputEl` | `function(e){ e.stopPropagation(); if(e.key==='Escape'){ e.preventDefault(); ssClear(); } else if(e.key==='Enter'){ e.preventDefault(); var v=searchInputEl.value.trim(); if(v) ssRun(v); } }` | [public/index.html:2075](<../../public/index.html#L2075>) |
| `click searchClearEl` | `function(){ ssClear(); try{ searchInputEl.focus(); }catch(_e){} }` | [public/index.html:2080](<../../public/index.html#L2080>) |
| `click item.onclick` | `function(){ var first=(hit.messages&&hit.messages.length)?hit.messages[0]:null; ssGoto(hit.id, first?first.id:0); }` | [public/index.html:2155](<../../public/index.html#L2155>) |
| `keydown item.onkeydown` | `function(ev){ if(ev.key==='Enter'\|\|ev.key===' '){ ev.preventDefault(); item.click(); } }` | [public/index.html:2225](<../../public/index.html#L2225>) |
| `click item.onclick` | `(function(topic){ return function(ev){ if(topicSwipeOpen){ closeTopicSwipe(); ev.preventDefault(); return; } switchTopic(topic.id); }; })(t)` | [public/index.html:2226](<../../public/index.html#L2226>) |
| `click actions.querySelector('.act-rename').onclick` | `function(ev){ ev.stopPropagation(); renameTopicItem(topic.id, topic.title); }` | [public/index.html:2249](<../../public/index.html#L2249>) |
| `click actions.querySelector('.act-delete').onclick` | `function(ev){ ev.stopPropagation(); deleteTopicItem(topic.id); }` | [public/index.html:2250](<../../public/index.html#L2250>) |
| `click _lmr.onclick` | `function(){ loadMoreMessages(); }` | [public/index.html:2470](<../../public/index.html#L2470>) |
| `touchstart chatBox` | `function(e){ _pullY0=(e.touches&&e.touches[0])?e.touches[0].clientY:null; _pulling=false; chatBox.classList.remove('pull-rebound'); }` | [public/index.html:3049](<../../public/index.html#L3049>) |
| `touchend chatBox` | `_pullEnd` | [public/index.html:3075](<../../public/index.html#L3075>) |
| `click holder` | `function(e){ e.stopPropagation(); }` | [public/index.html:3157](<../../public/index.html#L3157>) |
| `dragover window` | `function(e){ if(!e.dataTransfer\|\|!Array.prototype.some.call(e.dataTransfer.types\|\|[],function(t){return t==='Files';})) return; e.preventDefault(); e.dataTransfer.dropEffect='copy'; var z=dragZoneFor(e); if(z!==_dragZone){ _dragZone=z; updateDropHints(); } }` | [public/index.html:3741](<../../public/index.html#L3741>) |
| `drop window` | `function(e){ if(!e.dataTransfer\|\|!e.dataTransfer.files\|\|!e.dataTransfer.files.length) return; e.preventDefault(); var z=_dragZone\|\|dragZoneFor(e); _dragZone=null; updateDropHints(); var files=e.dataTransfer.files; if(z==='fb'){ if(!currentTopic){ alert('请先选择一个任务'); return; } var dest=fbCurrentPath\|\|''; if(/^[A-Za-z]:$/.test(dest)) dest=dest+'\\'; (async function(){ for(var i=0;` | [public/index.html:3751](<../../public/index.html#L3751>) |
| `click document` | `function(e){ if(_winDrag.dragged){ _winDrag.dragged=false; e.stopPropagation(); e.preventDefault(); } }` | [public/index.html:3798](<../../public/index.html#L3798>) |
| `dblclick hdr` | `function(e){ if(e.target.closest('button,a,input,textarea,select,#topicTitleText')) return; winToggleMax(); }` | [public/index.html:3804](<../../public/index.html#L3804>) |
| `dblclick fbHdr` | `function(e){ if(e.target.closest('button,a,input,textarea,select')) return; winToggleMax(); }` | [public/index.html:3812](<../../public/index.html#L3812>) |
| `click bMin.onclick` | `function(){ if(window.pywebview) window.pywebview.api.minimize(); }` | [public/index.html:3818](<../../public/index.html#L3818>) |
| `click bMax.onclick` | `winToggleMax` | [public/index.html:3819](<../../public/index.html#L3819>) |
| `click bClose.onclick` | `function(){ if(window.pywebview) window.pywebview.api.close(); }` | [public/index.html:3820](<../../public/index.html#L3820>) |
| `touchstart topicList` | `function(e){ if(e.touches.length!==1){ tsState=null; return; } var content=e.target.closest?e.target.closest('.topic-swipe-content'):null; if(!content){ tsState=null; return; } closeTopicSwipe(); tsState={el:content, wrap:content.parentElement, sx:e.touches[0].clientX, sy:e.touches[0].clientY, active:false}; }` | [public/index.html:4259](<../../public/index.html#L4259>) |
| `touchend topicList` | `function(e){ if(!tsState) return; if(!tsState.active){ tsState=null; return; } var dx=e.changedTouches[0].clientX-tsState.sx; if(dx>40){ tsState.el.style.transform='translateX(120px)'; tsState.wrap.classList.add('topic-swipe-open'); topicSwipeOpen=tsState.wrap; } else { tsState.el.style.transform=''; } tsState=null; }` | [public/index.html:4283](<../../public/index.html#L4283>) |
| `click document` | `function(e){ if(topicSwipeOpen&&!e.target.closest('.topic-swipe')) closeTopicSwipe(); }` | [public/index.html:4302](<../../public/index.html#L4302>) |
| `touchstart document` | `function(e){ if(e.touches.length!==1){ dragState=null; return; } if(e.target.closest('.pa-actions')){ dragState=null; return; } SIDEBAR_W=sidebar.getBoundingClientRect().width; dragState={sx:e.touches[0].clientX, sy:e.touches[0].clientY, t:Date.now(), active:false, startOpen:sidebarOpen()}; }` | [public/index.html:4314](<../../public/index.html#L4314>) |
| `touchend document` | `function(e){ if(!dragState) return; if(!dragState.active){ dragState=null; return; } if(dragState.mode==='spRoot'\|\|dragState.mode==='spSub'){ var st=dragState; dragState=null; var sdx=e.changedTouches[0].clientX-st.sx; var sdt=Date.now()-st.t; var commit=sdx>st.w*0.33\|\|(sdx>40&&sdx/Math.max(1,sdt)>0.45); if(st.mode==='spRoot'){ st.panel.style.transition='transform .22s ease'; s` | [public/index.html:4390](<../../public/index.html#L4390>) |
| `pointerdown head` | `function(ev){ if(ev.target&&ev.target.closest&&ev.target.closest('.wp-btn')) return; down('move',ev); }` | [public/index.html:4970](<../../public/index.html#L4970>) |
| `pointerdown grip` | `function(ev){ ev.stopPropagation(); down('size',ev); }` | [public/index.html:4974](<../../public/index.html#L4974>) |
| `pointerup window` | `function(){ if(!st) return; var r=b.getBoundingClientRect(); wpSaveGeom({w:Math.round(r.width),h:Math.round(r.height),x:Math.round(r.left),y:Math.round(r.top)}); st=null; b.classList.remove('wp-dragging'); b.classList.remove('wp-resizing'); }` | [public/index.html:4984](<../../public/index.html#L4984>) |
| `click document` | `function(e){ if(e.defaultPrevented\|\|e.button!==0\|\|e.ctrlKey\|\|e.metaKey\|\|e.shiftKey\|\|e.altKey) return; var a=e.target&&e.target.closest?e.target.closest('a[href]'):null; if(!a) return; var href=a.getAttribute('href')\|\|''; if(!href\|\|href.charAt(0)==='#') return; if(/^(mailto\|tel\|javascript\|blob\|data):/i.test(href)) return; var abs; try{ abs=new URL(href,location.href).href; }catc` | [public/index.html:5138](<../../public/index.html#L5138>) |
| `click box` | `function(e){ e.stopPropagation(); }` | [public/index.html:5445](<../../public/index.html#L5445>) |
| `click btnCancel` | `function(){ done(cancelVal()); }` | [public/index.html:5533](<../../public/index.html#L5533>) |
| `click btnOk` | `okVal` | [public/index.html:5534](<../../public/index.html#L5534>) |
| `click ov` | `function(){ done(cancelVal()); }` | [public/index.html:5535](<../../public/index.html#L5535>) |
| `keydown document` | `onKey` | [public/index.html:5539](<../../public/index.html#L5539>) |
| `click document` | `fbMenuHide` | [public/index.html:5552](<../../public/index.html#L5552>) |
| `contextmenu document` | `fbMenuHide` | [public/index.html:5553](<../../public/index.html#L5553>) |
| `click el.onclick` | `it.action` | [public/index.html:5622](<../../public/index.html#L5622>) |
| `click fbGrid` | `function(ev){ if(fbLassoJustEnded){ fbLassoJustEnded=false; return; } var selBtn=ev.target.closest?ev.target.closest('.fb-sel'):null; if(selBtn){ ev.stopPropagation(); ev.preventDefault(); var item=selBtn.closest('.fb-item'); if(item){ var i=+item.getAttribute('data-idx'); toggleFileSelection(i); fbAnchor=i; } return; } var item=ev.target.closest?ev.target.closest('.fb-item'):n` | [public/index.html:5748](<../../public/index.html#L5748>) |
| `dblclick fbGrid` | `function(ev){ if(!fbPC()) return; var item=ev.target.closest?ev.target.closest('.fb-item'):null; if(!item\|\|item.getAttribute('data-back')==='1') return; if(item.getAttribute('data-isdir')==='1'){ var dp=item.getAttribute('data-dir'); if(dp) navigateToDir(dp); return; } var di=+item.getAttribute('data-idx'); var df=fbFilesData[di]; if(!df\|\|!currentTopic) return; clearFileSelecti` | [public/index.html:5774](<../../public/index.html#L5774>) |
| `contextmenu fbGrid` | `function(ev){ var item=ev.target.closest?ev.target.closest('.fb-item'):null; if(!item\|\|item.getAttribute('data-back')==='1') return; // 空白/上级按钮：走默认行为 ev.preventDefault(); ev.stopPropagation(); var idx=+item.getAttribute('data-idx'); if(isNaN(idx)) return; // 资源管理器习惯：右键未选中项 → 单选该项（已处于多选中则保留，菜单批量作用于选中集） if(fbSelected.indexOf(idx)<0){ fbSelected=[idx]; updateFileSelectionUI(); fbA` | [public/index.html:5784](<../../public/index.html#L5784>) |
| `pointerdown fbGrid` | `function(e){ if(!fbPC()\|\|e.button!==0) return; if(e.target.closest&&e.target.closest('.fb-item')) return; var pt=cXY(e); sx=pt.x; sy=pt.y; active=true; moved=false; base=(e.ctrlKey\|\|e.metaKey)?fbSelected.slice():[]; try{ fbGrid.setPointerCapture(e.pointerId); }catch(_){} }` | [public/index.html:5800](<../../public/index.html#L5800>) |
| `pointerup fbGrid` | `lend` | [public/index.html:5842](<../../public/index.html#L5842>) |
| `click ppEn` | `function(ev){ var el=ev.target.closest?ev.target.closest('.pp-entry'):null; if(!el) return; var i=+el.getAttribute('data-idx'); if(ppEntriesData[i]!==undefined) loadDir(ppEntriesData[i]); }` | [public/index.html:5848](<../../public/index.html#L5848>) |
| `touchstart mp` | `onStart` | [public/index.html:5922](<../../public/index.html#L5922>) |
| `touchend mp` | `onEnd` | [public/index.html:5924](<../../public/index.html#L5924>) |
| `touchstart fb` | `onStart` | [public/index.html:5926](<../../public/index.html#L5926>) |
| `touchend fb` | `onEnd` | [public/index.html:5928](<../../public/index.html#L5928>) |
| `input msgInput` | `function(){ msgInput.style.height='auto'; msgInput.style.height=Math.min(msgInput.scrollHeight,120)+'px'; // 草稿防抖保存:停顿 400ms 后落盘 if(draftTimer) clearTimeout(draftTimer); draftTimer=setTimeout(function(){ saveDraft(); },400); }` | [public/index.html:5932](<../../public/index.html#L5932>) |
| `click document.getElementById('fcNodeEditorCancel').onclick` | `close` | [public/index.html:6644](<../../public/index.html#L6644>) |
| `click document.getElementById('fcNodeEditorOk').onclick` | `apply` | [public/index.html:6645](<../../public/index.html#L6645>) |
| `keydown ta.onkeydown` | `function(e){ if(e.key==='Enter' && (e.ctrlKey\|\|e.metaKey)){ e.preventDefault(); apply(); } else if(e.key==='Escape'){ e.preventDefault(); close(); } }` | [public/index.html:6646](<../../public/index.html#L6646>) |
| `click el.onclick` | `it.action` | [public/index.html:6692](<../../public/index.html#L6692>) |
| `click el.onclick` | `function(){ fcHideContextMenu(); fcAddNodeAt(x, y); }` | [public/index.html:6713](<../../public/index.html#L6713>) |
| `click el.onclick` | `it.action` | [public/index.html:6759](<../../public/index.html#L6759>) |
| `click document` | `fcHideContextMenu` | [public/index.html:6771](<../../public/index.html#L6771>) |
| `wheel container` | `function(e){ if(!graph) return; e.preventDefault(); e.stopPropagation(); var rect=container.getBoundingClientRect(); var cx=e.clientX-rect.left, cy=e.clientY-rect.top; var factor=e.deltaY<0 ? 1.12 : 0.89; var current=graph.zoom(); var next=current*factor; if(next<0.2 \|\| next>5) return; try{ var t=graph.translate(); var ratio=next/current; graph.zoomTo(next); graph.translate(cx*` | [public/index.html:7050](<../../public/index.html#L7050>) |
| `node:dblclick graph` | `function(args){ var cell = args.cell; if(!cell \|\| !cell.isNode()) return; var attrs = cell.getAttrs(); var currentText = (attrs && attrs.label && attrs.label.text) ? attrs.label.text.replace(/\n/g,' ') : ''; var origId = cell.getData() ? cell.getData().origId : cell.id; // 用 inline prompt（避免 alert/prompt 被 CSP 拦截） fcShowNodeEditor(cell, currentText, origId); }` | [public/index.html:7104](<../../public/index.html#L7104>) |
| `node:contextmenu graph` | `function(args){ var cell = args.cell; if(!cell \|\| !cell.isNode()) return; args.e && args.e.preventDefault && args.e.preventDefault(); var origId = cell.getData() ? cell.getData().origId : cell.id; fcShowContextMenu(args.e, cell, origId); }` | [public/index.html:7115](<../../public/index.html#L7115>) |
| `edge:contextmenu graph` | `function(args){ var cell = args.cell; if(!cell \|\| !cell.isEdge()) return; args.e && args.e.preventDefault && args.e.preventDefault(); fcShowEdgeMenu(args.e, cell); }` | [public/index.html:7124](<../../public/index.html#L7124>) |
| `blank:contextmenu graph` | `function(args){ args.e && args.e.preventDefault && args.e.preventDefault(); fcShowBlankMenu(args.e, args.x, args.y); }` | [public/index.html:7132](<../../public/index.html#L7132>) |
| `edge:click graph` | `function(args){ var cell = args.cell; if(!cell \|\| !cell.isEdge()) return; cell.attr('line/stroke', '#ff4444'); cell.attr('line/strokeWidth', 2.5); // 双击边删除 graph.once('edge:dblclick', function(ev){ if(ev.cell === cell){ cell.remove(); } }); // 失焦恢复（按边类型恢复样式） setTimeout(function(){ try{ var d=cell.getData&&cell.getData(); fcApplyEdgeStyle(cell, (d&&d.edgeType)\|\|'flow'); }catch(_` | [public/index.html:7138](<../../public/index.html#L7138>) |
| `blank:dblclick graph` | `function(args){ if(editable){ fcAddNodeAt(args.x, args.y); } else { try{ graph.zoomToFit({ padding:30, maxScale:1.2 }); }catch(_){} } }` | [public/index.html:7160](<../../public/index.html#L7160>) |
| `touchstart container` | `function(e){ if(!graph) return; _fcStopInertia(); var t = e.touches, rect = container.getBoundingClientRect(); if(t.length === 2){ e.preventDefault(); e.stopPropagation(); // 关键：临时关闭 X6 panning，避免内部 panning 和手动缩放冲突 try{ graph.panning.disable(); }catch(_){} var p0 = { x:t[0].clientX-rect.left, y:t[0].clientY-rect.top }; var p1 = { x:t[1].clientX-rect.left, y:t[1].clientY-rect.to` | [public/index.html:7193](<../../public/index.html#L7193>) |
| `touchend container` | `function(e){ if(!_fcTouch) return; if(_fcTouch.longPressTimer){ clearTimeout(_fcTouch.longPressTimer); _fcTouch.longPressTimer = null; } if(_fcTouch.longPressed){ e.preventDefault(); _fcTouch = null; return; } // 长按菜单已弹出，阻止合成 click 关闭菜单 if(_fcTouch.mode === 'pinch'){ // 恢复 X6 panning try{ graph.panning.enable(); }catch(_){} _fcTouch = null; } else if(_fcTouch.mode === 'pan' && ` | [public/index.html:7329](<../../public/index.html#L7329>) |
| `wheel viewport` | `function(e){ e.preventDefault(); var delta=-e.deltaY*0.0015; var ns=clamp(state.scale*(1+delta)); var rect=viewport.getBoundingClientRect(); var cx=e.clientX-rect.left, cy=e.clientY-rect.top; state.x=cx-(cx-state.x)*(ns/state.scale); state.y=cy-(cy-state.y)*(ns/state.scale); state.scale=ns; apply(); }` | [public/index.html:7517](<../../public/index.html#L7517>) |
| `pointerdown viewport` | `function(e){ if(e.pointerType==='mouse' && e.button!==0) return; try{ viewport.setPointerCapture(e.pointerId); }catch(_){} state.pointers.set(e.pointerId, {x:e.clientX, y:e.clientY}); state.animating=false; if(state.raf){ cancelAnimationFrame(state.raf); state.raf=0; } if(state.pointers.size===1){ state.dragging=true; viewport.classList.add('grabbing'); state.lastX=e.clientX; s` | [public/index.html:7528](<../../public/index.html#L7528>) |
| `pointerup viewport` | `end` | [public/index.html:7586](<../../public/index.html#L7586>) |
| `dblclick viewport` | `function(){ state.animating=false; if(state.raf){ cancelAnimationFrame(state.raf); state.raf=0; } state.vx=0; state.vy=0; state.x=0; state.y=0; state.scale=1; inner.style.transition='transform .3s cubic-bezier(.22,1,.36,1)'; apply(); setTimeout(function(){ inner.style.transition=''; }, 320); }` | [public/index.html:7588](<../../public/index.html#L7588>) |
| `click document.getElementById('llmProgClose').onclick` | `function(){ cancelled = true; close(); }` | [public/index.html:9136](<../../public/index.html#L9136>) |
| `pointerdown rz` | `function(e){ if(window.innerWidth<=768) return; on=true; try{rz.setPointerCapture(e.pointerId);}catch(_){ } document.body.classList.add('fb-resizing'); e.preventDefault(); }` | [public/index.html:9791](<../../public/index.html#L9791>) |
| `pointerup rz` | `up` | [public/index.html:9813](<../../public/index.html#L9813>) |
| `pointerup window` | `function(e){ if(on) up(); }` | [public/index.html:9816](<../../public/index.html#L9816>) |
| `pointerdown document` | `dismiss` | [public/index.html:9829](<../../public/index.html#L9829>) |
| `keydown document` | `function(e){ if((e.ctrlKey\|\|e.metaKey)&&(e.key==='a'\|\|e.key==='A')&&fbOpen&&window.innerWidth>768&&!(typeof fvIsOpen==='function'&&fvIsOpen())){ var tg=e.target; if(!(tg&&(tg.tagName==='INPUT'\|\|tg.tagName==='TEXTAREA'\|\|tg.isContentEditable))){ e.preventDefault(); fbSelectAll(); return; } } var _lb=document.getElementById('imgLightbox'); if(_lb&&_lb.style.display!=='none'&&e.key` | [public/index.html:9834](<../../public/index.html#L9834>) |
| `touchstart canvas` | `function(e){ e.preventDefault(); if(e.touches.length===1){ var t=e.touches[0]; tState={mode:'pan'}; panStart(t.clientX,t.clientY); } else if(e.touches.length===2){ _fg.userTouched=true; _fg.drag=false; _fg.pinch=true; _fg.vtx=0; _fg.vty=0; var t0=e.touches[0],t1=e.touches[1]; tState={mode:'pinch', d0:Math.hypot(t1.clientX-t0.clientX,t1.clientY-t0.clientY), z0:_fg.zoom, mx:(t0.c` | [public/index.html:10160](<../../public/index.html#L10160>) |
| `touchend canvas` | `tEnd` | [public/index.html:10223](<../../public/index.html#L10223>) |
| `click dialog.querySelector('#ix-close').onclick` | `() => dialog.close()` | [public/intelligence.js:39](<../../public/intelligence.js#L39>) |
| `click b.onclick` | `() => {tab=b.dataset.tab; refresh();}` | [public/intelligence.js:40](<../../public/intelligence.js#L40>) |
| `click button.onclick` | `async () => { if (!topic()) await window.newTopic(); if (!topic()) return; boundTopic = topic(); dialog.showModal(); refresh(); }` | [public/intelligence.js:58](<../../public/intelligence.js#L58>) |
| `click presetButton.onclick` | `() => { const preset = {model:'qwen3.7-flash',provider:'dashscope',base_url:'https://dashscope.aliyuncs.com/compatible-mode/v1', api_key:'',api_key_env:'DASHSCOPE_API_KEY',protocol:'openai',context_window:32768,max_tokens:2048,input_price:0.2,output_price:0.8,tools:true,vision:false,clear_api_key:true}; for (const [key,value] of Object.entries(preset)) { const field=form.elemen` | [public/intelligence.js:138](<../../public/intelligence.js#L138>) |
| `submit form.onsubmit` | `event => {event.preventDefault(); action(event.submitter, async()=>{ const patch = {routing:form.elements.routing.value, fast:{}, strong:{}, jev:{}, verification:{}, experience:{}, debug:{}, quality:{}}; if(config.economy) patch.economy={}; for (const field of form.elements) { if (!field.name.includes('.')) continue; const [section, key] = field.name.split('.'); patch[section][` | [public/intelligence.js:146](<../../public/intelligence.js#L146>) |
| `submit box.querySelector('form').onsubmit` | `e=>{e.preventDefault();const form=e.currentTarget;action(e.submitter,()=>api('experience/propose',{ run_id:form.elements.run.value,title:form.elements.title.value,content:form.elements.content.value, tags:form.elements.tags.value.split(/[,，]/).map(x=>x.trim()).filter(Boolean),scope:form.elements.scope.value}));}` | [public/intelligence.js:170](<../../public/intelligence.js#L170>) |
| `click b.onclick` | `()=>action(b,()=>api('experience/review',{ id:n.id,expected_revision:n.version,status:b.dataset.review, expires:b.dataset.review==='active'&&expiry.value?new Date(expiry.value).getTime()/1000:null, supersedes:b.dataset.review==='active'?el.querySelector('[data-supersedes]').value:''}))` | [public/intelligence.js:177](<../../public/intelligence.js#L177>) |
| `click el.querySelector('[data-history]').onclick` | `async()=>{ const ticket=generation; try {const r=await api('experience/history?id='+encodeURIComponent(n.id));if(valid(ticket)) note(r.history.map(x=>`v${x.version}：${label[x.status]\|\|x.status} · ${new Date(x.updated*1000).toLocaleString()}`).join('\n'));} catch(e){if(valid(ticket))note(e.message);} }` | [public/intelligence.js:181](<../../public/intelligence.js#L181>) |
| `click box.querySelector('#ix-prompt-reset').onclick` | `e=>action(e.target,()=>api('prompts/activate',{id:''}))` | [public/intelligence.js:191](<../../public/intelligence.js#L191>) |
| `click b.onclick` | `()=>action(b,()=>api('prompts/activate',{id:b.dataset.prompt}))` | [public/intelligence.js:192](<../../public/intelligence.js#L192>) |
| `keydown document` | `function (e) { if (!_mmViewActive) return; if ((e.ctrlKey \|\| e.metaKey) && e.key.toLowerCase() === 'z' && !e.shiftKey) { e.preventDefault(); mmUndo(); } else if ((e.ctrlKey \|\| e.metaKey) && (e.key.toLowerCase() === 'y' \|\| (e.key.toLowerCase() === 'z' && e.shiftKey))) { e.preventDefault(); mmRedo(); } }` | [public/mindmap.js:906](<../../public/mindmap.js#L906>) |
| `click sw.onclick` | `function () { selectedColor = sw.getAttribute('data-color') \|\| null; swatches.forEach(function (s2) { s2.style.border = '2px solid var(--border)'; }); sw.style.border = '2px solid var(--accent)'; }` | [public/mindmap.js:1507](<../../public/mindmap.js#L1507>) |
| `click document.getElementById('mmEditorCancel').onclick` | `close` | [public/mindmap.js:1539](<../../public/mindmap.js#L1539>) |
| `click document.getElementById('mmEditorOk').onclick` | `apply` | [public/mindmap.js:1540](<../../public/mindmap.js#L1540>) |
| `click document.getElementById('mmEditorDel').onclick` | `function () { cell.remove(); mmMarkDirty(); close(); }` | [public/mindmap.js:1541](<../../public/mindmap.js#L1541>) |
| `keydown ta.onkeydown` | `function (e) { if (e.key === 'Enter' && (e.ctrlKey \|\| e.metaKey)) { e.preventDefault(); apply(); } else if (e.key === 'Escape') { e.preventDefault(); close(); } }` | [public/mindmap.js:1546](<../../public/mindmap.js#L1546>) |
| `contextmenu container` | `function (e) { var dx = Math.abs(e.clientX - downX); var dy = Math.abs(e.clientY - downY); if (dx > 3 \|\| dy > 3) { // 右键拖动平移过，阻止菜单弹出 e.preventDefault(); e.stopImmediatePropagation(); } }` | [public/mindmap.js:1686](<../../public/mindmap.js#L1686>) |
| `click el.onclick` | `it.action` | [public/mindmap.js:1767](<../../public/mindmap.js#L1767>) |
| `click el.onclick` | `it.action` | [public/mindmap.js:1831](<../../public/mindmap.js#L1831>) |
| `click el.onclick` | `function () { mmHideMenu(); mmAddNodeAt(gx, gy); }` | [public/mindmap.js:1860](<../../public/mindmap.js#L1860>) |
| `click el.onclick` | `function () { mmHideMenu(); it.action(); }` | [public/mindmap.js:2002](<../../public/mindmap.js#L2002>) |
| `wheel container` | `function (e) { if (!graph) return; e.preventDefault(); e.stopPropagation(); var rect = container.getBoundingClientRect(); var cx = e.clientX - rect.left, cy = e.clientY - rect.top; var factor = e.deltaY < 0 ? 1.12 : 0.89; var current = graph.zoom(); var next = current * factor; if (next < 0.2 \|\| next > 5) return; try { var t = graph.translate(); var ratio = next / current; grap` | [public/mindmap.js:2203](<../../public/mindmap.js#L2203>) |
| `node:dblclick graph` | `function (args) { if (!_mmEditable) return; var cell = args.cell; if (!cell \|\| !cell.isNode()) return; mmShowEditor(cell); }` | [public/mindmap.js:2313](<../../public/mindmap.js#L2313>) |
| `node:contextmenu graph` | `function (args) { if (!_mmEditable) return; var cell = args.cell; if (!cell \|\| !cell.isNode()) return; args.e && args.e.preventDefault && args.e.preventDefault(); // PC 端：如果当前有多个选中节点，右键显示批量操作菜单 if (!mmIsMobile()) { var selected = graph.getSelectedCells().filter(function (c) { return c.isNode && c.isNode(); }); if (selected.length > 1 && selected.indexOf(cell) >= 0) { mmShowBatc` | [public/mindmap.js:2319](<../../public/mindmap.js#L2319>) |
| `blank:contextmenu graph` | `function (args) { if (!_mmEditable) return; args.e && args.e.preventDefault && args.e.preventDefault(); mmShowBlankMenu(args.e, args.x, args.y); }` | [public/mindmap.js:2334](<../../public/mindmap.js#L2334>) |
| `edge:dblclick graph` | `function (args) { if (!_mmEditable) return; var cell = args.cell; if (!cell \|\| !cell.isEdge()) return; mmShowEdgeMenu(args.e, cell); }` | [public/mindmap.js:2339](<../../public/mindmap.js#L2339>) |
| `edge:contextmenu graph` | `function (args) { if (!_mmEditable) return; var cell = args.cell; if (!cell \|\| !cell.isEdge()) return; args.e && args.e.preventDefault && args.e.preventDefault(); mmShowEdgeMenu(args.e, cell); }` | [public/mindmap.js:2345](<../../public/mindmap.js#L2345>) |
| `node:moved graph` | `function () { if (_mmEditable) { // 用户自定义过节点位置 → 之后 AI 改图改回局部排版 if (!_mmUserMoved) _mmUserMoved = true; mmMarkDirty(true); } }` | [public/mindmap.js:2355](<../../public/mindmap.js#L2355>) |
| `edge:connected graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2363](<../../public/mindmap.js#L2363>) |
| `cell:added graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2365](<../../public/mindmap.js#L2365>) |
| `cell:removed graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2366](<../../public/mindmap.js#L2366>) |
| `edge:change:target graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2368](<../../public/mindmap.js#L2368>) |
| `edge:change:source graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2369](<../../public/mindmap.js#L2369>) |
| `node:change:attrs graph` | `function (args) { if (!_mmEditable) return; // 过滤掉非用户操作的 attrs 变更（如 mmRender 初始化时的设置） // 这里简单处理：只要在编辑模式就标记，因为 X6 内部初始化不会触发该事件 mmMarkDirty(true); }` | [public/mindmap.js:2373](<../../public/mindmap.js#L2373>) |
| `edge:change:attrs graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2380](<../../public/mindmap.js#L2380>) |
| `node:change:data graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2382](<../../public/mindmap.js#L2382>) |
| `edge:change:data graph` | `function () { if (_mmEditable) mmMarkDirty(true); }` | [public/mindmap.js:2383](<../../public/mindmap.js#L2383>) |
| `blank:dblclick graph` | `function (args) { if (_mmEditable) { mmAddNodeAt(args.x, args.y); } else { try { graph.zoomToFit({ padding: 30, maxScale: 1.2 }); } catch (_) {} } }` | [public/mindmap.js:2385](<../../public/mindmap.js#L2385>) |
| `touchstart container` | `function (e) { if (!graph) return; _mmStopInertia(); var t = e.touches, rect = container.getBoundingClientRect(); if (t.length === 2) { e.preventDefault(); e.stopPropagation(); try { graph.panning.disable(); } catch (_) {} var p0 = { x: t[0].clientX - rect.left, y: t[0].clientY - rect.top }; var p1 = { x: t[1].clientX - rect.left, y: t[1].clientY - rect.top }; var dx = p0.x - p` | [public/mindmap.js:2411](<../../public/mindmap.js#L2411>) |
| `touchend container` | `function (e) { if (!_mmTouch) return; if (_mmTouch.longPressTimer) { clearTimeout(_mmTouch.longPressTimer); _mmTouch.longPressTimer = null; } if (_mmTouch.longPressed) { e.preventDefault(); // 拖动节点结束：标记脏 + 视觉反馈 if (_mmTouch.dragCell) { mmMarkDirty(); mmToast('节点已移动'); } _mmTouch = null; return; } if (_mmTouch.mode === 'pinch') { try { graph.panning.enable(); } catch (_) {} _mmT` | [public/mindmap.js:2539](<../../public/mindmap.js#L2539>) |
| `click document` | `function (e) { var m = document.getElementById('mmMenu'); if (m && !m.contains(e.target)) mmHideMenu(); }` | [public/mindmap.js:2606](<../../public/mindmap.js#L2606>) |
| `click el.onclick` | `function (ev) { ev.stopPropagation(); subWrap.style.display = subWrap.style.display === 'none' ? 'block' : 'none'; el.style.background = subWrap.style.display === 'block' ? 'var(--hover)' : ''; }` | [public/mindmap.js:2682](<../../public/mindmap.js#L2682>) |
| `click el.onclick` | `function (ev) { ev.stopPropagation(); mmHideMenu(); it.action(); }` | [public/mindmap.js:2690](<../../public/mindmap.js#L2690>) |
| `click el.onclick` | `function (ev) { ev.stopPropagation(); mmHideMenu(); si.action(); }` | [public/mindmap.js:2719](<../../public/mindmap.js#L2719>) |
| `click el.onclick` | `function () { mmHideMenu(); it.action(); }` | [public/mindmap.js:2808](<../../public/mindmap.js#L2808>) |
| `click document.getElementById('mmLabelCancel').onclick` | `close` | [public/mindmap.js:2962](<../../public/mindmap.js#L2962>) |
| `click document.getElementById('mmLabelOk').onclick` | `apply` | [public/mindmap.js:2963](<../../public/mindmap.js#L2963>) |
| `keydown input.onkeydown` | `function (e) { if (e.key === 'Enter') { e.preventDefault(); apply(); } else if (e.key === 'Escape') { e.preventDefault(); close(); } }` | [public/mindmap.js:2964](<../../public/mindmap.js#L2964>) |
| `click $("#lab-guide-skip").onclick` | `close` | [public/onboarding.js:46](<../../public/onboarding.js#L46>) |
| `click $("#lab-guide-prev").onclick` | `() => { step--; render(); $("#lab-guide-title").focus(); }` | [public/onboarding.js:47](<../../public/onboarding.js#L47>) |
| `click $("#lab-guide-next").onclick` | `() => { if (step === 3) { close(); return; } step++; render(); $("#lab-guide-title").focus(); }` | [public/onboarding.js:48](<../../public/onboarding.js#L48>) |
| `click button.onclick` | `open` | [public/onboarding.js:66](<../../public/onboarding.js#L66>) |
| `click $("#pa-close").onclick` | `() => dialog.close()` | [public/personal.js:114](<../../public/personal.js#L114>) |
| `click $("#pa-attach").onclick` | `(event) => action(event.target, async () => { await api("project/attach", { project_id: $("#pa-project-select").value, }); await openProject(); await refresh(); })` | [public/personal.js:152](<../../public/personal.js#L152>) |
| `click $("#pa-new-project").onclick` | `(event) => action(event.target, async () => { dialog.close(); await window.newTopic(); await openProject(); await refresh(); })` | [public/personal.js:160](<../../public/personal.js#L160>) |
| `submit $("#pa-project-form").onsubmit` | `(event) => { event.preventDefault(); action(event.submitter, async () => { await api("project", { title: $("#pa-project-title").value, goal: $("#pa-project-goal").value, phase: $("#pa-project-phase").value, next_step: $("#pa-project-next").value, status: $("#pa-project-status").value, expected_revision: project.revision \|\| 0, }); await openProject(); await refresh(); $("#pa-mes` | [public/personal.js:167](<../../public/personal.js#L167>) |
| `change $("#pa-memory-filter").onchange` | `(event) => { for (const row of dialog.querySelectorAll("[data-pa-scope]")) { row.hidden = event.target.value !== "all" && row.dataset.paScope !== event.target.value; } }` | [public/personal.js:207](<../../public/personal.js#L207>) |
| `click $("#pa-memory-reset").onclick` | `() => { editing = null; $("#pa-memory-form").reset(); $("#pa-memory-key").disabled = false; $("#pa-memory-scope").disabled = false; $("#pa-memory-form-title").textContent = "添加记忆"; }` | [public/personal.js:212](<../../public/personal.js#L212>) |
| `click $("#pa-memory-list").onclick` | `(event) => { const button = event.target.closest("button"); if (!button) return; const id = button.dataset.paEdit \|\| button.dataset.paHistory \|\| button.dataset.paShare \|\| button.dataset.paForget; const memory = state.memories.find((m) => m.id === id); if (!memory) return; if (button.dataset.paEdit \|\| button.dataset.paShare) { const sharing = !!button.dataset.paShare; editing = ` | [public/personal.js:219](<../../public/personal.js#L219>) |
| `submit $("#pa-memory-form").onsubmit` | `(event) => { event.preventDefault(); action(event.submitter, async () => { await api("memory", { key: $("#pa-memory-key").value, content: $("#pa-memory-content").value, scope: $("#pa-memory-scope").value, kind: $("#pa-memory-kind").value, expected_version: editing ? editing.version : 0, }); await openMemories(); await refresh(); $("#pa-message").textContent = "已保存。下一次模型调用会读取最新记` | [public/personal.js:260](<../../public/personal.js#L260>) |
| `click $("#pa-handoff-source")` | `() => { dialog.close(); window.switchTopic(state.handoff.source_topic_id); }` | [public/personal.js:289](<../../public/personal.js#L289>) |
| `click $("#pa-agent-button").onclick` | `() => window.PersonalAgents.openManager().catch((error) => notice(error.message))` | [public/personal.js:294](<../../public/personal.js#L294>) |
| `click $("#pa-handoff-button").onclick` | `async () => { if (!topicId()) { notice("请先选择要交接的对话。"); return; } await window.newTopic({handoffFrom: topicId()}); }` | [public/personal.js:295](<../../public/personal.js#L295>) |
| `click $("#pa-context-button").onclick` | `() => openContext().catch((error) => notice(error.message))` | [public/personal.js:299](<../../public/personal.js#L299>) |
| `click $("#pa-project-button").onclick` | `() => openProject().catch((error) => notice(error.message))` | [public/personal.js:300](<../../public/personal.js#L300>) |
| `click $("#pa-memory-button").onclick` | `() => openMemories().catch((error) => notice(error.message))` | [public/personal.js:302](<../../public/personal.js#L302>) |
| `click $("#pa-research-button").onclick` | `async () => { try { if (!await ensureTopic()) return; location.assign(researchURL()); } catch (error) { notice(error.message); } }` | [public/personal.js:304](<../../public/personal.js#L304>) |
| `click $("#pa-research-status").onclick` | `(event) => { const button = event.target.closest("[data-pa-task]"); if (button) location.assign(researchURL(button.dataset.paTask)); }` | [public/personal.js:312](<../../public/personal.js#L312>) |
| `change mobile` | `fitSidebar` | [public/personal.js:321](<../../public/personal.js#L321>) |
| `click document` | `(event) => { const button = event.target.closest("button"); if (!button) return; if (button.hasAttribute("data-close")) { button.closest("dialog").close(); return; } if (button.dataset.edit) action(button, () => editSource(button.dataset.edit)); if (button.dataset.memory) action(button, () => inspectMemory(button.dataset.memory)); if (button.dataset.evidence) action(button, () ` | [public/research.js:263](<../../public/research.js#L263>) |
| `change $("#source-list")` | `(event) => { const id = event.target.dataset.source; if (id) { event.target.checked ? state.selected.add(id) : state.selected.delete(id); selectionCount(); } }` | [public/research.js:292](<../../public/research.js#L292>) |
| `click $("#upload-button").onclick` | `() => $("#file-input").click()` | [public/research.js:299](<../../public/research.js#L299>) |
| `click $("#paste-button").onclick` | `() => action($("#paste-button"), () => editSource())` | [public/research.js:300](<../../public/research.js#L300>) |
| `change $("#file-input").onchange` | `() => action($("#upload-button"), async () => { for (const file of $("#file-input").files) { if (file.size > 8000000) throw new Error("单个文件最多 8 MB"); if (file.name.toLowerCase().endsWith(".pdf")) { const bytes = new Uint8Array(await file.arrayBuffer()); let binary = ""; for (let i = 0; i < bytes.length; i += 8192) binary += String.fromCharCode(...bytes.subarray(i, i + 8192)); a` | [public/research.js:302](<../../public/research.js#L302>) |
| `click $("#demo-button").onclick` | `() => action($("#demo-button"), async () => { await api("demo", {}); await refreshSources(true); state.sources .filter((s) => s.id.startsWith("demo_")) .forEach((s) => state.selected.add(s.id)); await refreshSources(); $("#question").value = "比较 Atlas 和 Beacon 的检索预算与缓存有效期，给出原文依据。资料是否足以判断谁的任务成功率更高？"; notice("已载入虚构演示资料。点击“开始研究”进行真实模型体验。"); })` | [public/research.js:319](<../../public/research.js#L319>) |
| `submit $("#editor-form").onsubmit` | `(event) => { event.preventDefault(); action(event.submitter, async () => { const result = await api("sources", { source_id: $("#source-id").value \|\| undefined, name: $("#source-name").value, origin: $("#source-origin").value, content: $("#source-content").value, }); $("#editor-dialog").close(); state.selected.add(result.id); await refreshSources(true); await refreshTasks(); if ` | [public/research.js:331](<../../public/research.js#L331>) |
| `click $("#delete-source").onclick` | `() => action($("#delete-source"), async () => { if (!confirm("删除这份资料？引用它的历史报告会标记为过期。")) return; await api("sources/delete", { id: $("#source-id").value }); $("#editor-dialog").close(); await refreshSources(); await refreshTasks(); if (state.task) await loadTask(state.task.id); })` | [public/research.js:352](<../../public/research.js#L352>) |
| `click $("#run-button").onclick` | `() => action($("#run-button"), async () => { notice(""); if (!state.selected.size) throw new Error("请先选择至少一份资料。"); if (!$("#question").value.trim()) throw new Error("请输入研究问题。"); const task = await api("tasks", { question: $("#question").value, source_ids: [...state.selected], mode: $("#mode").value, topic_id: linkedTopic, }); await loadTask(task.id); await refreshTasks(); })` | [public/research.js:361](<../../public/research.js#L361>) |
| `click $("#refresh-button").onclick` | `() => action($("#refresh-button"), async () => { await refreshSources(); await refreshTasks(); if (state.task) await loadTask(state.task.id); })` | [public/research.js:375](<../../public/research.js#L375>) |
| `click $("#cancel-button").onclick` | `() => action($("#cancel-button"), async () => { await api("task/cancel", { id: state.task.id }); await loadTask(state.task.id); })` | [public/research.js:381](<../../public/research.js#L381>) |
| `click $("#resume-button").onclick` | `() => action($("#resume-button"), async () => { await api("task/resume", { id: state.task.id }); await loadTask(state.task.id); })` | [public/research.js:386](<../../public/research.js#L386>) |
| `click $("#export-button").onclick` | `() => { const text = (state.task.stale ? "> 资料已更新，以下为历史报告，请重新核查。\n\n" : "") + state.task.report.markdown; const url = URL.createObjectURL( new Blob([text], { type: "text/markdown;charset=utf-8" }), ); const a = document.createElement("a"); a.href = url; a.download = state.task.id + ".md"; a.click(); URL.revokeObjectURL(url); }` | [public/research.js:391](<../../public/research.js#L391>) |
| `click $("#settings-button").onclick` | `() => action($("#settings-button"), async () => { await refreshStatus(); const s = state.status; $("#setting-model").value = s.model; $("#setting-base").value = s.base_url; $("#settings-form").elements.api_key.value = ""; $("#setting-calls").value = s.settings.max_model_calls; $("#setting-tokens").value = s.settings.max_total_tokens; $("#setting-seconds").value = s.settings.max` | [public/research.js:404](<../../public/research.js#L404>) |
| `submit $("#settings-form").onsubmit` | `(event) => { event.preventDefault(); action(event.submitter, async () => { await api("settings", Object.fromEntries(new FormData(event.target))); $("#settings-dialog").close(); await refreshStatus(); notice("模型与预算设置已保存。"); }); }` | [public/research.js:417](<../../public/research.js#L417>) |
| `click $("#docs-button").onclick` | `() => action($("#docs-button"), async () => { const doc = await api("docs"); $("#inspect-title").textContent = "技术文档"; $("#inspect-body").innerHTML = '<pre class="doc-text">' + escapeHTML(doc.text) + "</pre>"; $("#inspect-dialog").showModal(); })` | [public/research.js:426](<../../public/research.js#L426>) |