# 14 · 后台角色协作、消息时序与恢复

[目录](README.md) · [角色与分层记忆](13-roles-and-handoff.md)

实现日期：2026-10-09。主助手为 `general`，子助手使用普通的独立角色会话与现有 DeepSeek 工具循环。主对话等待用户确认时只保存提议，不占用后台工作线程；确认后子任务独立运行，主助手可以继续处理其他消息。研究工作台仍是可调用模块，不等同于学术研究员角色。

界面更新：2026-10-11。任务终态与任务卡展示分开管理，结束后可手动收起并从任务记录恢复，详见第 7 节。

## 1. 模块和核心入口

| 文件 | 核心函数/对象 | 负责什么 |
|---|---|---|
| `personal/delegation.py` | `DelegationService.offer/decide/cancel` | 保存提议、确认入队、取消与归属校验 |
| 同上 | `tick/_run/_finish` | 两个工作线程的队列、先注册子对话再执行、状态终结 |
| 同上 | `recover/deliver` | 重启恢复、同库事务结果通知 |
| `server.py` | `create_server` 中的 `create_child/run_child/cancel_child` | 将后台任务接到原 Handler 聊天循环 |
| 同上 | `_handle_chat/_run_chat/_chat_json` | 请求去重、回合所有权、收尾准入、结果落库 |
| `tools/delegation_tools.py` | `delegate_task` | 模型只能提议、查询、取消，不能伪造用户点击启动 |
| `personal/api.py` | `handle` | 页面协作、范围选择和提问转交接口 |
| `public/collaboration.js` | `refresh/continueHere` 与事件委托 | 持久化任务卡、范围选择卡、问题回答和查看子对话 |
| `public/index.html` | `sameChatView` 与发送/轮询/加载函数 | topic_id + switchSeq 拒绝迟到回调 |

## 2. 状态机

```mermaid
stateDiagram-v2
    [*] --> offered: 主助手建议或用户创建卡片
    offered --> local: 当前对话继续
    offered --> declined: 暂不处理
    offered --> queued: 用户确认交接
    offered --> cancelled: 取消
    queued --> preparing: 调度器取得执行权
    queued --> cancelled: 排队时取消
    preparing --> running: 子对话ID入库
    preparing --> cancelling: 创建期间取消
    running --> cancelling: 运行中取消
    cancelling --> cancelled: 工具循环退出
    running --> succeeded: 正常返回结果
    running --> partial: 本轮预算耗尽
    running --> failed: 模型或工具循环异常
    running --> interrupted: 重启且没有成功回执
    preparing --> interrupted: 创建过程重启
```

终态结果先保存在任务行，再尝试投递；投递不启动新的主模型请求。用户会看到明确标注的“伙伴回报”，后续主对话历史可以引用它。`succeeded` 表示子循环正常返回，不保证结果在语义上绝对正确；模型验证结果仍需审阅。`partial` 不冒充全部完成。

## 3. 身份和共享边界

`agent_delegations` 保存 id、parent_topic_id、child_topic_id、target_agent_id、target_label、title、brief、share_project、project_id、state、fingerprint、result、error、delivered_message_id 和时间戳。

- 主对话 ID 在提议时确定；子对话 ID 在调用模型前入库；前端当前选中哪个对话不参与归属计算。
- 只有 general 能发起提议；目标不能为 general。已作为子对话的会话不能继续派工，避免循环和无限嵌套。
- 子助手使用自己的角色记忆和公共记忆。只接收用户审阅的 brief，默认不共享项目；勾选时共享明确的项目状态和项目记忆。
- 不自动复制主对话私有记忆、整段历史、工作区或 DAG。文件要交接时需在说明里给出明确路径；子对话默认独立工作区。角色隔离不是 OS 权限沙箱。
- 项目 ID 在提议时快照，确认及实际创建前再次检查。子对话创建使用 `create_role_topic(..., activate=False)`；后台 `_run_chat` 也不写全局活动话题。

## 4. 三个重要的时序保证

**确认与执行分开。** `offer` 保存 offered 并返回，模型没有“立即启动”的 action。用户 POST decide 后，BEGIN IMMEDIATE 把 offered 改成 queued；重复确认返回现状，互斥选择报错。每个主对话最多 8 个待确认/执行任务，全局最多 16 个排队/执行任务。调度器每约 0.5 秒检查，最多同时运行 2 个；不把大量任务提前塞进线程池的隐形队列。

**先登记再执行。** 调度器把 queued 改为 preparing，建立角色会话、交接和工作区，将 child_topic_id 与 running 持久化，再调用原聊天循环。子请求 ID 固定为 `delegate:<task_id>`，沿用 ChatRequests 防重复。创建期间取消会在首个模型调用前拦住；若取消正好发生在注册运行事件之前，运行时注册后还会复查 cancelling。

