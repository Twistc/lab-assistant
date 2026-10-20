# 06 · 个人助手：按钮到代码

[目录](README.md) · [上一章](05-modules.md) · [下一章](07-research-buttons.md)

本章解释原聊天页保留的交互。主要源码是 [public/index.html](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html>)；思维导图另在 [mindmap.js](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js>)。在[源码地图](atlas.html)搜索表中的函数名，可以展开完整实现；第 12 章给出静态控件、动态菜单和事件委托的逐项行号。相同动作的桌面/移动端入口合并解释，动态文件名、模型名不逐个列举。

新增“后台协作”、派工选择卡、子助手提问、记忆范围选择卡的逐按钮链路见 [第 14 章](14-async-collaboration.md)。切换话题的异步响应现在用 topic_id 与 switchSeq 双重检查，避免旧请求回到新对话；这与原消息 ID 去重分别处理归属和重复投递。

阅读表格时区分三种结果：仅修改 DOM/浏览器状态；调用 HTTP 读写服务器状态；发起模型或外部服务请求。界面关闭、折叠、缩放通常只属于第一类。

## 1. 会话、搜索与聊天

| 按钮 / 动作 | 前端调用链 | 接口与核心结果 |
|---|---|---|
| 新建任务 | `newTopic → PersonalAgents.chooseForNewTopic` | 先选角色，再 POST `/api/topic/new` → create_role_topic 创建会话与固定角色归属；取消保留旧对话和草稿 |
| 点击左侧会话 | `switchTopic` | POST `/api/topic/switch`，加载消息和当前工作状态；浏览器缓存不能替代数据库 |
| 会话重命名 / 删除 | `renderTopics` 创建 `.act-rename/.act-delete`，委托到 `renameTopicItem/deleteTopicItem` | POST `/api/topic/rename`、`/api/topic/delete` → 修改/删除会话；删除入口还有确认与回收逻辑 |
| 搜索、清除搜索 | `ssRun` 及输入框事件 | GET `/api/search?q=...&limit=80` 检索；清除只重置输入和结果区 |
| 搜索结果 / 空会话建议中的已有话题 | 结果事件 → `switchTopic` | 定位并切换会话；不是重新提交旧消息 |
| 左上菜单 / 侧栏遮罩 | `toggleSidebar` | 改展开状态与 CSS，窄屏由遮罩控制关闭 |
| 消息发送 / Enter | `toggleSend → doSend → _doSendInner`；`onKey` 处理 Enter 与输入法组合 | POST `/api/chat` → `_handle_chat → _run_chat`；完整状态链见第 2 章 |
| 运行中停止 | `toggleSend → stopThinking` | POST `/api/stop-thinking`，设置取消标志；在模型流/工具间的检查点退出，不等于撤销已完成的文件写入 |
| 失败消息“点击重发” | `resendByUid → resendMsg → doSend` | 交付结果未知的网络重试复用 request_id；用户主动新发一条相同文字生成新 ID |
| 复制消息 | `copyMsg` | 从消息对象取得文本，写剪贴板；不调用模型 |
| 回到底部 | `jumpBottom` | 滚动聊天容器，恢复底部跟随 |
| 展开任务过程 | `toggleProc → _ensureProcThinking` | 必要时 GET `/api/message-thinking?ids=...` → `Database.get_thinking`；过程块包含保存的展示数据，不是重新推理 |
| 旧记录“任务过程” | `lazyThink` | 按旧记录身份懒加载；这是兼容路径，优先阅读当前消息 ID 路径 |
| 展开工具调用 / 调试内容 | 切换父元素 `open/expanded` 等 class | 只展开已有内容 |
| 点击聊天中的图片 | `openImgLightbox`；点击遮罩 `closeImgLightbox` | 本地展示已有图片 URL |
| 询问用户卡片：选项 / 手动答案 | `renderAskUserCard → submitAskUserAnswer` | POST `/api/ask_user/answer` → `tools/ask_user.py` 唤醒等待该请求的 Event；不是一轮普通聊天 |
| 最小化 / 最大化 / 关闭窗口 | 窗口控件事件 → pywebview API | `desktop.WinApi` 操作原生窗口；普通浏览器没有相同原生通道 |

