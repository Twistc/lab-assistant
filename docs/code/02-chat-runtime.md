# 02 · 个人助手请求与工具循环

[目录](README.md) · [上一章](01-architecture.md) · [下一章](03-personal-state.md)

## 1. 一次发送的完整调用链

阶段切换只解释当前真实用户消息，支持带任务宾语的明确指令，并排除引用、问句、条件和否定。`execution_phase` 事件记录前后状态。`capabilities.lookup_definition` 统一发现诊断，`planning_only` 表示工具存在但暂受阶段限制；`list_tools` 使用最近实际发送的 schema 列直接工具，避免全局注册表与请求能力混淆。停止收尾传入真实停止码和最后一次限制，详见 [本轮复盘](../PHASE-TRANSITION-2026-10-17.md)。

```mermaid
sequenceDiagram
    participant U as 浏览器
    participant H as Handler
    participant R as ChatRequests
    participant M as 模型
    participant T as 工具注册表
    participant D as Database
    U->>U: toggleSend → doSend → _doSendInner
    U->>H: POST /api/chat + request_id
    H->>R: claim(topic_id, request_id, payload)
    alt 同一请求已经完成
        R-->>H: 原始回执 + replayed
    else 新请求
        H->>D: 保存用户消息
        loop 本轮模型与工具交互
            H->>H: 聚焦 / 历史 / 个人状态 / 预算
            H->>M: chat_stream_cached
            M-->>H: thinking_delta / text_delta / tool_call / done
            opt 有工具调用
                H->>T: execute_tool(name, args)
                T-->>H: result 或 error
                H->>H: 归档长输出，追加 tool 消息
            end
        end
        H->>D: 保存最终 AI 消息
        H->>R: finish：保存完整回执
    end
    H-->>U: 最终 JSON
    U->>U: 按消息身份合并、渲染、保存页面缓存
```

浏览器另以约 500 ms 间隔读取 `/api/working?topic_id=...`，将思考、工具和阶段性正文放入实时过程泡。最终 JSON、轮询和刷新可能多次交付同一条消息，因此“显示去重”与“执行去重”需要分别实现。

## 2. 前端：发送与显示不是一个函数

| 函数 | 输入 / 状态 | 核心行为 |
|---|---|---|
| `toggleSend` | 当前 topic、`_sendingTopics` | 本会话正在发送则停止，否则发送 |
| `doSend` | 文本、附件、可选旧消息 | 每话题并发门控；切换按钮；finally 清理发送标记 |
| `_doSendInner` | 当前输入与稳定的 sendTid | 生成请求编号、先显示用户消息、发请求、处理回执与错误 |
| `makeLiveProc/applyWorkingData` | `/api/working` 数据 | 创建和更新过程泡 |
| `finalizeLiveProc` | 最终思考、工具过程 | 实时泡转成历史过程，或者移除空泡 |
| `_mapServerMsgs` | 数据库消息 | 统一 role、时间、附件、消息/请求 ID；思考正文按需加载 |
| `groupProcess` | 消息列表 | 把工具过程和中间叙述组织为过程块 |
| `ChatIdentity.dedupe` | POST 与轮询消息并集 | 以数据库 ID / request_id 合并重复交付 |
| `render` | 全局 messages | 生成气泡、头像、引用、附件、复制和重发入口 |

页面全局变量 `currentTopic`、`messages`、`workingPoll`、`recoverPoll`、`pendingAttachments` 是实际状态来源；不存在 React store。异步请求结束时必须确认 `currentTopic.id === sendTid`，否则结果已落库，等切回时加载。

`_renderSig` 用渲染签名减少重复重建 DOM；`_seenKey` 只控制动画。二者不能拿来判断“这是不是用户主动再问的一句话”。`ChatIdentity` 才负责交付身份。

## 3. 后端入口与幂等

`Handler.do_POST` 先尝试研究和个人 API，再进入 `/api/chat` 分支。

`_handle_chat` 检查文本、附件和请求编号，保证会话存在，调用 `ChatRequests.claim`。该方法对 `chat_requests` 执行 `BEGIN IMMEDIATE`：

| 已有状态 | 处理 |
|---|---|
| 没有相同 `(topic_id, request_id)` | 插入 running，占有执行权 |
| 相同编号、相同载荷、仍在执行 | HTTP 202 / processing |
| 相同编号、相同载荷、已经完成 | 返回保存的原始回执，加 `replayed=true` |
| 相同编号、不同文本或附件 | HTTP 409，避免一个编号表示两次不同操作 |

没有编号的旧客户端由服务器生成新编号。消息指纹包含文本和附件清单。`_chat_json` 先保存完整回执，再写 HTTP 响应；即使网络断开，重试也可以取得原来的 assistant_message_id。

服务重启把遗留 running 请求的账本 state 改为 failed，并保存 status=interrupted、HTTP 409 的回执，不重新执行其工具；外部文件写入等副作用不具备跨崩溃 exactly-once 保证。用户重新发起后仍须由 Agent 结合实际现场判断。

## 4. `_run_chat` 的六个阶段