**最终回复与新请求分界。** 原循环在准备最终退出时，在 `_cancel_lock` 内再取一次插话。已有插话则继续模型循环；没有插话则创建 `_closing_turns[tid]` 事件。此后新消息等待事件，等最终回复和回执落库后开始下一轮。`_handle_chat.finally` 只释放自己拥有的循环，唤醒等待者，清理线程上下文。这样收尾期间的新消息不会落入一个已经不会再消费的插话队列。

如果用户在后台工作线程取得执行权前进入子对话并发送消息，内部子任务等待该回合的 `_turn_finished` 事件，再独立运行；不能把后台任务当成一次普通插话后立即误报失败。

## 5. 结果回报为何不会串话或重复

`_finish` 先持久保存终态、结果和错误。若已 cancelling，以 cancelled 结束；若已经终态，不再让迟到的成功覆盖它。

`deliver` 查找终态且 delivered_message_id 为空的行，对每个来源对话执行：

1. 获取与聊天准入共用的 `_cancel_lock`；若该对话还有活动循环则跳过，稍后重试。
2. 开启 chat.db 的 BEGIN IMMEDIATE，再检查投递标记和来源对话是否存在。
3. 插入带 `event=delegation_result`、delegation_id、child_topic_id 的 AI 消息，同时更新话题摘要。
4. 在同一事务写 delivered_message_id 并提交。

消息插入和标记写入任一步失败都会回滚；重新投递只产生一条消息。并发调度尝试通过数据库事务复检标记。主对话删除时记 -1 表示不再投递，绝不改发给当前活动话题。单次回报正文最多 12000 字符，任务结果保留最多 50000 字符；原完整最终回复在子对话中。

这里保证的是本地数据库通知的幂等，不是外部文件、Shell 或网络副作用的 exactly-once。

## 6. 取消、故障、重启

| 窗口 | 恢复/取消行为 |
|---|---|
| offered/queued 取消 | 直接 cancelled，不调用子模型 |
| preparing/running 取消 | 写 cancelling 并设置子会话 cancel event；等待循环协作退出 |
| queued 时重启 | 保留队列，启动后继续调度 |
| running/preparing 时重启 | 若固定请求 ID 已有成功回执，则恢复结果；否则 interrupted，不自动重跑可能有副作用的操作 |
| cancelling 时重启 | 结束为 cancelled |
| 结果落库后、通知提交前崩溃 | 启动后投递未送达通知 |
| 通知事务内部失败 | 消息和标记一并回滚，下次再投递 |
| 通知已提交后崩溃 | 标记已存在，不再重复发送 |
| 来源/子对话被删除 | 调度器请求取消进行中的工作；来源已删则丢弃回报目标 |

取消不能撤销已发生的文件操作，也不能精确强杀任意正在执行的外部工具；工具/模型响应边界后才一定停止。用户可以打开 interrupted/partial 的子对话检查进度，再主动继续。该继续是普通新回合，当前版本不会自动把同一任务行重新标成 running，也不会递归生成新的回报；需要新的后台执行时重新发起任务卡。

研究库的角色绑定、聊天库的子会话和工作区跨两个数据库及文件系统。创建中途进程崩溃可能遗留空会话或目录，不能宣称这是分布式原子事务；不会把这种不完整创建自动当成已完成任务。

## 7. 按钮到核心代码

| 控件 | 请求与代码 | 核心行为 |
|---|---|---|
| 后台协作 | `collaboration.js` 打开任务记录与创建表单 → POST delegation/offer | 所有角色可回看当前对话任务，只有主助手显示派工表单；创建仍仅生成待审阅卡 |
| 审阅或修改交接说明 | 卡片 details / textarea | 只修改当前卡草稿；轮询不会覆盖正在编辑的内容 |
| 共享当前项目 | data-share | 默认不选；确认与子任务创建前检查同一项目 ID |
| 当前对话继续 | POST delegation/decide(choice=here) → `continueHere` → POST /api/chat | 后端从已确认任务生成指令，固定请求 ID `local:<task_id>`；明确禁止把生成指令当个人事实 |
| 交给伙伴 | POST delegation/decide(choice=delegate) | offered→queued；不会切换主界面 |
| 暂不处理 | decide(choice=dismiss) | offered→declined，不执行 |
| 查看伙伴对话/文件 | `loadTopics → switchTopic(child_topic_id)` | 打开对应子话题，沿用原文件浏览器 |
| 回到主对话 | `switchTopic(parent_topic_id)` | 回固定来源，不取全局活动值 |
| 取消任务 | POST delegation/cancel | 队列取消或向实际运行子会话传播取消事件 |
| 收起任务卡 | `setDismissed → renderSnapshot` | 仅对 succeeded/partial/failed/cancelled/interrupted 生效，记录展示偏好，不修改执行状态 |
| 任务记录 → 重新显示任务卡 | `renderHistory → setDismissed(hidden=false)` | 恢复顶部卡片，仍可打开对应伙伴对话或文件 |
| 回答伙伴的选项/自由输入 | POST delegation/answer | 验证任务归属、当前 question_id，再 `submit_answer`；回答只能接收一次 |
| 公共/仅这位伙伴/当前项目/暂不保存 | POST memory/resolve | 在研究库同一事务完成选择与记忆写入；详见第 13 章 |