发送时的消息幂等基于 `(topic_id, request_id)` 和载荷指纹。页面渲染依靠 `ChatIdentity` 合并 POST 回执、轮询与历史记录。因此“内容相同”不再等于“同一条消息”。这也是连续输入“你好”曾出现一闪而过、现已修复的关键。

## 2. 附件与工作区文件

| 控件 | 前端 | 后端 / 持久化逻辑 |
|---|---|---|
| 输入框附件按钮 / 选择文件 | 隐藏 `fileInput` → `onFileSelect → uploadChatFile` | POST `/api/upload`；服务器保存文件，前端把返回文件信息放入 pendingAttachments，随下次聊天提交 |
| 附件预览的 × | `removeAttach → renderAttachPreview` | 移除待发送列表项；不等价于删除已上传文件 |
| 顶部文件按钮 / 关闭 / Esc | `toggleFileBrowser/loadWorkspaceFiles/closeFileBrowser` | 打开时 GET `/api/mission-files` 读取目录；关闭只隐藏侧栏 |
| 目录与面包屑 / 回到工作区 | `navigateToDir/navigateToWorkspace` | 改浏览目录后重新列文件；不修改会话绑定的 workspace |
| 文件勾选 / 取消选择 | `fbSelected`、`clearFileSelection/updateFileSelectionUI` | 浏览器内保存选择索引；后续批量动作读取选集 |
| 重命名 | `renameSelectedFile` | POST `/api/file-op`，服务器检查路径并执行 rename，再刷新目录 |
| 复制 / 剪切 | `copySelectedFiles/cutSelectedFiles` | 先保存前端剪贴板和操作类型；此时尚未复制/移动磁盘文件 |
| 粘贴 | `pasteFiles` | POST `/api/file-op`，使用剪贴板路径与当前目标目录执行 copy/move |
| 删除选中 / 单文件删除 | `deleteSelectedFiles/deleteMissionFile` | DELETE `/api/mission-file?topic_id=...&file=...` → 服务器文件操作；删除与回收站的具体范围以分支为准 |
| 下载选中 / 预览下载 | `downloadSelectedFiles/fvDownload → xferRunDownload` | 读取文件下载 URL，进入传输队列；不是文件复制工具调用 |
| 上传到当前目录 | `onFbUploadSelect → uploadFbFile` | POST `/api/upload`，带 dest_dir 与 `chat_attach:false`；文件保存到浏览目标目录 |
| 队列 / 关闭队列 | `toggleXferPanel` | 只显示/隐藏任务列表 |
| 重试传输 / 清除已完成 | `xferRetry/xferClearDone` | 重新运行该传输 / 移除已完成的队列项；清除队列不删除原文件 |
| 点击文件预览 | `openViewerByIdx → fvRender`，URL 由 `fvUrl` 构造 | 依据文件类型渲染文本/图片等；不支持或过大时提供下载入口 |
| 预览上一个 / 下一个 / 关闭 | `fvPrev/fvNext/closeViewer` | 切换当前索引或关面板，需要内容时读取对应文件 |
| 修改工作区 | `openPathPicker → loadDir` | GET `/api/list-dir?path=...`；只是选择器浏览 |
| 选择器面包屑 / 取消 | `ppCrumbClick/loadDir/closePathPicker` | 导航目录或关闭，尚未修改 workspace |
| 设为当前工作区 | `setWorkspace` | POST `/api/workspace`，服务器更新会话工作区；工具后续路径解析使用此设置 |

文件右键菜单由 `fbShowContextMenu` 的 `{label, action}` 对象生成：