1. **准备会话资源**：同步活动会话、创建任务目录和工作区，把附件名称映射到实际路径，记录图片信息。用户消息 args 保存附件和 request_id。
2. **判断已有循环**：用 `_cancel_lock` 检查该 topic 是否有循环。新编号的插话先落库，再放入 `_inject_queues`；当前循环在轮次边界读取。相同编号已经在入口处被拦截。
3. **组装模型上下文**：系统规则、领域书、基础记忆、任务信息、聚焦策略、历史对话；处理超长上下文与孤立 tool 消息。`_last_request_body` 保存最近请求的调试视图。
4. **进入预算与模型循环**：建立线程话题上下文；每轮重新读聚焦状态与个人状态；估算输入和工具 schema；`ChatBudget.begin` 扣预算；消费流式事件。
5. **执行工具或形成回答**：有 tool_call 则调用工具、记录轨迹、归档大输出，并追加协议消息；没有工具时形成最终回答。模型瞬态错误、截断和悬空行动承诺有各自的有限续跑路径。
6. **收尾**：保存最终 AI 消息及 reply_to；更新会话、成本与工作状态，清理取消/插话对象，返回包含消息身份和预算的 JSON。

不要把 `remaining = TURN_BUDGET` 与模型调用总预算混为一谈。`continue_task` 可以延长工具轮次，无法重置 `ChatBudget` 的 calls、tokens、started。

## 5. 模型适配层

`LLMConfig.from_config` 读取模型配置；`chat_stream` 处理网络协议和流事件；`_build_messages/_build_tools` 转换消息与工具 schema；Anthropic 使用独立转换函数。vision 分支涉及图片格式判断与能力配置。

上层看到统一事件：`thinking_delta`、`text_delta`、`tool_call`、`done`、`error`。`done.usage` 用于累计实际 token 和成本。研究的 `ModelClient.complete` 则使用非流式 JSON 请求，拥有独立的重试与预算策略。

`chat_stream_cached` 不等于所有对话都被本地缓存。代码区分后台分析任务与交互式聊天；供应商的前缀缓存又是另一个机制。解释 Token 或缓存效果时必须说明具体路径。

## 6. 工具为何能够被执行

服务启动时显式导入具体 `tools.xxx` 模块，模块中的 `@register_tool(...)` 装饰器把名称、schema 和 Python callable 放进 `_tools`。仅导入 `tools/__init__.py` 不会自动加载全部工具。`_get_enabled_tool_defs` 根据配置、常驻工具、折叠组及动态路由选出本轮模型能看到的 schema。

模型只返回工具名称和 JSON 参数。真正执行发生在 `execute_tool(name,args)`：先用 `tools.execution.resolve_call` 统一直接/网关参数，再检查公共模式、角色、请求授权、规划阶段和搜索限制，随后调用 `fn(**args)` 或 MCP。结果只有一层 result/error，来源观察和进展判断各执行一次。必填参数检查不是业务授权，也不能替代工具内部参数/路径检查。嵌套工具调用同一分发器，不能跳过请求约束。

`tools/meta_tools.py` 的 discover/execute_advanced_tool 用于折叠工具发现；`tools/tool_router.py` 是检索候选工具的辅助机制。注册数、启用数、本轮暴露数是三个不同数值。

`tools.capabilities.begin` 固定本次已授权内置工具目录，`sync_manifest` 在 `Turn.request_tools` 筛选后生成与实际 schema 一致的系统清单，收尾时改为空清单。分组发现只返回紧凑索引；已知名称用 `discover_tools(name=...)` 取得一个完整 schema，再通过网关执行。被场景裁剪的常驻工具仍可恢复，禁用工具不能借此恢复；发现结果不做业务归档拆页。连续第 7 次发现或相同查询第 3 次重复且没有成功操作时，主循环进入无工具收尾，以 `partial` 和明确停止原因返回。非法查询也计数，归档分页不算业务进展。故障及实测见 [工具发现循环复盘](../TOOL-DISCOVERY-2026-10-17.md)。

## 7. 取消、断网和历史加载

工具停止状态锁定在本次请求，后续同批工具不执行；除了发现循环，重复失败和没有新结果也会触发 `tool_execution_stalled`。正常新资料和归档新分页允许继续，修改文件后允许重新检查。规划状态独立保存在 `intelligence.db.execution_phases`，重启不解除，实际用户确认才开放执行。根因、边界和三阶段真实验证见 [执行编排设计审查](../ORCHESTRATION-AUDIT-2026-10-17.md)。

停止按钮调用 `/api/stop-thinking`，设置当前 topic 的 Event；循环检查 Event 后保存带“用户已停止”的回复。它是协作取消，不能保证立刻中断所有外部调用。

网络错误时前端先 `checkAgentActive`。仍在运行则 `recoverPendingReply` 接管轮询，完成后重新加载消息；请求完成但响应丢失时，重发可以复用 request_id。加载思考通过 `/api/message-thinking` 按消息 ID 拉取，避免历史响应携带数 MB 正文。

`loadMessages` 全量/分页加载；`loadNewMessages` 按 after_ts 增量并合并；后台同步检查服务端最新消息身份。连续“你好”问题正是旧代码错误地以文本代替请求身份，同时在显示与历史加载中删除相同答案。修复回归见 `tests/test_chat_requests.py`、`tests/chat_identity.test.js` 和 `scripts/smoke_chat_delivery.py`。

## 8. 断点建议

依次在 `_doSendInner` 发 fetch 前、`_handle_chat` 的 claim 后、`_run_chat` 模型调用前、`execute_tool`、最终 `db.add_message` 和 `ChatIdentity.dedupe` 观察同一个 topic_id/request_id。不要把真实 API key 或原始请求日志复制进排错文档。
