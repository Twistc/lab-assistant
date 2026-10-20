# 03 · 个人状态、上下文与预算

[目录](README.md) · [上一章](02-chat-runtime.md) · [下一章](04-research-runtime.md)

## 1. 模块结构

| 文件 | 核心对象 / 函数 | 责任与依赖 |
|---|---|---|
| `personal/store.py` | `PersonalStore` | 借用 research.Store 的连接，管理个人状态表 |
| `personal/agents.py` | `AgentStoreMixin` | 角色配置、修订、会话固定归属与显式交接，详见 [角色专章](13-roles-and-handoff.md) |
| `personal/api.py` | `handle` | 页面表单进入同一组业务方法，检查会话与 Origin |
| `tools/personal_tools.py` | `personal_memory/project_state/restore_tool_result` | 模型工具入口，必须具有明确线程会话上下文 |
| `personal/context.py` | `refresh_context/archive_result/restore_output` | 把持久化状态送进当前模型请求，保存长工具输出 |
| `personal/budget.py` | `ChatBudget` | 单次用户请求的调用次数、Token 与时间预算 |
| `personal/chat_requests.py` | `ChatRequests` | 同一次请求重投递的事务处理，详见聊天运行时 |
| `public/personal.js` | `openProject/openMemories/refresh` | 项目面板、记忆面板和研究状态卡 |

这部分没有向量数据库或模型训练。“记住”首先是明确地写入结构化数据库，然后在下一次调用模型前重新读取。

## 2. 偏好的写入、修订与范围

`put_memory(topic_id,key,content,kind,scope,evidence,expected_version)` 的处理顺序：

1. `clean` 检查类型、空值与长度；key 经 NFKC 标准化和 casefold，避免全半角或大小写生成多个键。
2. 默认 scope=agent 转成 `agent:<当前角色 ID>`；global 保持公共；project 转成当前 project_id。未关联项目不能写项目记忆，不接受任意其他角色 ID。
3. 开启 `BEGIN IMMEDIATE`，按 `(scope,key)` 读取旧记录。
4. 检查 expected_version；不一致则返回错误，避免旧表单覆盖刚保存的版本。
5. 复用已有 id，version+1，写 active 内容；同时把这次完整记录追加到 history。

`forget` 是停用操作：status 改为非 active 并保留修订，不是删除所有历史。`memories(topic_id)` 只读公共、当前角色及当前项目范围；`_owned_memory` 同样约束读取历史和停用。

通过聊天写入时，`personal_memory` 默认使用 `scope=auto`，先调用 `trusted_evidence` 校验本对话最近几轮真实用户原文，再调用 `choose_scope` 判定公共/角色/项目范围。底层 `put_memory` 的默认值仍是 agent，不能把底层存储默认值和模型路由默认值混为一谈。姓名与通用偏好可自动存公共；明确私密要求优先。拿不准时 `propose_memory` 保存范围选择卡，`resolve_memory` 在一个事务内检查归属与版本、保存记忆、结束选择。详见 [角色专章](13-roles-and-handoff.md)。

## 3. 项目检查点不是聊天全文

项目记录包含 `title/goal/phase/next_step/status/revision/updated_at`。`personal_topics` 把会话绑定到项目。

`save_project` 先合并允许修改的字段，检查新项目名称和目标，再检查调用方的 expected_revision；进入写事务后再次确认当前绑定和最新 revision。两次检查解决不同时间窗：第一次及时反馈，事务内检查防止读取后到写入前的并发变化。

保存项目还会保存历史快照。`attach(topic_id, project_id)` 改变会话关联；空 ID 解除关联。`project_state(action=create)` 不允许悄悄覆盖一个已经关联项目的目标，要求先新建会话或解除关联。

新对话能读取项目检查点，不自动继承原对话的全部消息、文件和任务图。若要继续操作原文件，应回到原对话或显式处理路径。

## 4. 个人助手每轮实际看到什么

`refresh_context` 每次模型调用前执行，而不是只在会话打开时执行：

```text
移除 system 里旧的【个人助手实时状态】块
  → 读公共/当前角色/当前项目记忆
  → 按 key 消除冲突：项目 > 角色 > 公共
  → 按更新顺序选取，最多 12 条 / 3600 字符
  → 加入本请求固定的角色配置、交接说明、当前项目、最近 3 个研究任务状态、最近 8 个归档索引
  → 加上省略数量，序列化为 JSON，附回 system
```

