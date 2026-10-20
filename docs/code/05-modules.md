# 05 · 通用 DAG、基础记忆与扩展模块

[目录](README.md) · [上一章](04-research-runtime.md) · [下一章](06-chat-buttons.md)

## 1. `task/`：图结构和执行器是两件事

| 文件 | 核心实现 | 如何参与 |
|---|---|---|
| `dag.py` | `DAG`、`NodeStatus` | SQLite 图存储、状态转换、依赖查询、快照、X6 转换 |
| `planner.py` | `structured_plan`、`coarse_plan`、`dynamic_split`、`template_load` | 验证明确步骤与依赖、模型生成粗计划、细分任务、读取模板 |
| `executor.py` | `TaskExecutor` | 初始化图、挑选节点、切换上下文、执行、检测问题与结束 |
| `attention_focus.py` | `AttentionFocus`、`slide_in/slide_out` | 当前节点、问题队列、父/兄弟、实体状态、最近求解结果五块上下文 |
| `work_memory.py` | `WorkMemory`、`roundtrip_solve` | 节点 questions/blockers/uncertains 等短期问题与回答 |
| `thought_chain.py` | 思考步骤存取 | 记录节点的结构化思考链；不是模型隐藏思维的完整重放 |
| `reflection.py` | 结束后的沉淀 | 把任务执行中的可保存结果交给记忆机制 |
| `prompts.py` | 任务提示模板 | 规划、执行和求解时组装提示 |

研究引擎直接使用 `DAG(task_id, db_path=research.db)`，自行调用 `_node` 执行；没有通过通用 `TaskExecutor.run` 再包一层研究。

原个人助手的 `run_task` 工具走 `TaskExecutor.run`，其模型回调由 `research.legacy.task_callback` 提供。这个回调只开放一组限定的读取、搜索工具，并设置预算。没有 callable 时执行器明确报错，不能把未实际执行的节点标 done。

### 可执行节点的定义

`DAG.get_runnable_nodes` 只看当前 task_id 的 pending 节点。没有依赖即可执行；有依赖时要求所有依赖 ID 都存在于同一个 task，并且状态为 DONE 或 SPLIT。必须同时检查“查出的数量”和“查出的状态”，否则缺失依赖可能被 `all([])==True` 错判通过。

图还有用于前端展示的边与层级。`get_x6_json/save_x6_json` 在数据库状态和画布节点/连线间转换；画布布局变动不等于工具已执行。节点编辑、结构改动、状态更新各自需要经过对应保存逻辑。

`create_task(request,nodes)` 可以直接提交 `{id,task,dependencies}` 步骤；`structured_plan` 在写库前拒绝缺失引用、重复 ID、自依赖和环，保留并行起点。`TaskExecutor.init_task` 把局部步骤 ID 映射为实际节点 ID，并为连线保存对应调度依赖，避免图上有依赖但执行器无等待条件。省略 `nodes` 时仍保留旧三步骨架降级；已有会话的图不会被自动覆盖。本轮明确只规划、等待确认时不要求交付后续文件，四步任务图实测见 [复盘](../TOOL-DISCOVERY-2026-10-17.md)。

### 两类“聚焦”不能混淆

`task/attention_focus.py` 是节点滑入滑出的五块任务上下文；根目录 `context_focus.py` 是聊天系统提示块的筛选规则。后者的 level=15 是历史兼容的“全部保留”哨兵；其他 level 使用块权重 `>= threshold`。压力下提高阈值会移除更多低权重内容；显式指定或自定义块时不擅自更改。剩余轮数和 revision 保存在 topic meta，防止旧轮次覆盖新设置。

## 2. `memory/`：长期记忆链

下面是按实现职责归纳，不将基础命名当成已证明的认知科学效果。

| 文件 | 核心职责 / 入口 |
|---|---|
| `fragment_store.py` | 碎片保存、recall、候选打分、MMR 选择、归档与索引重建 |
| `entity_store.py` | 实体名称标准化、upsert、名称/embedding 检索和活跃状态 |
| `relation_store.py` | 实体关系、事实、因果邻居、关系更新与失效 |
| `extractor.py` | 调模型提取实体、关系、认知标签与重要程度 |
| `summary_tree.py` | 按时间层级聚合的摘要树和向上重算 |
| `knowledge_pages.py` | 知识核心吸收、物化页面、版本与分组 |
| `file_slicer.py` | 按代码/文档/通用文本规则切片；研究也复用它 |
| `file_crystal_store.py` | 文件切片索引、内容哈希、摘要层级与文件变更失效 |
| `cmn_retriever.py` | 汇合多个 store，按索引/关系扩展召回，处理来源与衰减 |
| `reflection.py` | 管理深度整理任务、检查点与 MemoryAI 调用 |
| `reflection_loop.py` | 弱关联、知识整理、叙事整合等维护流程 |
| `msg_vectors.py` | 用户消息向量、相关会话召回与上下文读取 |
| `embedder.py` | ONNX、sentence-transformers、Ollama/OpenAI 等路径和 hashing fallback |
| `vec_index.py` | sqlite 向量扩展包装及可用性检测 |
| `cmn_viz.py` | 把记忆/关系/摘要结构转换成展示数据 |