| 菜单项 | 实现与结果 |
|---|---|
| 在文件资源管理器中显示 | `fbRevealFile(rel, true)` → POST `/api/open-explorer`，由服务器打开宿主机文件管理器 |
| 添加到对话 | 将选中文件引用放入 pendingAttachments，调用 `renderAttachPreview`；没有复制上传，也没有自动发送 |
| 在新标签页中打开 | `window.open(fvUrl(name), '_blank')` |
| 复制路径 | `fbRevealFile(rel, false)` 请求服务器解析实际路径，再写入剪贴板 |
| 重命名 / 删除 | 复用工具栏的 `renameSelectedFile/deleteSelectedFiles/deleteMissionFile` |

文件 API、模型的 `read_file/write_file/edit_file` 和研究“导入资料”是三条入口。导入研究资料会建立 `lab_sources/lab_versions` 快照，不是给原文件路径加一个标签；此后修改磁盘文件并不自动等于更新研究库。

## 3. 资产视图和网页小窗

| 控件 | 调用链 | 作用 |
|---|---|---|
| 资产视图 / 返回文件列表 | `toggleAssetView/openAssetView/closeAssetView` | GET `/api/assets?path=...` 获取分组、重复、提及等分析；返回只切面板 |
| 资产条目 | `openAssetViewerIdx` | 打开该文件预览，复用文件查看器 |
| 打开网页小窗 | `openWebPip` | GET `/api/url-check?url=...` 检查内嵌条件后 `wpLoad`；站点可能禁止 iframe |
| 用代理加载 | `wpAct('proxy') → wpLoad` | 改用项目代理路径；这是一条服务器抓取路径，不是研究检索 |
| 独立小窗 / 浏览器打开 | `wpAct('window'/'browser') → wpOpenWindow/wpOpenExternal` | 使用原生桥或浏览器能力打开目标网址 |
| 重试 / 回到网页 | `wpAct('retry')` | 重新加载当前 URL，保留当前代理选择 |
| 最小化 / 恢复 / 关闭 | `wpMinimize/closeWebPip/wpChipClose` | 控制网页面板，不改变聊天任务状态 |

代理的具体 URL 拼装见 `wpLoad`：`/api/web-proxy?url=...`，对应服务端分支在第 11 章；它与 `/api/research/` 无关。小窗拖动、调整尺寸由页面指针事件维护样式。

## 4. 任务流程图：X6 与 DAG

| 控件 / 手势 | 代码 | 状态与接口 |
|---|---|---|
| 点击话题标题 | `openFlowChart → buildFlowChartX6` | GET `/api/topic/<topic_id>/dag`，后端 DAG 导出 X6 结构 |
| 编辑模式 | `fcToggleEdit` | 改图的交互权限，允许拖动、连线、右键编辑；本身不执行任务节点 |
| 保存修改 | `fcSave → fcCollectX6Data` | POST 同一 DAG 路由，传 x6 与 `allow_structural_change`；后端校验并保存图 |
| 画布设置 | `fcToggleSettings` | 展开主题、布局、连线选择器 |
| 主题 / 布局 / 连线 | `fcApplyTheme/fcApplyLayout/fcApplyRouter` | 修改图的渲染/坐标/连线路由；不是模型规划。保存范围看 `fcCollectX6Data` |
| 节点重命名 / 编辑器确定 | `fcShowContextMenu → fcShowNodeEditor` | 更新当前 cell 的文字并标脏；随后保存才写入服务器 |
| 编辑器取消 | 编辑器按钮事件 | 关闭编辑器，不提交本次输入 |
| 复制节点 ID | `navigator.clipboard.writeText` | 复制原 DAG 节点 ID |
| 删除节点 | `cell.remove`，提示保存修改 | 连线随图结构移除，保存后才影响后端 |
| 空白处添加节点 | `fcShowBlankMenu → fcAddNodeAt` | 新建画布节点、标脏；后续由 fcSave 持久化 |
| 单向 / 双向箭头 | `fcShowEdgeMenu → setData → fcApplyEdgeStyle` | 更改 edgeType 并标脏，不能把双向视觉箭头等同于可执行 DAG 循环依赖 |
| 删除连线 | `cell.remove → fcMarkDirty` | 本地图变更，待保存 |
| 拖动 / 框选 / 连线 / 缩放 | `buildFlowChartX6` 中 `graph.on(...)` | X6 处理交互，项目事件处理器记录位置和图变更 |
| 关闭 / 点击遮罩 | `closeFlowChart` 或移除 show class | 关闭图窗口，不取消正在运行的 Agent |

