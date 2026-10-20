# 13 · 角色、分层记忆与显式交接

[源码手册目录](README.md) · [个人状态](03-personal-state.md) · [按钮总表](07-research-buttons.md)

角色层实现长期 Agent 身份、独立记忆和可持续协作，使用 Lab Assistant 的直接模型接口与现有聊天循环。每个会话固定属于一个角色。已有手动交接保留；2026-10-09 新增通用主助手向专职伙伴的异步派工，详见 [后台协作、结果回报与时序](14-async-collaboration.md)。

## 1. 模块与调用链

| 模块 | 核心入口 | 职责 |
|---|---|---|
| `personal/agents.py` | `AgentStoreMixin` | 默认角色、配置修订、软归档、会话归属、交接快照、旧召回过滤 |
| `personal/store.py` | `PersonalStore` | 在公共/角色/项目命名空间中读写、纠正和停用记忆 |
| `personal/context.py` | `resolve_memories/context_payload/refresh_context` | 确定性解决同名冲突，限制注入长度，组合角色与交接说明 |
| `personal/api.py` | `handle/create_role_topic` | 角色管理接口，新会话的验证、绑定、工作区建立和失败清理 |
| `personal/policy.py` | `check_role_tool` | 禁止旧无范围记忆工具绕过新入口，阻止跨角色读取对话 |
| `server.py` | `Handler._run_chat` | 每次用户请求固定角色配置快照，每次模型调用刷新记忆 |
| `public/agents.js` | `chooseForNewTopic/openManager` | 角色选择、自定义、编辑、修订记录、归档和交接表单 |
| `public/personal.js` | `openMemories/openContext` | 分范围记忆、覆盖解释、公共复制确认与上下文预览 |

```mermaid
flowchart TD
    New[新建对话或首次发送] --> Pick[选择角色]
    Pick --> Create[POST /api/topic/new]
    Create --> Bind[固定 topic_id 到 agent_id]
    Bind --> Chat[原聊天与工具循环]
    Chat --> Profile[读取角色配置快照]
    Profile --> Context[每次模型调用前更新状态]
    Public[公共记忆 global] --> Context
    Private[角色记忆 agent:id] --> Context
    Project[当前项目记忆 project_id] --> Context
    Context --> Resolve[项目优先于角色 角色优先于公共]
    Resolve --> Model[现有 DeepSeek 模型接口]
    Handoff[用户确认交接说明] --> Create
```

## 2. 数据结构与兼容策略

角色与记忆表在 `data/research.db`。后台任务 `agent_delegations` 与聊天消息放在 `data/chat.db`，以便结果通知和已投递标记在同一事务提交。

| 表 | 关键字段 | 不变量 |
|---|---|---|
| `personal_agents` | id、name、nickname、name_key、purpose、personality、instructions、status、revision、builtin | ID 稳定；昵称可编辑；规范化名称唯一；配置带修订号 |
| `personal_agent_history` | agent_id、revision、snapshot | 每次创建、修改、归档和恢复追加快照 |
| `personal_topic_agents` | topic_id、agent_id、created_at | 一个会话只绑定一次，不提供中途换角色 API |
| `personal_handoffs` | topic_id、source_topic_id、source_agent_id、target_agent_id、brief、project_id | 只记录用户确认的交接文本和当时选择的项目 |
| `personal_memories` | scope、key、content、version、evidence | 沿用旧表；唯一约束仍为 `(scope,key)` |
| `personal_memory_decisions` | id、topic_id、fingerprint、payload、state、choice、result | 待选择信息跨刷新/重启保留；决定与写入同事务 |

初始化通过 `CREATE TABLE IF NOT EXISTS` 和 `INSERT OR IGNORE` 创建四个默认角色：`general`、`engineer`、`researcher`、`everyday`。已修改的角色不会被启动时的默认值覆盖。旧会话没有角色绑定时归入 `general`，旧 `global` 与项目范围记忆保持原值。没有批量改写或清空原用户数据。

昵称迁移先检查 PRAGMA table_info，再添加 nickname 列；已有内置角色分别补入小圆、小希、小知、小简，增加修订并保存快照，不重置自定义的名称、职责或性格。所有角色 INSERT 显式列出字段，避免增列后位置参数数量不一致。昵称最多 16 字符，身份仍取决于稳定的 agent_id。

归档是 `status=archived`，已有会话继续读取原角色和记忆；角色不再出现在新建选择器中。恢复后重新可选。通用角色承担旧数据兼容，不能归档。角色最多 50 个，单角色职责/性格/工作约定分别限制为 240/600/3000 字符。

`save_agent` 在 `BEGIN IMMEDIATE` 内检查 `expected_revision` 后写配置与历史，旧页面不能覆盖较新的修改。角色不允许硬删除，以免留下无法解释的会话和记忆。

`create_role_topic` 先验证角色、来源对话和输入长度，再创建聊天会话；随后在研究库事务中保存归属、交接及可选项目绑定，建立独立工作区，最后设置为活动会话。普通异常会清理新建记录。这跨越两个 SQLite 数据库和文件系统，不宣称是单个分布式原子事务；进程被强杀在创建中途可能留下空会话或空目录。

