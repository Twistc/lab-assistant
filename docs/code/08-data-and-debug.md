# 08 · 数据库、协议、状态与排错

[目录](README.md) · [上一章](07-research-buttons.md) · [下一章](09-core-code.md)

以下结构来自建表和读写代码，不需要读取你的聊天记录或密钥。完整建表位置在第 11 章。SQLite 中不少列保存 JSON 字符串；Python 方法通常在返回 API 前反序列化，不能把数据库行和 API 对象的类型直接等同。

## 1. 数据分别存在哪里

| 位置 | 所有者 | 数据与主要入口 |
|---|---|---|
| `data/chat.db` | `db.Database`、`TopicManager` | 会话、消息、topic meta、原任务图、工作记忆、压缩树、文件修改前快照、请求交付账本 |
| `data/research.db` | `research.Store`、`PersonalStore` | 研究来源/版本/记忆树/报告/证据/事件/工具输出；角色及修订、会话归属、交接、个人项目与三层记忆；研究 DAG 也显式连接此库 |
| `data/api_logs.db` | `api_logger.py` | 模型请求与响应日志；独立数据库减少大正文与聊天写入的竞争 |
| `data/intelligence.db` | `intelligence.Store` | 模型决策/验收/契约修订/经验/提示词；开启本地调试后逐次保存 `model_trace` |
| `data/missions/<topic_id>/workspace` | 文件工具与会话工作区 | 默认文件产物位置；自定义 workspace 可指向其他路径 |
| 运行配置 `model_config.json`、`lab_config.json`、`personal_config.json` | 配置模块 | 模型连接、研究预算、个人聊天预算；文档使用 `.example.json` 描述结构 |
| 浏览器 localStorage / 内存变量 | `index.html` 等 | 主题、视图状态、缓存、乐观消息、选中项；不是业务真相的唯一来源 |

`task/dag.py` 顶部历史注释提到 chat.db，但构造器接收 db_path。研究传入 research.db，因此判断存储位置要看实例化参数，而不是只看旧注释。

原 memory 模块还会在其 store 初始化时创建碎片、实体、关系等表与索引。Order Memory 有独立持久化实现；设备同步也有自己的库。完整名称和创建文件以第 11 章为准，不把全部数据描述成 research.db 一张“大记忆表”。

## 2. 聊天数据库核心表

| 表 | 主键 / 关联 | 重要字段与不变量 |
|---|---|---|
| `topics` | id | title、session_path、mission_path、total_cost、时间、last_message；topic_id 标识会话 |
| `messages` | 自增 id；topic_id → topics | role 限 user/ai/tool；text、args、thinking、ts；显示身份以 id/args 中的请求信息为基础 |
| `meta` | key | value 为文本；保存当前选择、话题级状态等；键名由调用方约定 |
| `chat_requests` | `(topic_id, request_id)`；topic 外键级联删除 | fingerprint、state、http_status、response、时间；一个发送编号只能对应一个载荷 |
| `task_instances` | id | user_request、status、root_node_id、版本/快照等；DAG 初始化会补迁移字段 |
| `task_nodes` | id；task_id、parent_id | task、status、JSON dependencies/exec_context、result、retry_count、version_hash |
| `task_edges` | id；task_id、source、target | edge_type、时间；与节点依赖需经图转换保持一致 |
| `work_memory` | 自增 id；task_id、node_id | entry_type、text、status、answer、confidence；问题与解决结果 |
| `compression_tree` | 自增 id；topic_id、parent_id | anchor_start/end、summary_text、depth、msg_db_id；表示压缩摘要与原消息区间 |
| `file_edit_history` | 自增 id；topic_id、file_path、parent_id | before/after_hash、before_content、operation；用于恢复修改前内容 |

`chat_requests.response` 保存的是本次请求自己的回执。重试从这里重放，不能取“这个会话最新一条 AI 消息”，因为后者可能已属于下一轮。

## 3. 个人状态表

| 表 | 关键约束 | 用途 |
|---|---|---|
| `personal_projects` | id；revision | title、goal、phase、next_step、status；项目检查点，跨会话共享 |
| `personal_topics` | topic_id 主键 | 每个话题最多关联一个 project_id；不同话题可以关联同一项目 |
| `personal_project_history` | `(project_id, revision)` | 保存每次项目快照 |
| `personal_memories` | id；`UNIQUE(scope,key)` | kind、content、version、status、topic_id、evidence；key 标准化后按范围唯一 |
| `personal_memory_history` | `(memory_id, version)` | 每次内容修订/停用的 snapshot |
| `personal_research_links` | task_id 主键；topic/project 索引 | 固定发起研究时的 topic_id 和 project_id |

