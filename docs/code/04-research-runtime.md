# 04 · 研究执行、检索与证据

[目录](README.md) · [上一章](03-personal-state.md) · [下一章](05-modules.md)

## 1. 每个文件的框架

| 文件 | 核心对象 | 输入 → 输出 |
|---|---|---|
| `api.py` | `handle` | 页面请求 → 校验、导入、服务调用、JSON |
| `settings.py` | `LIMITS/save_settings` | 全量字段校验 → 共享配置锁 → 暂存替换及异常回滚 |
| `store.py` | `Store` | 原始资料 / 任务 → SQLite 版本、记忆、事件、结果 |
| `engine.py` | `ResearchService` | start/resume/cancel → 线程池中的任务 |
| `engine.py` | `ResearchEngine` | task_id → 规划、节点、审阅、报告 |
| `model.py` | `Budget/ModelClient` | messages、tools、预算 → 模型 message |
| `context.py` | `ToolHistory` | 工具返回和旧消息 → 可恢复的有限上下文 |
| `evidence.py` | `locate_quote/verify_claims/render_report` | findings → 带校验结果的 claims → Markdown |
| `legacy.py` | `task_callback` | 原 run_task 的模型回调 → 有限工具交互 |
| `evaluate.py` | 固定样本与实验运行器 | 四策略 / 实验参数 → 可复查 JSON 指标 |

## 2. 从开始按钮到后台任务

```mermaid
flowchart TD
    Click[run-button] --> API[POST /api/research/tasks]
    API --> Start[ResearchService.start]
    Start --> Create[Store.create_task]
    Create --> Resume[ResearchService.resume]
    Resume --> Pool[ThreadPoolExecutor]
    Pool --> Run[ResearchEngine.run]
    Run --> Plan[_plan]
    Plan --> Node[_node / 可执行节点]
    Node --> Review[verify_claims]
    Review -->|失败且有返工预算| Node
    Review --> Finish[Store.finish_task]
    Finish --> UI[task/events 轮询刷新页面]
```

`ResearchService.active` 在 Lock 内登记 task_id→Event，保证一个任务不会同时提交两份执行。线程池最多 2 个 worker，active 总数限制为 6，包含运行和排队。`start` 先保存任务，提交失败则明确写 failed。队列在内存，节点和结果在 SQLite。

`active` 中存在一个任务不代表它还没有提交终态。worker 完成落库到退出线程池之间有时间窗口，因此取消通过 `Store.request_cancel` 在事务内做条件更新，只将 queued/running/cancelling 置为 cancelling。完成先提交时返回已完成，不把它改回处理中。执行入口先检查取消事件，排队取消不开始模型工作；设置读取等发生在引擎循环之前的异常由 worker 的 `fail_active_task` 收口，避免留下无人处理的活动态。竞态复现和队列取消见 `tests/test_research_api.py`。

同一 DAG 的可执行节点按顺序执行：代码取 `runnable[0]`。多任务并发不等于单任务的各个分支并行。

## 3. 资料入库：不能只存一份当前正文

`Store.upsert_source` 用 SHA-256 判断正文是否变化；名称或 origin 改变但正文相同时不增加正文版本。正文变化时同一个写事务中完成：

1. 新版本号递增，更新 `lab_sources` 当前指针。
2. 向 `lab_versions` 追加不可变的完整正文。
3. 旧 `lab_memory` 标 stale，重新切片并保存精确字符起止位置。
4. 调用 `_invalidate`，把关联任务与依赖该来源的证据标为过期。

分片复用 `memory.file_slicer.slice_content`。由于基础切片可能裁掉边界空白，入库时重新在原文定位 piece.content，保证 `content[start:end]` 确实是该片段。索引是 Python 字符位置，左闭右开；PDF 指向提取的文本，不是页内坐标。

`ensure_summaries` 按需把相邻最多 4 个节点合成父节点。叶片概述取前三句/段并截断，父概述拼接再截断。这里没有训练向量模型、语义聚类或 LLM 摘要树。

## 4. 检索算法与四个策略

`terms` 把英文/数字标识符按词提取，连续中文拆成双字词；`retrieve` 对任务选择范围内的 active 当前版本叶片构造词频。

BM25 实现使用 k1=1.2、b=0.75：词频分子系数 2.2，长度归一化为 `0.25 + 0.75 * length/average`，再乘带平滑的 IDF。名称也参与检索。每次查询在 Python 中扫描候选叶片，并没有预建大型倒排索引。

| mode | 初始材料 | 节点后续可用工具 |
|---|---|---|
| adaptive | BM25 排名前几片的概述及 memory_id | search_memory、read_memory、restore_result |
| rag | 同一排序的原文，在字符预算内装入 | restore_result |
| window | 按资料更新时间、片段顺序倒序装原文 | restore_result |
| summary | 按顺序装叶片概述 | restore_result |