`task_nodes.dependencies` 决定执行依赖；画布节点、视觉连线和任务状态需要经过 DAG 转换逻辑。读图时必须追到 `DAG.save_x6_json`，不能只看“画布上连起来了”。

## 5. 思维导图：另一份结构化数据

思维导图不是上面的任务 DAG，也不是研究资料的层级摘要。它使用 `tools/mindmap_tools.py` 维护的文档结构和历史，前端 `mmCollectData` 收集画布；`mmMarkDirty` 以短延时或约 2 秒防抖调用 `mmSave`，POST `/api/topic/<topic_id>/mindmap`。

| 按钮 / 菜单 | 前端核心逻辑 | 保存 / 其他效果 |
|---|---|---|
| 文件 / 思维导图切换 | `toggleMindMapView/showMindMapView/showFileView` | 切侧栏，必要时加载 mindmap |
| 添加节点 | `mmAddNodeBtn/mmAddNodeAt` | 新建 cell，标脏并自动保存 |
| 编辑模式 | `mmToggleEdit` | 切换拖动、编辑与连线权限 |
| 撤销 / 重做 | `mmUndo/mmRedo`，先 `mmFlushDirty` | POST mindmap/undo 或 mindmap/redo，带 steps；服务端历史游标变更，再增量还原位置 |
| 缩放百分比 / 适应画布 | `mmZoomToFit` | 调整视口，不重新规划 |
| 设置 / 自动布局 / 布局算法 | `mmShowSettingsMenu → mmAutoLayout/mmApplyLayout` | 根据树布局或 dagre 计算位置，再按相应脏标记保存 |
| 全局连线样式 | `mmApplyRouter` | 改默认连线路由，单条边的显式设置可以覆盖 |
| 节点编辑 / 确定 / 取消 | `mmShowEditor` | 确定更新节点文字/属性并标脏；取消关表单 |
| 添加子节点 | `mmAddChildNode` | 创建节点和父子连接，自动保存 |
| 排列后续枝干 | `mmLayoutSubtree` | 只计算选中节点后续子图的布局 |
| 改类型 / 改颜色 | `mmChangeNodeType/mmChangeNodeColor` | 改节点数据与视觉样式，标脏 |
| 折叠 / 展开子节点 | `mmToggleCollapse` | 改节点展开状态并刷新可见性 |
| 复制 ID / 删除 | 剪贴板 / `cell.remove → mmMarkDirty` | 前者仅复制；后者保存结构变更 |
| 让lab助手展开 / 分析 / 找关联 | `mmAskMainChat('expand'/'analyze'/'relate', cell)` | 生成包含节点文字和 ID 的提示，填主输入框并立即 `doSend()`；确实会触发聊天模型 |
| task_ref 节点“打开流程图” | `openFlowChart` | 节点存在 DAG 链接时提供，打开另一个任务图视图 |
| 多选：批量删除 / 类型 / 颜色 / 排列 / 取消选择 | `mmShowBatchMenu` | 遍历选中 cell 复用上面函数；取消只清选择 |
| 边：路由 / 跟随全局 / 颜色 / 默认色 | `mmShowEdgeMenu → _mmSyncEdgeField/_mmSyncEdgeCell` | 同步底层数据与画布边，标脏；跟随全局清除边自身 router |
| 边：实线 / 虚线 / 双向箭头 | 同上，改 dash/style/bidir | 更改展示数据，自动保存 |
| 边：编辑标签 / 删除连线 | `mmShowLabelEditor` / `cell.remove` | 修改 label 或移除边，标脏 |
| 空白处添加节点 | `mmShowBlankMenu → mmAddNodeAt` | 使用点击位置创建 |
| 移动端操作条 / 连线目标 / 取消连线 | `mmBarAction/mmMobileConnectTo/mmCancelConnect` | 操作条复用 action 回调，连线模式维护起点与目标；触控菜单由 `mmRenderMenuSheet` 生成 |

