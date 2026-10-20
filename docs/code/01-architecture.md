# 01 · 整体架构与模块边界

[目录](README.md) · [下一章：聊天运行时](02-chat-runtime.md)

## 1. 项目真正采用的框架

主应用是 Python 标准库 `ThreadingHTTPServer` 加原生 HTML/CSS/JavaScript。没有使用 FastAPI、React、LangChain 或 LangGraph 作为主框架。Agent 的控制循环直接写在 Python 中；任务图使用项目自己的 `task.dag.DAG`；模型接口兼容 OpenAI Chat Completions，原聊天还保留 Anthropic 适配。

| 层 | 实现 | 责任 |
|---|---|---|
| 启动 | `app.py:main`、`server.py:main/create_server` | 补本地配置、选择端口、初始化数据库与工具、创建 HTTP 服务 |
| HTTP | `server.py:Handler`、`personal/api.py:handle`、`research/api.py:handle` | 解析请求、调用业务对象、序列化响应 |
| 个人聊天 | `Handler._handle_chat/_run_chat` | 请求幂等、构建上下文、模型/工具循环、取消、最终消息落库 |
| 长期个人状态 | `personal/` | 角色配置与会话归属、公共/角色/项目记忆、交接说明、项目检查点、跨对话研究关联、上下文和请求预算 |
| 研究 | `research/` | 资料版本、检索、节点执行、证据审阅、结果失效和恢复 |
| 公共任务图 | `task/` | 节点、依赖、状态、可执行节点查询、图编辑及执行器 |
| 模型工具 | `tools/`、`mcp_client.py` | 注册工具 schema、分发参数、访问文件/记忆/任务/外部能力 |
| 基础记忆 | `memory/` | 碎片、实体、关系、文件切片、摘要、反思和召回 |
| 浏览器 | `public/index.html`、`personal.js`、`research.js`、`mindmap.js` | 页面状态、事件、请求、轮询和渲染 |
| 图和文本显示 | `public/vendor/` | X6、dagre、marked、DOMPurify；固定版本与许可证来自 vendor 清单 |

`sync/sync_server.py` 是单独的 Flask 同步服务。它的存在不意味着主应用是 Flask，也不意味着运行 `app.py` 会启动同步服务。

## 2. 进程与模块图

```mermaid
flowchart TD
    Browser[浏览器] --> HTTP[ThreadingHTTPServer / Handler]
    HTTP --> Chat[个人聊天请求线程]
    HTTP --> PA[personal.api]
    HTTP --> RA[research.api]
    Chat --> LLM[llm.chat_stream_cached]
    Chat --> Registry[tools.registry.execute_tool]
    Registry --> Personal[PersonalStore]
    Registry --> Service[ResearchService]
    PA --> Personal
    RA --> Service
    Service --> Pool[2 个研究工作线程]
    Pool --> Engine[ResearchEngine]
    Engine --> Model[ModelClient]
    Engine --> DAG[task.dag.DAG]
    Engine --> Store[research.Store]
    Personal --> Store
    Chat --> ChatDB[(chat.db)]
    Store --> ResearchDB[(research.db)]
    DAG --> ResearchDB
```

HTTP 请求线程和研究线程池是同一个 Python 进程中的不同线程。研究请求很快返回任务 ID，后台继续执行；聊天的 `/api/chat` 通常保持连接直至本轮结束。前端通过 `/api/working` 查看聊天中间状态，因此看到文字逐步出现，并不代表浏览器直接接收了模型 SSE。

当前有两条主要模型循环：个人聊天 `_run_chat` 与研究节点 `_node`。它们共享模型配置、部分工具和 DAG 基础设施，但并不是同一套上下文、同一份预算或完全相同的调度器。原有 `run_task`、子任务和记忆整理还各有辅助模型调用，见第 5 章。

## 3. 启动链路