默认 BM25 取 6 片；summary/window 主要受字符预算约束。评分为零时仍可能选到排名靠前片段，不等于有强相关证据。adaptive 通过 read_memory 回到原文，是否正确选择继续展开仍依赖模型。

## 5. 规划与节点循环

`_plan` 要求模型给 1–3 步 JSON；依赖只能引用此前步骤，落库后最后才设置 root_node_id。若上次只写了一部分节点就崩溃，没有 root 标记，恢复时重建计划，避免半份计划被误认为完整。

`_node` 的初始消息包含总问题、当前子问题、直接前置节点结果、检索材料及返工反馈。最多执行 5 轮：

```text
ToolHistory.prepare
  → ModelClient.complete
  → 有工具调用：校验当前策略是否允许 → 执行 → track_sources → 保存输出
  → 无工具调用：解析 findings/uncertainties → 结构检查 → 记录引用依赖 → 节点 done
```

每节点最多 4 条 findings。空结果必须说明资料不足，不能用空数组伪装成功。工具失败写成 error 反馈给模型，模型可在剩余轮次内修正；超出轮次返回 BudgetExceeded。

节点 done 表示结构化产物可供后续步骤使用，还不表示最终证据审核全部通过。

## 6. 归档与压缩的不变量

`ToolHistory.append` 先完整持久化工具结果，再把带 `_output_ref` 的 tool 消息加入历史。`compact` 默认保留最近 3 条工具返回；较早的大结果替换为 ref、240 字符预览和恢复说明。

超出 context_chars 时，`prepare` 找完整 assistant/tool 交互组的边界，最多做 2 次模型总结，保留原始 system 和用户任务。内部 `_output_ref/_offloaded` 字段在送往模型前删除。仍超出软阈值的 1.5 倍就停止，不能无限压缩。

重要不变量：assistant.tool_calls 与 tool_call_id 返回仍配对；归档全文可恢复；恢复按任务归属校验；总结调用也占同一个 Budget。字符阈值不是精确 tokenizer 上限。

## 7. 引用存在与结论正确是两层检查

`locate_quote` 先原样查找引用；找不到时允许忽略空白，随后映射回原文字符位置。至少 4 字符；引用不存在即失败。

`verify_claims` 要求引用属于所选资料当前版本的叶片，不能直接引用摘要父节点；通过后生成 `source_id/version/memory_id/start/end/quote`。有任何引用错误的论点不会靠模型投票提升为 supported。

语义审核将论点、精确引用和两侧各最多 300 字符原文发给同一个模型，获得 supported / contradicted / insufficient。特别限制“没有检索到”不能推断“整个文档没有”。模型仍可能共同犯错，因此这不是独立事实真值裁判。

`render_report` 把 supported 放入主结论；其他论点与 uncertainties 放到待确认区域。`run` 根据结果决定 done 或 partial，并保存指标与事件。

## 8. 资料变化后如何少做重复工作

`track_sources` 记录每个节点实际接触的来源与版本，包括初始检索、工具读取和最终引用。

`_resume_nodes` 从 `changed_nodes` 得到版本变化节点，反复加入依赖这些节点的后继，直到闭包不再扩大；清掉这些节点的 result 和来源依赖，置 pending。running/failed/blocked 的未完成节点也恢复执行。任务 stale 但追踪不到具体变化时保守重跑全部节点。

例：A 读取资料甲，B 依赖 A，C 独立读取资料乙。只修改甲时重跑 A、B，保留 C。如果 C 也在初始检索看过甲，它同样受影响——粒度是来源级，不是逐句最小重算。

审阅失败后的有限返工也采用后继闭包，附具体反馈再执行，避免下游继续依赖被判为错误的旧结果。

## 9. 最后提交为什么还检查一次版本

运行开始时记下 `versions`；资料可能在模型工作时被修改。`Store.finish_task` 在 `BEGIN IMMEDIATE` 中再次读取当前版本，发现不一致就保留 stale，并将原本 done 降为 partial，同时标记过期 claims。

它防止“执行期间资料已变化，但最后保存时把 stale 清零”。它不代表整个研究持有一个长数据库快照，也不阻止用户边研究边改资料。

## 10. 预算、重试、重启

`ModelClient.complete` 每次请求都读取模型配置，构造 `/chat/completions` 非流式请求。研究只接受 OpenAI 兼容协议，DeepSeek 显式关闭 thinking；HTTP 429/部分 5xx 与连接错误最多重试一次，鉴权错误不重试。重试计入预算，错误提示不直接回显响应中的敏感内容。

`Budget` 覆盖规划、节点、总结、审阅和返工；默认 12 次模型调用、60000 Token、600 秒。每次 resume 新建一次预算，metrics 同时累计历次调用与本次用量。

取消 Event 在模型前后和工具边界检查；收到取消后的模型响应不提交为完成节点。重启时 queued/running/cancelling 转 interrupted。恢复复用完成检查点、重做未完成节点，不能从模型半句话继续。