工具侧 `add_mindmap_node/add_mindmap_edge` 与 UI 都走同一份思维导图状态，但请求不等于模型一定会调用正确工具。`mmAskMainChat` 的提示只是意图；最终修改要检查工具回执和导图数据。

## 6. 设置导航、主题、头像与建议

`openSettings → pushSettingsView` 选择子页；`spBackClick` 返回上一层。每个子页通常重新拼 HTML 并绑定事件，所以只搜索初始 HTML 会漏掉大量按钮。

| 控件 | 处理函数 | 接口 / 生效范围 |
|---|---|---|
| 黑 / 灰 / 白主题 | `loadThemeSettings → setTheme` | DOM 主题与 localStorage；不影响推理逻辑 |
| 头像选择图片 | `onAvatarFileSelect → saveAvatar` | 图片缩放、转 data URL → POST `/api/settings/avatar` |
| 重置默认头像 | `resetAvatar` | 同一头像设置接口，刷新预览 |
| 隐藏顶部横幅 | `toggleBannerHidden` | `/api/settings/banner` 保存显示选项 |
| 余额展示方式 | `setBalMode` | `/api/settings/balance_display` 保存界面偏好 |
| 任务花费显示 | `toggleTaskCostVisible` | 前端显示选项，不关闭服务器计费统计 |
| AI 自动建议开关 / 频率 | `saveSuggestionEnabled/saveSuggestionFreq` | POST `/api/settings/suggestions`；修改原聊天建议配置 |
| 立即生成建议 | `generateSuggestionsNow` | 同一建议接口，执行模型生成；不是研究任务。按钮中的 Token 数是文案估计 |
| 策略设置载入 | `loadCompressConfig` | GET `/api/settings/compress` 与 `/api/settings/tools` |
| 工具过滤 / 全选 / 全不选 | 过滤事件、`cfgToolsToggleAll` | 改待保存的工具选集，不执行工具 |
| 保存策略 | `saveCompressConfig` | POST 上述两个接口，更新压缩/上下文设置和工具启用状态 |

头像面板保存的是用户头像。当前 AI 头像资源是 `public/assistant-avatar.jpg`，由消息渲染引用；这两条配置链不能混为一谈。

## 7. 模型、模型源和本地服务