scope 为 `global` 或项目范围标识。同 key 时，项目内容在上下文选择中覆盖全局内容，不会覆盖全局数据库原行。停用保留历史、从活跃检索中排除。保存时带 expected_version/revision 才能将“编辑旧表单”的冲突明确反馈给前端。

这些表的隔离是个人助手内部的作用域校验。项目不是独立用户账号，topic_id 也不是认证令牌。

## 4. 研究表与证据关系

| 表 | 关键字段 / 约束 | 作用 |
|---|---|---|
| `lab_sources` | id、当前 version/hash/status | 来源当前指针与名称、origin；不在此表覆盖全部历史正文 |
| `lab_versions` | `(source_id, version)`、content/hash | 不可变正文快照 |
| `lab_memory` | id、source_id/version、kind/level/ordinal、start/end、children/status | 原文叶片和逐层摘要节点；偏移指向对应版本正文 |
| `lab_tasks` | id、question、source_ids、mode、status、stale | 研究执行、最终 report、metrics 和 error |
| `lab_node_sources` | `(task_id,node_id,source_id)`、version | 节点曾使用的来源版本；恢复时寻找受影响节点 |
| `lab_claims` | id、task_id、text、evidence、verdict、reason | 当前一轮审核结果；重新保存会替换该任务的 claim 集合 |
| `lab_outputs` | id、task_id、node_id、tool_name、content | 工具原始结果；研究按 task_id，聊天用 `chat:<topic_id>` 分区 |
| `lab_events` | 自增 id、task_id、kind、payload、created_at | 追加执行轨迹；读取支持 after 游标，每次最多 500 条 |
| `task_instances/task_nodes/task_edges` | 同通用 DAG 结构 | 研究执行器复用的任务图，存在本数据库中 |

```mermaid
flowchart LR
    S[lab_sources 当前版本] --> V[lab_versions 历史正文]
    V --> M[lab_memory 叶片与摘要]
    T[lab_tasks] --> N[task_nodes]
    N --> D[lab_node_sources 来源依赖]
    D --> V
    T --> C[lab_claims]
    C --> E[evidence: source/version/start/end/quote]
    E --> M
    T --> O[lab_outputs / lab_events]
    P[personal_research_links] --> T
```

这是逻辑关系图，并不表示每条边都由 SQL FOREIGN KEY 强制约束。例如证据存成 JSON，当前版本与任务来源选择由 Python 明确检查。

## 5. 最值得看懂的请求与响应

下面是字段示意，不是从你的运行数据复制的实际记录。

### 聊天交付

```json
{
  "topic_id": "示例会话ID",
  "request_id": "每次主动发送的新编号",
  "message": "你好",
  "attachments": []
}
```

`_handle_chat` 规范化载荷并 claim。首次 claim 返回 None 才进入真实执行；同 ID 正在运行返回 HTTP 202 + `status:processing`；完成后返回原 http_status 和 payload，并加 `replayed:true`；同 ID 改正文或附件抛 RequestConflict。`_chat_json` 给既有载荷补 request_id、记录完成，再向 HTTP 写回执；topic_id 由回执构造处提供。因此连接丢失后仍可重放已记录的结果。

聊天普通文本、模型 tool_calls、浏览器消息不是同一数据格式。模型侧使用 role=`assistant/tool` 和 tool_call_id；数据库展示角色使用 ai/tool；前端由转换逻辑渲染。新增工具不能随意把整个字典当成最终聊天文字写入。

### 个人状态

GET `/api/personal/state?topic_id=...` 返回：`project`、`projects`、`memories`、`research`、`outputs`。项目更新带 expected_revision；记忆更新/停用带 expected_version。前端打开弹窗时固定 dialogTopic 和旧版本，后端在事务中再次核对。

`personal.api.handle`：未选择有效会话 → 400；找不到或不属于允许范围的记录 → 404；校验/版本冲突当前以 400 返回；带不同 Origin → 403；未预期错误 → 500 且只返回异常类型。不能把这些接口描述成全部采用 HTTP 409 的统一 REST 冲突协议。

### 研究任务

```json
{
  "question": "比较两份资料的限制，并给出原文依据",
  "source_ids": ["示例来源A", "示例来源B"],
  "mode": "adaptive",
  "topic_id": "可选的关联会话ID"
}
```