基础 memory、personal 用户偏好、research 来源证据具有不同更新语义。研究 BM25 没有依赖基础 embedding 是否下载成功；embedding 缺失时的 hashing fallback 也不等于具备语义同义词理解。

文件变更会影响叶片和祖先摘要。二开修复了修改、缩短、删除、追加后的失效行为。阅读 `FileCrystalStore` 应同时看“写/更新路径”和“读取是否检查当前哈希”，只看生成摘要函数会漏掉一致性问题。

## 3. `tools/`：按能力分组的全量地图

每个工具的 schema、描述和实际函数见第 11 章。以下表覆盖实现文件，不把所有工具都当成每轮必用。

| 文件 / 文件组 | 框架与核心逻辑 |
|---|---|
| `registry.py` | 装饰器注册；常驻/折叠工具表；名称到 callable；错误包装 |
| `discover.py`、`meta_tools.py`、`tool_router.py` | 列表、折叠组发现、高级工具执行、候选工具检索 |
| `task_context.py` | 线程级话题和用户原文，供工具判断归属 |
| `personal_tools.py`、`research_tools.py` | 个人状态与研究之间的工具桥接，详见第 3、4 章 |
| `file_tools.py` | 路径解析、工作区边界、读取/写入/grep、文件历史与恢复 |
| `edit_tool.py` | 行号、正则、模糊匹配、patch 等编辑方式；产生变更与错误信息 |
| `bash.py` | 配置工作区、启动命令进程、输出流、超时/进程树处理与危险模式检查 |
| `check_python.py`、`code_ast.py` | Python 检查/运行；Python AST 及其他语言的规则化符号定位 |
| `file_search.py` | 将模型搜索请求交给根目录 file_search 引擎 |
| `web_search.py`、`web_fetch.py` | 搜索源解析、缓存/同请求合并，网页抓取与正文清理 |
| `template_engine.py` | 模板发现、变量和循环渲染、预览与文件创建 |
| `task_tools.py` | 当前会话、标题、历史、工作区、续轮和任务删除等操作 |
| `task_v4_tools.py` | 创建图、开始/完成节点、阻塞/问题、改依赖、模板、run_task、思考链 |
| `mindmap_tools.py` | 思维导图 JSON 增删改、保存、历史序号、undo/redo 与模型写通道 |
| `memory_tools.py` | 碎片记忆增删改、强化、回溯、压缩树与历史展开等工具 |
| `domain_book_tools.py` | 领域页 CRUD、当前话题激活页覆盖、关联知识和检索 |
| `important_matters.py` | 重要事项增改删及互动基调更新 |
| `matters_event_store.py`、`mission_overlay.py` | 重要事项事件沿革、任务暂存写入与结束合并 |
| `perspective.py` | 视角模式和相应系统文案词汇 |
| `focus_tools.py` | 设置聊天提示块聚焦等级、自定义块和恢复轮数 |
| `ask_user.py` | 保存待回答问题，阻塞等待用户回执，按任务定位 |
| `spawn_agent.py` | 子任务模型/工具执行与可用工具限制；这是项目内部工具，不是 Codex 会话代理 |
| `rules_engine_tools.py` | 条件校验、规则列表和规则 CRUD |
| `audit_guard.py` | 执行动作前匹配历史事件中记录的问题模式 |
| `order_memory_tools.py`、`order_memory_core.py` | 序关系观察/比较与独立秩学习实验 |
| `image_gen_tool.py` | 把图像生成调用连接到工作区和图像后端 |
| `crystal_session.py` | 线程内当前文件/切片读取会话，支持后续展开 |

文件工具会保存修改前快照到 `file_edit_history`，`file_restore` 根据 path+record_id 恢复，并先记录当前状态，允许再次恢复。它不自动记录任意外部软件对文件的修改。