因此修改记忆后不用重新创建会话，下一模型调用就能看见新版本。每次替换旧块也防止一个长期会话不断累积相同状态。聚焦策略重组 system 之后仍要再次刷新，否则个人状态可能被重组覆盖。

研究索引只含任务身份、问题、status、stale，不自动塞入全文报告。模型需要通过 `research_task(status, task_id)` 读取报告；这避免旧报告长期占上下文，也保留版本和过期标记。

## 5. 工具结果如何归档和恢复

个人聊天：`archive_result` 对超过 4000 字符的工具结果先调用 `Store.save_output`，task_id 使用 `chat:<topic_id>`。返回给模型的是 `archived_result`、工具名、总字符数、前 1100 字符预览和恢复说明。

`restore_tool_result` 通过 `ToolHistory.restore` 每页读 2400 字符，返回 next_offset。`Store.read_output` 同时匹配归档 ID 和 task_id，禁止把别的会话归档读回来。恢复工具本身不会再次触发个人聊天归档，避免“恢复后又归档”的循环。

研究也使用 `lab_outputs`，但 task_id 是实际研究任务 ID，默认恢复页为 8000 字符，压缩策略保留近期工具结果。共享的是持久化格式和恢复机制，不是完全相同的上下文策略。

## 6. 请求预算如何真正生效

`ChatBudget` 构造时读 `personal_config.json` 并对数值钳位；代码缺省为 60 次调用、200000 Token、900 秒。本机在 2026-10-17 将配置提高为 120 次、600000 Token、1800 秒，并通过设置接口将初始工具轮次提高为 120。新的请求读取新配置，已经构造的预算对象不随文件修改而重置，见 [本地预算调整](../BUDGET-2026-10-17.md)。

- `reason(next_input)` 检查时间、调用次数及下一次输入余量。
- `begin(next_input,max_output)` 在网络请求前增加调用数和估算输入量，返回本次允许的输出上限。
- `record` 对本次调用用有效的实际 usage 结算，返还输入高估或补足低估，再增加输出。没有 usage 的失败调用保留预扣；后续重试只结算自身，不能退还之前的失败预算。缺失字段不能当作零用量。
- `should_finalize` 在已经执行过调用、且只剩最后一次调用或接近 Token/时间边界时进入收尾。收尾请求不暴露工具，最多输出 2048 Token；仍受同一个 reason/begin 账本约束，不额外扩容。
- `hint` 提醒先交付成果，避免为了更新草稿或锚点再次消耗工具轮。不能再发起模型调用时，由 `TurnOutcome` 生成明确的暂停说明和已有文件链接，详见 [本地执行与成果交付](16-turn-completion.md)。

时间在调用边界检查，因此正在执行的工具或网络请求可能越过精确截止秒数。完整 usage 的成功调用按实结算；缺少 usage 的部分使用估算，因此 `charged_tokens` 仍不能直接当 API 账单。预算计数继续使用本次预扣与本次实际用量的差额结算；提高本机预算属于独立的运行配置调整。

## 7. 线程上下文为何必要

`tools/task_context.py` 保存当前线程的 topic_id、request_id、本轮用户文本和最近已消费的真实用户消息快照。快照从聊天库按角色为 user 的原始记录构建；后台交接和“当前继续”生成的指令标记 trusted_user=false。HTTP 与后台子任务是多线程的，不能依赖“最后活动会话”全局值判断归属。

新增个人工具使用 `has_explicit_context/require_topic` 拒绝无绑定调用。正常请求收尾清理线程上下文，防止线程复用时串用旧身份。基础工具仍有兼容读取路径，不能把整个应用描述成已具备严格多租户隔离。

## 8. 推荐的代码验证

用同一个 key 先全局保存“详细回答”，再在项目保存“先给结论”：观察数据库同时有两条范围不同的记录，但 refresh_context 只注入项目版本。把两个旧表单同时打开后依次保存：第二个带旧 expected_version 的写入应失败。换新对话关联同一项目，再观察 phase/next_step 和研究列表如何复现。

这些行为由 `tests/test_personal.py` 覆盖；完整源码节选见第 9 章。