创建返回任务对象/ID，GET task 再取实时 status、stale、report、metrics、claims 和 nodes。report 主要包括 markdown、source_versions、uncertainties、verified_claims、total_claims。工具桥接会检查研究是否属于当前会话或关联项目；工作台 API 是本地单用户接口，没有同等的多租户认证隔离。

一条定位证据的结构为：

```json
{
  "id": "ev_内容派生标识",
  "memory_id": "叶片ID",
  "source_id": "来源ID",
  "name": "说明.md",
  "version": 2,
  "start": 120,
  "end": 136,
  "quote": "示意引文，真实文本以快照为准"
}
```

start/end 是 Python 字符串索引，采用左闭右开 `[start,end)`，不是 UTF-8 字节位置。示意字段不用于实际校验；真实 evidence 满足 `version_content[start:end] == quote`。空白规范化匹配成功后也要映射回原字符串，保存原始引文。

## 6. 三套状态机不要混着判断

| 对象 | 正常路径 | 中断 / 恢复 |
|---|---|---|
| 聊天交付账本 | running → done / failed | 服务重启把遗留 running 标 failed，回执 status=interrupted、HTTP 409；新发送才能执行新一轮 |
| 研究任务 | queued → running → done / partial / failed | 取消先 cancelling，检查点生效后 cancelled；重启标 interrupted；resume 再 queued |
| DAG 节点 | pending → running → done；也可 blocked/failed/split | 状态转换表在 NodeStatus；研究恢复把未完成或受影响节点恢复 pending，完整节点可复用 |

`partial` 可能来自证据不足、预算停止或执行期间版本变化；不能一律解释成报错。`stale` 是独立字段：旧报告仍存在但来源已变。一个任务曾经 done，不代表它的报告永远当前有效。

研究最终状态由 `finish_task` 事务决定。即使模型已经给出完成报告，只要最后比较发现来源版本改变，就不能把 stale 清零并继续显示为全部完成。

## 7. 并发、恢复与预算的真实边界

| 机制 | 防止什么 | 不保证什么 |
|---|---|---|
| `ChatRequests.claim` 的 BEGIN IMMEDIATE + 唯一键 | 同 ID 并发重试重复取得执行权 | 不保证外部副作用 exactly-once；崩溃发生在文件操作与回执落库之间仍有不确定性 |
| 话题/线程上下文、输出分区 | 工具误用别的会话状态或归档 | 不是操作系统沙箱或多租户认证 |
| 项目 revision / 记忆 version | 旧表单静默覆盖新状态 | 不自动合并两份互相冲突的编辑 |
| 研究 `active` 字典 + Lock | 同一进程重复 resume；限制最多 6 个在途任务 | 不具备多进程分布式队列和 leader 选举 |
| 2 个研究 worker | 不同任务可并行 | 同一研究 DAG 当前按一个 runnable 节点逐个执行 |
| 工具输出先归档再裁剪 | 压缩后能按 ref 恢复原文 | 自动摘要本身可能遗漏信息，恢复取决于模型/调用方选择 |
| 节点检查点与来源依赖 | 失败重启、资料变化后复用无关完成节点 | 不从模型流中间 Token 继续，也不是字符级增量重算 |
| 调用前计账、输出额度、重试预算 | 失败/续轮通过重置计数无限循环 | 本地估算不是提供商账单；并非对所有基础辅助模型线程的全局总闸 |
| Origin 检查 | 拒绝带不同 Origin 的个人/研究请求 | 不是登录、CSRF token、网络访问控制的完整替代 |

SQLite Store 每次建立连接、使用 WAL/busy_timeout、成功提交失败回滚。DAG 又有自己的 RLock。锁的保护对象和事务范围不同：Python Lock 不跨进程；数据库事务能保证该数据库的写入一致性，也不能把磁盘文件、外部 API 与两个数据库一起变成一个原子事务。

## 8. 沿证据定位问题