## 3. 三层记忆与冲突规则

| 工具/API 中的 scope | 实际存储范围 | 哪些对话能读取 |
|---|---|---|
| `global` | `global` | 所有角色 |
| `agent`，面板/底层默认 | `agent:<当前会话的角色 ID>` | 同一角色的全部会话 |
| `project` | 当前关联的 project_id | 明确关联同一项目的会话，允许不同角色 |

调用方不能传 `agent:someone_else` 指定其他角色。服务端根据 topic_id 求实际范围。读取、修改、停用和查历史都按当前可见范围检查。身份固定，因此另一浏览器切换当前会话不会改变正在运行请求的记忆归属。

记忆键先经过 NFKC 和 casefold。`resolve_memories` 为每个同名 key 选择优先级最高的记录：项目为 2，角色为 1，公共为 0；更新时间只在相同优先级时比较。因此“刚更新的公共偏好”不会误覆盖某个角色特意设置的不同偏好。本轮用户明确要求优先于旧记忆是模型指令约束，数据库中的三层冲突处理是确定性代码。

例如公共 `回答风格=简洁`，工程角色 `回答风格=说明设计取舍`，当前项目 `回答风格=只输出审查结论`。关联该项目时注入项目值；解除项目关联后恢复工程值；其他角色仍读取公共值。低优先级记录并未删除，记忆面板标注“被更具体范围的同名记忆覆盖”。

模型工具默认 scope=auto，category 取 profile / role / project / uncertain：用户基本信息、称呼和跨角色通用偏好可存公共；角色工作约定独享；项目约定写关联项目。服务端 `choose_scope` 优先识别明确私密要求；敏感信息、不确定的类别或没有项目却请求项目记忆时生成选择卡。模型也可显式 scope=ask。判断语义仍有模型误判边界，不能宣称完美自动分类。

`user_sources` 从当前对话聊天库取最近 12 条 role=user 原始消息，每条至多 4000 字符，并以当前请求消息 ID 为上界；模型实际消费插话后才补入新的原话。排除 trusted_user=false 的后台交接和按钮生成指令。`trusted_evidence` 要求 evidence 是这些原文的连续子串，保存依据包含来源消息 ID。因此“我叫刘小雨”之后下一轮说“这种记忆一直记住”能引用前一轮事实，助手、工具、别的角色历史与尚未消费的消息不能冒充依据。

`propose_memory` 对 request_id 与内容做指纹去重，保存内容、来源、角色/项目范围快照及各范围当前版本。卡片没有超时自动确认。`resolve_memory` 在 BEGIN IMMEDIATE 内检查来源对话、选择和版本，再调用 `_put_memory` 写入内容与历史，并存入选择结果。重复同一选择返回原结果；冲突选择、过时版本或项目关联变化返回错误。每个对话最多 12 个未决卡片。

面板“复制到公共”仍需再次保存；复制后两条记录独立修订，原角色记录不自动变成公共引用。不会批量公开已有角色私有记忆。

## 4. 配置快照与实时记忆

每次用户请求开始时读取 `role_agent`，整个模型/工具循环都使用这一份角色配置。中途编辑性格或工作约定不会让同一请求突然改变身份；下一条新消息读取新修订。最终回复（含取消回复）的消息 args 记录 `agent_id` 和 `agent_revision`，可以与配置历史对照。

与配置不同，记忆在每次真正的模型调用前重新读取。`refresh_context` 替换旧 MARKER 块，并重新注入：

- 固定的角色 ID、名称、职责、性格、约定和配置版本。
- 去冲突后的记忆，最多 12 条，所选记忆的 JSON 合计不超过 3600 字符。
- 当前项目、最近 3 个研究状态、最近 8 个工具归档索引。
- 用户确认的交接说明及来源元数据。

`effective_memory_ids` 表示去冲突后的有效记录；`memories` 是本轮实际选中的有限子集，两者不可混为一谈。超出注入上限的记录仍可用 `personal_memory(get)` 按需查询。角色字段、项目和交接说明有各自的输入上限，但不包含在 3600 字符记忆额度中；最终仍计入原有聊天请求预算。

“当前上下文”展示下一条消息的状态预览，不声称展示聊天全文、全部工具定义或基础所有系统提示。调试 API 中的模型请求快照另外包含实际发送的角色配置与记忆。

## 5. 为什么还要处理旧记忆链路

基础存在碎片/故事自动召回、历史对话向量召回和全局反思。只给个人记忆新增 role 字段，不能自动约束这些独立入口。

本轮在故事、碎片、保底召回与相关对话注入前，按来源 topic_id 的角色过滤；无来源条目不会作为角色记忆自动注入。模型的 `list_topics` 只列同角色对话；`read_topic_messages/read_history_before/get_topic_tree/recall_by_topic/expand_compressed/organize_context` 的跨角色目标在执行前被拒绝。`crystal_recall` 的浏览、直接命中和关联扩展同样过滤角色化的自传/消息记录，文件资料库仍作为共享文件资源。个人界面的侧栏仍可由用户查看所有角色的会话。