| 控件 | 前端 | 接口与后端职责 |
|---|---|---|
| 模型列表 / 点选模型 | `loadModelConfig/switchModel` | GET `/api/models`、`/api/custom-providers`；POST `/api/switch-model` 更新当前选择和配置缓存 |
| 配置密钥 / 保存 / 删除 | `toggleKeyEdit/saveKey/deleteKey/configureKey` | 编辑器先本地展开；POST/DELETE `/api/model-key` 才持久化 |
| 清除所有密钥 | `clearAllKeys` | 确认后 DELETE `/api/model-key`，body `{all:true}` |
| 新增 / 编辑第三方模型源 | `openCustomProviderForm` | 打开表单；读已有源的公开配置 |
| 预设 / 协议切换 | `cpApplyPreset/cpProtoSet` | 填表单和重绘，不立即保存 |
| 测试连接 / 探测模型 | `cpReadForm → cpProbe` | POST `/api/custom-providers/probe` → `custom_providers.py` 探测 endpoint/model list |
| 模型全选 / 全不选 / 单项选择 / 手动添加 | `cpSelectAll/cpToggleModel/cpAddManualModel` | 修改表单中的模型数组；没有模型被选中时保存会再次确认 |
| 清除该源密钥 | `cpClearKey` | 标记 clearKey；点保存后才向后端提交清除意图 |
| 保存第三方源 | `cpSave` | POST `/api/custom-providers`，action=save，附模型、协议、headers 等；后端校验/保存并返回解析状态 |
| 删除第三方源 | `deleteCustomProvider` | DELETE `/api/custom-providers`；更新源列表 |
| 查余额 / 表单中查余额 | `cpQueryBalance/cpQueryBalanceForm` | POST `/api/custom-providers/balance`，依提供商能力查询；手填余额不是实时计费账单 |
| 返回模型列表 | `loadModelConfig` | 丢开当前表单视图、重新读取列表 |
| 启动本地模型 | `startLocalLlm/startLocalLlmFromPanel` | POST `/api/local-llm/start` → `local_llm.py` 管理本地进程，轮询状态显示进度 |
| 停止本地模型 | `stopLocalLlm` | POST `/api/local-llm/stop` |
| 修改上下文长度 / mmproj | `editLocalLlmCtx/editLocalLlmMmproj` | POST `/api/local-llm/config`；上下文修改路径可能触发服务重启 |
| 视觉后备开关 | `toggleVisionFallback` | `/api/vision-fallback` 更改后备配置；不表示当前模型必然具备图像能力 |
| 关闭加载进度窗 | `localLlmProgressOverlay` 内按钮事件 | 仅隐藏进度窗，后台继续加载 |

这些配置操作在 `server.Handler` 的对应分支处理，主聊天再经 `llm.py` 适配。研究 `ModelClient` 的协议限制单独判断，不能假设主聊天支持的所有 provider 都能直接用于研究。

## 8. 系统、版本、恢复与移动端

| 控件 | 调用链 | 结果与边界 |
|---|---|---|
| 开发者模式 | `toggleDevMode` | `/api/settings/devmode` 加前端显示状态；开放调试界面 |
| LLM 缓存开关 / 清空 | `toggleLlmCache/clearLlmCache/refreshLlmCacheStats` | GET/POST `/api/settings/llm_cache`；缓存命中与业务请求幂等是不同机制 |
| 回收站 | `loadRecycleBin` | GET `/api/recycle/list` |
| 回收站恢复 / 清空 | `recycleRestore/recycleClearAll` | POST `/api/recycle/restore`、`/api/recycle/clear`；页面确认后执行对应文件操作 |
| 时间机器版本列表 | `loadVersions → guardianApi` | 经 `/api/guardian/api/versions` 转发给独立 Guardian 服务 |
| 选择版本 / 回滚 | `selectArchive/restoreArchive` | 选择先本地记录；确认后 POST `/api/guardian/api/rollback`，备份/切换版本并等待服务恢复 |
| AI 文件历史 / 展开记录 | `loadAiFileHistory/toggleFhCard` | GET `/api/file_history`，展示按路径记录的修改前快照 |
| 恢复到此之前 | `restoreAiFileIdx → restoreAiFile` | POST `/api/file_restore`，按 path+record_id 恢复，服务端先记录当前内容 |
| Web 设置保存 | `saveWebConfig` | POST `/api/project-config` 保存 app_name、端口、server_ip 等；不等于当前监听 socket 已自动迁移 |
| 系统状态 | `loadSystemInfo` | 读取 `/api/system_status` 等状态数据 |
| 变更日志 / 关闭 | `loadChangelog/showChangelog/closeChangelog` | GET `/api/changelog`；关闭只收起显示 |
| 移动端地址选项 / 刷新二维码 | `renderMobilePairing/_pairRefresh` | 根据地址与连接配置生成配对内容；不是新建聊天 |
| 复制连接串 | `_pairCopy` | 剪贴板操作 |
| 连接设置（原生应用） | `Native.showSettings()` | APK 原生桥；普通网页没有 Native 对象时不提供相同能力 |
| 支持 / 关闭 / 复制地址 | `showDonationModal/closeDonationModal/copyWalletAddress` | 本地弹窗及剪贴板；没有点击后自动付款的逻辑 |
| 支持窗中的配置密钥 | `submitFreeApiKey → configureKey` | 复用 `/api/model-key` 的配置路径 |

