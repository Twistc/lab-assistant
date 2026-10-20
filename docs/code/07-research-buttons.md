# 07 · 个人面板与研究平台：按钮到代码

[目录](README.md) · [上一章](06-chat-buttons.md) · [下一章](08-data-and-debug.md)

本章表格按“控件 → 前端函数 → HTTP → 业务状态”阅读。研究页面的 `api(path, body)` 自动加 `/api/research/`；个人面板的 api 自动加 `/api/personal/`，并携带当前或打开弹窗时固定的 topic_id。

## 1. 个人助手顶部

| 控件 | 前端 | 接口 / 核心后端 | 最终结果 |
|---|---|---|---|
| 我的角色 `#pa-agent-button` | `PersonalAgents.openManager` | `/api/personal/agents` | 创建/编辑/归档角色；完整按钮逻辑见 [角色专章](13-roles-and-handoff.md) |
| 交给其他角色 `#pa-handoff-button` | `newTopic({handoffFrom})` | POST `/api/topic/new` | 用户确认交接说明及可选项目共享后新建对话 |
| 当前上下文 `#pa-context-button` | `openContext` | GET `/api/personal/state` 的 context_preview | 解释下一条消息可见的角色、记忆与交接说明 |
| 项目与进度 `#pa-project-button` | `openProject` → ensureTopic、api(state)、mount | GET `/api/personal/state` → PersonalStore.state | 打开表单并保存当前 revision |
| 偏好与记忆 `#pa-memory-button` | `openMemories` | 同上，读取 memories | 生成记忆列表和编辑表单 |
| 研究工作台 `#pa-research-button` | ensureTopic → researchURL → location.assign | GET 页面 `/research?topic_id=...` | 新任务可绑定原对话；此按钮本身不启动模型 |
| 研究状态卡 `[data-pa-task]` | 容器 onclick 用 closest 找卡片 | 跳转 URL 加 task_id | 打开指定研究；状态来自每约 5 秒一次的 refresh |
| 弹窗关闭 `#pa-close` | mount 内绑定 dialog.close | 无 | 关闭当前视图，不写库 |

`dialogTopic` 固定打开弹窗时的会话，避免用户切换会话后把表单写到错误 topic。`refresh` 读取期间若当前会话改变则丢弃旧显示结果。

## 2. 项目面板

| 控件 | 事件与请求 | 后端核心逻辑 |
|---|---|---|
| 应用关联 `#pa-attach` | POST `project/attach`，project_id 来自下拉框 | `PersonalStore.attach` 验证项目后修改 personal_topics；空 ID 解除关联 |
| 新建项目对话 `#pa-new-project` | close → window.newTopic → openProject | 首先创建新会话并打开项目表单；尚未填表保存时，不等于已经创建项目 |
| 保存项目进度，`#pa-project-form` submit | POST `project`，带 title/goal/phase/next_step/status/expected_revision | `save_project` 检查 revision 和绑定，在事务中保存项目与历史 |
| 项目状态 / 项目下拉选择 | 只改变表单字段 | 点应用关联或保存后才持久化 |

`action(button, fn)` 暂时禁用发起按钮、捕获错误并在 finally 恢复。它改善重复点击体验；真正的并发覆盖保护在数据库事务里。

## 3. 记忆面板

| 控件 | 前端处理 | 接口 / 写入 |
|---|---|---|
| 修改 `[data-pa-edit]` | 委托给列表 onclick；editing=当前记录，回填表单，锁定 key/scope | 不立即调用模型或写数据库 |
| 范围筛选 `#pa-memory-filter` | 按 data-pa-scope 筛选当前可见列表 | 不读取其他角色记忆 |
| 复制到公共 `[data-pa-share]` | 回填公共范围表单，由用户再保存 | 原角色记忆保留，公共副本独立修订；同名冲突采用版本检查 |
| 修订记录 `[data-pa-history]` | api(memory/history?id)；textContent 渲染版本、依据 | GET → memory_history，检查归属 |
| 停止使用 `[data-pa-forget]` | POST memory/delete，带 id/expected_version | forget，版本检查后停用；刷新列表和顶部状态 |
| 保存记忆，form submit | POST memory，默认 agent；新增 expected_version=0，编辑附旧版本 | put_memory；手动保存依据由 API 记录；同范围同 key 修订 |
| 取消修改 `#pa-memory-reset` | 清 editing，form.reset，解锁 key/scope | 无后端写入，不会删掉已有记忆 |
| 适用范围 / 类型下拉框 | 更新即将提交的字段 | 未关联项目时，项目范围选项禁用 |

这些动态按钮通过 data-pa-* 和事件委托处理，不能只搜索 HTML 中的固定 onclick。

## 4. 研究资料库