| 现象 | 先看哪里 | 下一步验证 |
|---|---|---|
| 点击发送，思考一闪就没了 | 浏览器 Network 的 `/api/chat` 状态与 request_id | 查看回执是否 replayed/processing/error；对照 chat_requests、messages 与 ChatIdentity，不能先假设模型没回答 |
| 刷新后丢消息 / 出现重复 | 消息 id、request_id、`loadNewMessages`、后台同步与 history 合并 | 区分同一身份重复到达与两个真实轮次的相同内容 |
| 偏好保存了但模型没用 | personal/state 与 `/api/last-request` | scope、status、项目覆盖、注入上限、refresh_context 是否真的进入本轮请求 |
| 新对话不知道项目进度 | personal_topics 的绑定与 personal/state.project | 检查是否显式关联；不要以存在同名聊天判断已共享项目 |
| 页面说项目版本冲突 | expected_revision 与服务器 revision | 重新读取后再编辑；不要绕过检查直接 UPDATE |
| 研究一直 queued | active 数量、工作线程和 events | 区分排队、提交失败、进程重启中断；浏览器刷新不等于 resume |
| 研究 partial | error、claims.verdict/reason、metrics.last_attempt | 区分预算、证据不足、资料变化；再决定补资料或 resume |
| 报告有引文但结论不可信 | source/version/start/end/quote 与审核理由 | 字符存在只证明可定位；结合附近原文、否定范围和推断强度判断 |
| 更新资料后仍看到旧报告 | task.stale、lab_node_sources、changed_nodes、finish_task | 旧报告允许保留但必须标过期；只有重新核查成功才作为当前结论 |
| “恢复结果”找不到 ref | lab_outputs.task_id 与本轮 topic/task | 聊天用 `chat:<topic_id>`；相同 ref 不能跨归属读取 |
| 工具列表找不到某工具 | 注册 import、registry、enabled 配置、折叠发现机制 | 装饰器声明存在不等于该轮 schema 已暴露 |
| 设置里的 Guardian/本地模型失败 | 对应服务是否启动、端口和安装依赖 | 不把独立服务故障当成研究引擎故障 |

排错时先固定 topic_id、request_id 或 task_id，再沿事件/接口/存储追踪。没有身份关联的混合日志，很容易把另一个线程的成功或失败当成本次结果。

### 金额显示和汇率日志（2026-10-16）

界面统一使用人民币。`/api/cost` 和兼容入口 `/api/omp_cost` 返回 `currency=CNY`、`total_cost_cny`、`total_spent_cny`、`calib_factor`，不再返回美元金额/汇率，也不会发起汇率网络请求。之前每 8 秒费用轮询触发外部汇率失败的路径已删除；其他 `GET ... 200` 仍是正常状态同步日志。

`public/money.js` 统一处理金额：只接受明确的 CNY/RMB 数值，缺失、非法或其他币种显示未知，真实零值显示 ¥0.00。`custom_providers.query_balance` 优先人民币账户并同时返回兼容的 `balance/remaining`，修复旧调用方读不到余额的问题；无人民币余额不触发“余额耗尽”警告。手填金额与模型价格表单单位固定为元。

DeepSeek 原有人民币价表和已保存累计金额保留。智谱旧价表改为历史默认换算值对应的人民币本地估算表，不能称为最新官方报价。历史其他币种记录不直接换符号，智能策略没有人民币单价时显示费用未知。旧数据库的单次单位迁移仍保留兼容保护，不会对已经迁移的人民币账目再次乘系数。

### 查看模型接口实际返回的推理

回复上方的过程框支持选中文字后 Ctrl+C，也可点击“复制思考内容”。`public/index.html:copyProcThinking` 从当前过程的原始推理片段按顺序拼接，缺失的历史片段先调用 `/api/message-thinking` 加载，确认完整后再复制；运行中复制当前已返回的内容。按钮不会改变展开状态，正文也不再触发折叠。异步加载后复核 topic_id 与切换序号；失败不会假报复制成功。此界面修复于 2026-10-16，刷新页面即可生效。

在“智能策略 → 策略配置 → 本地调试”开启“记录每轮接口返回的完整推理与输出”和“请求 DeepSeek 返回推理内容”，保存后发送新请求。普通聊天的过程泡可展开推理；定位某一次模型调用时，进入“执行记录 → 展开对应运行 → 逐轮调试”。这里逐次展示接口推理、原始正文、工具参数、结束原因和预算，不截短文本。执行中查看后需要重新打开面板或切换标签刷新记录。

调用路径为 `server._run_chat → chat_stream_cached → llm.chat_stream → thinking_delta → model_trace`。底层对应 DeepSeek 的 `reasoning_content` 字段；模型提供的推理不是程序事实，仍要与工具返回、文件、清单和状态比较。未返回推理的调用明确显示为空，历史关闭推理的请求不能恢复“当时的完整想法”。完整 API 请求/响应另在 `data/api_logs.db`，可能含用户上下文，应在本机调试使用。