Guardian、同步、本地模型均有独立前提；菜单存在不能作为这些服务当前已运行的证据。第 5 章解释它们与主进程的关系。

## 9. 调试面板、状态记忆与知识图

| 控件 | 代码 / 接口 | 用于定位什么 |
|---|---|---|
| 调试面板开关 / 暂停 | `toggleDebugPanel/toggleDebugPause` | 控制面板与轮询，暂停不停止聊天 |
| RPC/API/信息/领域页签 | `switchDebugTab` | 选择加载器与显示区域 |
| RPC 刷新 / 清空 | `fetchDebugLogs/clearDebugLogs` → GET `/api/debug/logs`、POST `/api/debug/logs/clear` | 工具和运行日志；清日志不删除消息 |
| send/recv/tool/error 过滤 | `applyDebugFilter` | 过滤已取到的日志项 |
| API 自动刷新 / 请求/响应/只看内容 | `fetchRawApiLogs/applyRawApiFilter` → GET `/api/raw-api-logs?limit=100` | 原始模型请求/响应；来自独立日志库 |
| 展开日志 / 复制 API 正文 | `toggleDebugEntry/toggleRawApiEntry/copyApiBody` | 本地展开与剪贴板 |
| 信息页 | `loadDebugInfo` → `/api/important-matters`、`/api/tone` | 当前重要事项与互动基调 |
| 领域页 / 展开卡片 | `loadDebugDomain` → `/api/domain-book` | 领域知识页及已有正文 |
| 本次请求内容 / 复制 / 关闭 | `showReqModal/copyReqBody/closeReqModal` → `/api/last-request?topic_id=...` | 查看组装后的模型请求，核对上下文是否真的注入 |
| 左侧“状态” / 关闭 | `openSysMemory/closeSysMemory` → `/api/sys-memory` | 系统记忆概览，不是 personal 偏好表单 |
| 技能条目 / 返回 | `viewSkill` → `/api/skill-content?name=...`；返回 `openSysMemory` | 查看技能正文，不等于执行技能 |
| 碎片列表 / 图切换 | `lazyLoadFrags/toggleFragView/loadFragGraph` → `/api/memory/fragments`、`/api/memory/graph` | 检查原有长期记忆碎片和连接 |

另一个只读页 [cmn-viz.html](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html>) 提供记忆网络、关系图、文件金字塔页签。页签/文件选择触发 `loadView`；刷新重新取图，缩放 ± 调 `graph.zoomTo`，适应窗口调 `zoomToFit`，重置恢复比例并居中。文件金字塔需要先选文件；这些按钮不启动模型、不更改记忆事实。

## 10. 如何从任意按钮继续追踪

1. 在第 12 章或源码地图搜索按钮文案；无固定文案时搜 id、data 属性或本章函数名。
2. 找 onclick、事件委托或 `{label, action}`。确认它是只改 UI，还是调用 fetch/模型。
3. 若有 HTTP，在第 11 章搜索完整路径，再查看 `Handler`、`personal.api.handle` 或 `research.api.handle` 的分支。
4. 沿具体函数追到数据库事务、文件写入、模型请求或进程控制；记录成功、异常和取消三个出口。
5. 回到前端确认响应字段怎样合并/渲染。用户看到的“完成”必须有状态依据，不能只由按钮动画判断。

自动索引是源码位置的补充，不是运行时覆盖率报告。动态数据项共享生成器，第三方 X6 内部行为不在本项目源文件扫描范围内。