| 控件 | JavaScript 链路 | 请求 → 业务逻辑 |
|---|---|---|
| 导入文件 `#upload-button` | click 隐藏 file-input；onchange 逐文件读取 | POST sources；PDF Base64 → pypdf → Store.upsert_source；其他文件读取文本 |
| 粘贴文本 `#paste-button` | `editSource()` → 填空表单 → showModal | 打开表单本身无 POST |
| 编辑/更新 `[data-edit]` | `editSource(id)` | GET source?id，回填名称、origin、正文和 source_id |
| 保存资料，editor-form submit | 收集字段 POST → 关闭对话框 → 刷新资料/任务 | upsert_source，正文变化才生成新版本和失效传播 |
| 删除资料 `#delete-source` | confirm → POST sources/delete | delete_source，标 deleted；保留历史版本并标旧报告过期 |
| 查看记忆 `[data-memory]` | `inspectMemory` | GET memory?source_id → ensure_summaries → 显示层级节点 |
| 展开原文/子节点 `[data-evidence]` | `inspectEvidence` | GET evidence?id&history=1；历史显示允许读取，但标识非当前版本 |
| 资料复选框 `[data-source]` | source-list change 更新 state.selected Set | 只改变本次选集，不修改资料 |
| 载入两份演示资料 `#demo-button` | POST demo → 自动选中 demo_* → 填演示问题 | 从 examples/*.md upsert；没有点击开始时不会执行研究模型 |

上传按钮在前端检查 8 MB；PDF 后端还检查页数和能否提取文字。浏览器刷新看到的 source version 来自服务器，不能用文件名是否相同推断内容版本。

## 5. 研究执行与结果

| 控件 | 前端 / HTTP | 核心逻辑和渲染 |
|---|---|---|
| 策略下拉 `#mode` | 值随创建任务提交 | Store.create_task 验证四种模式；_node 决定初始材料和可用工具 |
| 开始研究 `#run-button` | POST tasks：question/source_ids/mode/topic_id | Service.start；有 linkedTopic 则 link_research；loadTask + refreshTasks |
| 历史任务 `[data-task]` | `loadTask(id)`，保存当前任务索引 | GET task?id 取报告/claims/nodes；GET events 取执行轨迹 |
| 刷新 `#refresh-button` | refreshSources、refreshTasks、loadTask | 重新读取服务端状态；不重新执行模型 |
| 取消 `#cancel-button` | POST task/cancel，再 loadTask | Service.cancel 设置 Event；事务条件更新活动态，完成已提交时保留终态 |
| 继续/重新核查 `#resume-button` | POST task/resume，再 loadTask | 新预算、版本检查、受影响节点和后继恢复为 pending |
| 导出报告 `#export-button` | 当前 report.markdown → Blob → object URL → a.download | 纯浏览器下载，不另调模型；stale 时加历史报告前缀 |
| 展开引文 `<details>` | 浏览器原生 details/summary | 展示服务端已返回的 quote、版本和偏移，不触发新研究 |
| 查看完整原文 `[data-evidence]` | `inspectEvidence` | 打开保存的来源片段；核查是否当前版本 |
| 工具原始结果 `[data-output]` | GET output?task_id&ref | Store.read_output 检查归属，原样显示已归档内容 |
| 执行记录 `<details>`、策略说明 `<details>` | 原生折叠 | 仅改变展开状态 |

运行状态时每约 2 秒调用 loadTask。`state.polling` 避免重叠轮询，终态再刷新历史列表。浏览器显示的 metrics 是服务端预算账本；不能以“按钮转圈多久”代替模型执行耗时。

## 6. 设置、文档与返回

| 控件 | 请求 / 本地行为 | 后端和边界 |
|---|---|---|
| 模型与预算 `#settings-button` | refreshStatus → 填表 → showModal | GET status 只返回公开配置和预算，API key 输入强制空白 |
| 设置保存，settings-form submit | FormData → POST settings | save_settings 全量校验字段与范围；共享锁内合并并暂存两个配置，替换失败回滚；成功清缓存，空 key 保留原值 |
| 技术文档 `#docs-button` | GET docs → 在 inspect-dialog 以文本展示 | 当前接口读取 docs/TECHNICAL.md；本源码手册是它链接的进一步阅读材料 |
| 各弹窗关闭 `[data-close]` | document click 委托 → closest(dialog).close | 无持久化操作 |
| 返回个人助手 `#personal-return` | 带 linkedTopic 时 href 为 `/?topic_id=...` | 回到原对话，任务仍后台运行 |
| 顶部 Lab Assistant 标识链接 | href `/` | 返回首页，不等于取消研究 |

模型设置同时影响使用同一 model_config 的聊天与研究；lab_config 只限制研究预算。个人聊天预算由 personal_config 控制。设置字段不意味着所有模型协议都能用于研究，ModelClient 仍验证 OpenAI 兼容协议。

共享锁是 `server._config_lock`（RLock）：切换模型可能在持锁状态下惰性加载模型缓存，因此必须支持同线程再次获取。`config_files.save_json_files` 为每个文件创建唯一临时文件，防并发临时文件冲突；写入异常时恢复原内容。单文件替换原子，但两个配置文件不是断电事务。API Key 仅在服务端保存，响应只含 `configured` 状态。

## 7. 一次完整联动的可调试路径

```text
pa-research-button
  → /research?topic_id=T
  → run-button 提交 topic_id=T
  → /api/research/tasks
  → service.start 产生 task_id=R
  → PersonalStore.link_research(T,R) 固定当时 project_id
  → 返回个人助手
  → personal.refresh 读 research_tasks(T)
  → 下一次聊天 refresh_context 带 R 的 status/stale
  → 模型调用 research_task(action=status, task_id=R)
  → require_research 校验 T 或项目归属
  → 获取 report 并继续生成个人任务产物
```

如果直接从不带 topic_id 的工作台创建任务，它可以在工作台执行，但不会自动归入某个聊天。按钮跳转携带身份和数据库关系写入是两步；少任何一步，都不能仅凭“两个页面可互相打开”宣称联动成功。