`remember/remember_knowledge/edit_memory/forget/reinforce/trace_memory/build_self_narrative/reflection_loop/reflect/check_memory_gaps` 等无角色范围的旧模型记忆工具，从角色聊天的常驻定义中过滤，并在注册表执行入口再次拦截。折叠工具最终仍经过同一执行入口，不能通过 `execute_advanced_tool` 绕过。聊天结束时不再自动触发会混合所有角色的全局叙事整理。

旧互动基调也按角色存到 `interaction_tone:<agent_id>`，只有通用角色继续读原 `interaction_tone`，避免一个角色的说话风格污染另一角色。

这些是单用户应用中的上下文与业务接口隔离，不是操作系统沙箱或多租户安全边界。用户仍有全局管理界面，通用文件、Shell、MCP 和旧维护 API 也不是按角色隔离的容器。已有历史全局维护结果不提供追溯拆分保证。

## 6. 显式交接

输入为 `agent_id/source_topic_id/handoff_brief/share_project`。前端表单要求用户写明交接说明（最多 6000 字符）；默认不关联来源项目，只有勾选才共享该项目。

新会话继承所选目标角色的独享记忆与公共记忆，并读取交接说明。勾选项目时还读取项目目标、进度、项目记忆和已关联研究记录。不会复制来源角色的独享记忆、完整聊天历史、工作区或 DAG；新会话创建自己的工作区。`source_topic_id` 保留来源，用户可从上下文面板返回原对话。

这个按钮用于人工接力并切换到新对话。另一条入口是“后台协作”与模型 delegate_task 工具：用户确认后创建子对话而不切走主对话，子助手可以并行执行和转交问题。当前只支持一层主/子关系，不支持子助手再次派工；不会形成递归协作树。

## 7. 每个新增控件的核心逻辑

| 控件 | 前端调用 | 后端或状态结果 |
|---|---|---|
| 新建按钮 / 无会话时首次发送 | `newTopic → chooseForNewTopic` | 先选角色，确认后才 POST `/api/topic/new`；取消保持旧会话和草稿 |
| 角色卡片 | 单选表单 `name=agent` | 只改变待创建对话的角色；不会修改当前会话 |
| 开始对话 | picker submit | 返回 agent_id，创建会话和归属；侧栏显示角色名 |
| 我的角色 / 管理与自定义角色 | `openManager` | GET `/api/personal/agents?include_archived=1` |
| 创建 / 保存角色 | profile form submit | POST `/api/personal/agents` → `save_agent`；编辑带 expected_revision |
| 编辑 | `[data-ag-edit]` | 回填配置表单，记录角色 ID 与修订号 |
| 角色修订记录 | `[data-ag-history]` | GET `/api/personal/agents/history?id=...` |
| 归档 / 恢复 | `[data-ag-archive]` | 带旧修订提交新 status；保留已有会话与记忆 |
| 新建角色 | `#agent-reset` | 清除编辑目标，打开空表单 |
| 交给其他角色 | `newTopic({handoffFrom})` | 查询来源状态，打开角色与交接说明表单 |
| 同时关联项目 | `#agent-share-project` | 控制 share_project；创建时事务内绑定来源当时的项目 |
| 确认交接并新建对话 | picker submit | `create_role_topic → bind_agent`；输入框预填继续提示，用户发送后才调用模型 |
| 记忆范围筛选 | `#pa-memory-filter` | 本地筛选可见记录，不从其他角色读取 |
| 复制到公共 | `[data-pa-share]` | 回填 global 表单；再次保存才写入并追加版本 |
| 保存记忆 | `#pa-memory-form` | 默认 agent；新增带 expected_version=0，编辑带当前版本 |
| 当前上下文 | `openContext` | 读取 state.context_preview，显示角色、有效记忆及覆盖关系 |
| 回到来源对话 | `#pa-handoff-source` | `switchTopic(source_topic_id)`；不复制来源聊天 |
| 关闭 / Escape | 原生 dialog.close | 不保存表单；选择器 resolve(null) 后不创建空对话 |

## 8. 验证与面试追问

`tests/test_agents.py` 验证迁移兼容、同角色跨会话持久化、不同角色的查询/历史/删除隔离、三层优先级、并发配置冲突、归档恢复、固定身份、交接范围、旧召回过滤、互动基调和折叠工具防绕过。

`scripts/smoke_agents.py` 在临时应用副本中启动真实 HTTP 服务和 Edge。默认替换模型以捕获实际发送的完整系统提示；`--live` 使用本地配置的模型，其他测试数据仍位于临时目录。测试记录在 `artifacts/local/agents-{fixture,live}.json`，不写入用户日常对话。

值得讨论的问题：为何角色与会话分开？为什么身份固定而配置可修订？项目共享为何必须明确关联？同键优先级为何不能只按最新时间？配置快照和实时记忆为何使用不同刷新时机？为什么仅过滤前端列表不能保证记忆隔离？将人工交接升级成异步委派时，如何设计任务队列、幂等结果投递和取消传播？