GET collaboration 每约 1.5 秒提供当前来源/子会话相关状态和问题，不反复下载完整报告。卡片按 id 和状态签名更新，避免轮询清空未提交的交接说明。切换话题使用 generation 拒绝旧响应。

完成卡此前长期停留的原因：GET 返回任务终态后，前端只过滤 `declined`，每轮都继续渲染 `succeeded`，且没有“用户已查看”的展示状态。现在 `lab:collaboration-dismissals:v1` 在当前浏览器的 localStorage 中记录 `[topic_id, task_id] → terminal_state`。筛选先排除已收起项，再截取顶部最多 10 张卡，因此轮询或刷新不会把同一终态卡片重新插入；任务状态改变或出现待回答问题时不沿用旧隐藏标记。主、子对话的选择各自独立，同源标签页通过 `storage` 事件同步。其他设备保留自己的展示偏好。

收起采用用户点击，不按计时器自动藏掉刚完成的结果。确认提示在 5 秒后消失；进行中和待确认任务没有收起按钮。`setDismissed` 不调用任务取消、状态更新或删除接口，也不改 `delivered_message_id`，所以待投递的伙伴回报继续由后端正常送达。浏览器无法保存设置时明确提示“刷新后可能恢复原样”。

“后台协作”的任务记录复用该接口当前返回的最多 30 条任务，不是无限历史分页。记录提供终态、收起状态、重新显示和原有子对话入口；完整文件与消息仍存于对应话题。打开记录和跳转时校验 topic_id + switchSeq，切换对话会关闭旧弹窗；轮询只更新记录区域，不覆盖正在填写的派工表单。恢复卡片不会重跑任务。

## 8. 前端串话修复

旧 bug 的两个触发窗口：发送方最后一次 `/api/topics` 返回后，无条件把 currentTopic 改成 sendTid；以及 working/recovery 轮询在 await 前检查了对话，但 await 后未复检。即使切换后不再产生新轮询，在途旧响应仍会回来。

现在 `sameChatView(tid,seq)` 同时匹配会话和切换代数。发送回调、文件查询、恢复轮询、工作状态轮询和消息加载在 await 之后再检查。代数还能识别 A→B→A，避免第一次 A 的旧 UI 对象更新第二次 A 的视图。过期 POST 回复以服务端持久记录为准；返回 A 时通过数据库消息 ID/请求 ID 对账。轮询只清理自己的句柄，发送侧 finally 总是释放计时器。

这与消息身份去重互补：身份去重合并同一条记录；视图归属检查保证记录根本不会进入错误对话。不能用“文本一样就删掉”掩盖串话。

最终回答还携带 final_answer（来自 reply_to）与伙伴通知 event 标记。`groupProcess` 尊重明确的最终消息，伙伴通知也是折叠边界，避免连续到达的主回复/多个子结果被当成工具过程隐藏。按钮生成的内部执行指令通过 display_text 显示简洁的任务说明，完整提示与 trusted_user=false 留在后端。

消息缓存升级为 omp_cache_v3，页面启动时只清理旧 omp_cache_v2 消息缓存并从数据库重建，防止旧串话内容继续显示。主题、头像、草稿和数据库聊天记录不使用这个缓存键，不受清理影响。

## 9. 验证与适合讨论的取舍

`tests/test_collaboration.py` 覆盖跨轮依据、私密优先、敏感选择、并发确认、版本冲突、来源隔离、取消创建窗口、父回合忙时延迟、重复投递、通知事务回滚、重启中断与回执恢复、预算 partial、并发上限、昵称旧表迁移。

`scripts/smoke_collaboration.py` 使用隔离数据库、真实 HTTP 和 Edge；显式延迟 POST、最终话题刷新、working 返回，验证切换后没有旧消息和幽灵气泡。门闩暂停父/子任务，验证结果在主回合之后出现。另在最终回执提交处暂停，验证新请求会获得自己的下一轮回答。`--live` 验证真实 DeepSeek 的公共记忆、提议派工、主/子并行和结果回报，不作为模型效果基准。

`scripts/smoke_companion_ui.py` 还通过真实本地协作接口与固定模型响应验证：待确认任务不能收起；任务完成后可收起；刷新与主/子对话往返后保留选择；任务记录可以重新显示卡片和打开伙伴结果；任务的 succeeded 状态及 child_topic_id 保持不变。

面试可讨论：为何结果通知不自动启动新主模型回合？为何用同库事务而不是内存“已通知集合”？为什么崩溃时不重试所有 running 任务？子任务后台运行和递归多 Agent 编排有何区别？只用 topic_id 为什么不足以保护 A→B→A 的前端时序？语义自动分类和确定性的隐私/来源检查各负责什么？