`intelligence_config.json` 中 `debug.enabled/request_reasoning` 控制下一轮行为，默认关闭；共享公网模式不启用新的 trace 路径。关闭后不再为新请求记录 trace，已有记录仍保留。推理也占用模型输出额度和请求预算。实现、存储及边界详见 [智能策略专章](19-intelligence-routing-and-learning.md#81-本地逐轮推理调试)，Word 实例见 [故障复盘](../DEBUG-2026-10-15-WORD.md)。

## 9. 测试地图与可复现验证

| 测试 / 验收文件 | 证明的主要行为 |
|---|---|
| `tests/test_chat_requests.py` | 同文新 ID、同 ID 重放、载荷冲突、并发 claim、重启、级联删除 |
| `tests/chat_identity.test.js` | 不同轮次相同文本保留；POST/轮询合并；乐观消息对账 |
| `tests/test_personal.py` | 范围、版本、持久化、项目衔接、用户证据、研究联动、长输出和聊天预算 |
| `tests/test_research.py` | 来源失效、引用、真实 DAG 协议路径、局部重跑、压缩消息配对、预算/取消 |
| `tests/test_research_api.py` | 参数/Origin/密钥公开面、设置回滚、取消/完成竞态、队列取消/异常、幂等与上限、瞬态重试计账 |
| `tests/test_shell_contract.py` | Windows 命令语义、解释器一致性、Word/Excel 实际生成读取 |
| `scripts/smoke_runtime_boundaries.py` | 真实 HTTP 拒绝无效请求且无写入、并发设置/切模型、初次历史切换、研究 UI 更新/导出/取消 |
| `tests/test_context_focus.py` | 聚焦方向、默认哨兵、自定义保护、压力重组不膨胀 |
| `tests/test_legacy_repairs.py` | 文件摘要失效、Order Memory 未知/冲突、run_task 不假完成、provider 配置 |
| `scripts/smoke_chat_delivery.py` | 完整页面连续问候、网络交付未知、切换/刷新后恢复 |
| `scripts/smoke_personal.py` | 个人面板、真实偏好与项目延续、文件产物、聊天研究联动 |
| `scripts/smoke_browser.py`、`smoke_update.py` | 研究页面、导入/导出、证据查看、修改来源后再核查 |
| `research/evaluate.py` | 四种策略的固定案例对照、工具归档和 Order Memory 实验 |

离线回归命令：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
node --test tests/chat_identity.test.js
```

截至 2026-10-16 最新验收为 233 项 Python、17 项前端测试，以及确定性浏览器和小规模真实 DeepSeek 流程，详细条件与结果见 [EVALUATION.md](../EVALUATION.md) 和 [质量审查](../QUALITY-AUDIT-2026-10-16.md)。模型替身测试验证工程状态，真实用例也不能外推成所有问题的准确率。

请求体在 `Handler._read_json_body` 严格校验后才进入变更接口，错误 JSON / UTF-8 不再降级成空对象；读取长度与超时均有边界。首次历史加载的消费者也必须处理 `loadMessages` 返回 null（请求失败或用户已切换视图），否则即使加载器本身防串话正确，调用方仍会毁掉当前界面。源码运行的 `run_python` 用 `sys.executable`，shell 的 PATH 优先同一解释器目录；`python-docx`、`openpyxl` 从项目安装清单安装，避免“检查依赖”和“执行生成”落在不同环境。

## 10. 把“看懂”变成能讨论 30–40 分钟

建议用代码做下面六个推演，每个都指出函数、状态、失败出口和测试，而不是只背概念：

1. 同一个用户连续发两次“你好”，第一次回执还在路上。解释两个 request_id、乐观消息、模型调用次数、POST 和轮询的合并。
2. 两个页面同时编辑同一项目，一方先保存。解释 revision 在何处被比较、另一个表单会得到什么错误。
3. 工具返回 5 万字符，后面又要核对开头一句。解释归档、预览、ref 归属、恢复分页、摘要的局限。
4. 研究节点 A 用资料甲，B 依赖 A，C 独立用资料乙；只改甲。解释 changed_nodes 与后继闭包为什么重跑 A/B，何时会退化为全部重跑。
5. 模型引用文字正确但推断错误。解释 locate_quote 与语义审阅分工、有限返工、partial、同模型审核的偏差。
6. 研究刚审阅完，另一个请求修改来源。解释为什么必须在 finish_task 的写事务中再次检查版本。

讨论取舍时，可以从实际限制延伸：如何做评估集与人工标注、把 BM25 全量扫描改成索引、采用持久队列支持多进程、让工具副作用可重试、缩小主聊天固定上下文。它们是合理的后续方向，不应当作当前已实现功能写入简历。