`bash` 的模式检查与路径约束是应用层防护，不能描述为操作系统沙箱。当前是本机单用户应用，拥有进程本身能访问的资源。

## 4. Order Memory 的算法与边界

文本标识先规范化，再映射为固定维度稀疏向量。观察 `a < b` 时计算 `gap = w·v_b - w·v_a`；不满足 margin 则更新 `w += eta*(v_b-v_a)`。surprise 门控减少重复已满足关系的权重更新，但每次观察仍记录事件。

`compare` 还构造观察关系图，检查 a→b/b→a 的可追溯路径。没有路径返回 unknown；形成环返回 conflict；分数不足或方向与路径冲突返回 ambiguous；两者一致才返回 supported。margin 不是概率。

这部分未接入主研究闭环。评测中图方法在确定性传递关系上更直接，不能仅因使用向量/在线更新就宣称先进于图算法。

## 5. 根目录与外部适配

| 文件 | 责任与接入点 |
|---|---|
| `db.py` | 聊天数据库；每线程连接、WAL、锁重试、消息/话题/元数据 |
| `config.py` | 环境变量与基础默认参数；运行时 JSON/meta 可有覆盖逻辑 |
| `llm.py`、`llm_cache.py` | 模型协议/流事件与可选后台调用缓存 |
| `custom_providers.py` | 第三方模型源 CRUD、协议探测、公共信息脱敏与余额查询 |
| `local_llm.py` | 探测/启动本地 llama.cpp 服务、模型路径、上下文与视觉配置 |
| `mcp_client.py` | 子进程 JSON-RPC、请求 ID/回执、工具列表与调用 |
| `api_logger.py` | 独立 api_logs.db，避免大请求体占用聊天库写锁 |
| `attention_metrics.py` | 工作记忆等界面指标计算和缓存；指标名不等于实测认知能力 |
| `loop_detector.py` | 记录工具类别，识别反复探索但未落地的模式，给循环提醒 |
| `skills_scanner.py` | 扫描技能 frontmatter、索引和模板；不表示自动加载所有技能全文 |
| `reminder_worker.py` | 提醒数据读写与后台检查 |
| `state_manager.py` | 守护/服务状态及进度日志 |
| `version_manager.py`、`guardian.py` | 版本归档、槽位切换、健康探测、回滚；属于独立 Guardian 部署能力 |
| `desktop.py` | pywebview 窗口及 WinApi；浏览器里对应原生按钮不会具备同样能力 |
| `crypto_utils.py` | 基础共享密钥/加解密辅助；并非主聊天的账户认证系统 |
| `image_gen.py` | 图像生成后端；具体工具是否注册/配置需沿调用入口确认 |
| `web_search.py` | 根目录简易搜索辅助；与 tools/web_search.py 的工具路径分开 |
| `rpc_server.py` | 兼容入口；当前主运行时是 server.py |
| `x6_graph_view.js` | 独立 ES module 图组件；主 HTML 实际任务图入口为内联 buildFlowChartX6 |

## 6. 独立目录

`file_search/core.py` 统一查询和结果；`adapters/native.py` 用本机目录能力，`adapters/everything.py` 对接 Windows Everything。后者需要对应服务可用。

`rules_engine/state_probe.py` 汇总服务状态；`run_rules.py` 加载规则、受限求值和产生提示；`rule_worker.py` 周期检查并触发提醒。规则条件校验不等于允许执行任意 Python。

`sync_protocol.py` 包含行哈希、树差异与冲突解决；client 交换本地变更，server 保存设备与规范行。它们没有自动覆盖新增 personal/research 表的完整分布式一致性保证，主服务目前也不是分布式 Agent。

`prompts/` 的 consolidation、memory、narrative、file_crystal 提示分别被对应整理模块读取。阅读时以实际调用点为准，不能因为模板文件存在就推断每次聊天都执行。

## 7. 前端框架与非业务资源

`index.html` 将大量 CSS、状态、渲染和事件写在单文件；`personal.js/css` 追加顶部个人面板；`research.html/js/css` 是独立页面；`mindmap.js` 管理文件侧栏的思维导图；`cmn-viz.html` 展示基础记忆图。

`chat_identity.js` 是从聊天中抽出的消息身份模块；`assistant-avatar.jpg` 是当前 AI 气泡资源。头像设置面板保存的是用户头像，不能据此推断它会修改这张 AI 图片。

测试与验收脚本在第 8 章分类。全部 141 个扫描到的项目源文件（不含第三方 vendor、运行数据和文档扫描器本身）及其函数位置见第 10 章；统计随代码变化应重新生成。