```text
start.bat
  → .venv/Scripts/python.exe app.py
  → app.main：切换项目根目录；创建 data；缺失时复制 *.example.json
  → 探测当前端口的 /api/research/status，已有匹配服务则复用
  → server.main：读取参数、启动既有后台维护线程
  → create_server：绑定 Database / TopicManager / ChatRequests
  → ThreadingHTTPServer.serve_forever
```

`app.py` 退出时调用 `research.engine.close_services()`，向活跃任务设置取消事件并关闭线程池。服务重启不会从模型输出的中间 Token 自动续写：聊天未完成请求被标记中断；研究任务保留检查点，等待 resume。

`server.main` 会启动提醒、建议刷新等基础维护线程。研究服务通过 `get_service(root)` 按根目录惰性创建，并缓存在 `_services` 中；首次请求研究或个人状态时即可创建研究库。不要将“惰性创建服务”理解为“自动开始研究任务”。

## 4. 四种身份及其边界

| 身份 | 创建 / 保存 | 用途 |
|---|---|---|
| `topic_id` | `TopicManager` / `chat.db.topics` | 一个聊天会话，拥有消息、工作区与原任务执行现场 |
| `project_id` | `PersonalStore.save_project` | 多个会话共享目标、阶段、下一步与项目记忆 |
| `task_id` | `Store.create_task`、`DAG.create_task` | 一次具体研究或通用任务图；不能和会话 ID 混用 |
| `request_id` | 浏览器 `ChatIdentity.requestId` | 一次用户发送的交付身份；网络重试复用，主动再次发送则新建 |

研究任务通过 `personal_research_links(task_id, topic_id, project_id)` 连接个人助手。project_id 在发起任务时记录；更换一个对话的项目绑定不会把历史研究的归属一起改写。

项目关联共享长期状态，不会合并所有对话全文、文件夹或 DAG。`data/missions/<topic_id>/workspace` 仍属于原会话。

## 5. 代码目录各自是什么

| 目录 / 文件组 | 阅读入口 | 所处位置 |
|---|---|---|
| `personal/` | `store.py` → `context.py` → `api.py` | 主流程，二开新增 |
| `research/` | `store.py` → `engine.py` → `evidence.py` | 主流程的专项模块，二开新增 |
| `task/` | `dag.py` → `executor.py` → `planner.py` | 基础公共能力，修复后复用 |
| `memory/` | `fragment_store.py`、`cmn_retriever.py`、`file_crystal_store.py` | 基础长期记忆链；与个人偏好、研究证据分开 |
| `tools/` | `__init__.py` → `registry.py` → 具体工具 | 主流程入口，另含可选工具与实验 |
| `public/` | `index.html`、`personal.js`、`research.js` | 个人聊天与研究界面 |
| `file_search/` | `core.py`、`adapters/` | 文件检索平台适配 |
| `prompts/` | 按调用方追踪 | 记忆提取、整理、叙事等提示文本 |
| `rules_engine/` | `run_rules.py`、`rule_worker.py` | 基础规则机制，独立状态探测与执行 |
| `sync/` | `sync_protocol.py`、`sync_client.py`、`sync_server.py` | 独立设备同步能力 |
| `guardian.py`、`version_manager.py` | 守护服务与版本槽位 | 额外部署入口；当前 app.py 不自动启动 Guardian |
| `desktop.py` | `WinApi` | pywebview 桌面外壳，网页模式没有这些原生窗口能力 |
| `tests/`、`scripts/` | 测试名称、验收脚本 | 证明部分行为的开发辅助，不参与模型主循环 |

## 6. 必须分清的保证

事务、唯一键、版本比较、取消事件和引用字符校验属于代码约束；“只在用户明确要求时记忆”“工具成功后再宣称完成”“正确理解证据”部分依赖模型遵循提示。文档与面试表述不能把后者说成形式化保证。

源码里存在功能不等于当前配置可用或已有端到端验证。联网搜索、MCP、本地模型、图像生成、Guardian、设备同步依赖各自环境。研究默认只使用导入资料；`Order Memory` 保留为独立实验。
