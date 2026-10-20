# Lab Assistant：运行框架与评测审计

审计日期：2026-10-17。对象：lxy 独立开发的当前本地 Lab Assistant。结论依据为工作区源码、隔离运行和故障复现；Git 的旧基线提交不能代表本次审计版本。

后续状态：A02–A10 已完成修复和回归，A01 按用户要求保留，详见 [Harness 修复报告](HARNESS-FIXES-2026-10-17.md)。以下保留修复前的审计发现与原始验证结果。

## 结论

项目具备实质的 Agent 工程基础：持久化请求幂等、角色和项目记忆、可恢复工具输出、来源版本复核、后台协作、有限返工与交付检查都已经落地。本次正常流程和既有异常回归全部通过。

但是，运行框架还不能被视为可靠的无人值守执行边界。本次发现的主要缺口集中在**接口保护不统一、可选模块失败后放开执行、遗留工具绕过限制、底层重试与上层预算不一致、缓存终态丢失**。评测框架也存在一个明确的语义误放案例，不能仅凭 `quality_pass` 或测试数量推断任务质量。

适合当前定位的是：有较完整状态管理和证据链的本地个人 Agent，使用者持续监督工具操作。要提高自主执行程度，应先修复以下 P1 问题，再扩大任务预算和工具权限。现有证据不足以确认多租户隔离、生产吞吐、故障自动恢复或真实成本优势。

本轮没有修改业务源码、日常会话、模型凭据或公网部署；新增的是这份报告、隔离副本、复现脚本与结果。**下列缺陷仍待修复。**

## 本次怎样验证

从当前工作区复制源码到 `artifacts/audit-20261017/sandbox`，排除日常数据库、真实配置、凭据、虚拟环境和原始运行产物。完整测试和 HTTP/Edge 检查使用这一副本；故障探针使用临时文件、临时 SQLite 和固定模型响应，没有发起新的付费模型调用。

审计清单里的业务 `.py/.js/.html/.css` 在审计过程中没有发生变化。范围包括聊天循环、工具注册与嵌套执行、预算与取消、LLM 协议/缓存、角色协作、记忆、研究版本、交付审阅和评测脚本。未声称逐行审计了所有遗留模块，也未计算代码覆盖率。

| 检查 | 本轮结果 | 能支持的结论 |
|---|---:|---|
| Python 单元/回归 | 352/352 | 现有确定性断言均通过 |
| Node 前端测试 | 17/17 | 消息身份及金额等既有断言通过 |
| 规划/执行 HTTP 检查 | 4/4 | 规划、重启后确认、执行及重复失败停止正常 |
| 请求与 UI 边界 | 8/8 | 非法请求、配置并发、历史切换和研究流程正常 |
| 后台协作 HTTP/Edge | 13/13 | 子任务、插话、切换、取消、最终提交竞态正常 |
| 共享模式 HTTP/Edge | 7/7 | 已有公网模式能力限制与基本 UI 检查通过 |
| 作业/文档验收 HTTP/Edge | 8/8 | 固定响应下的约束、审阅、修订和失败保留正常 |
| 收尾/交付 HTTP/Edge | 6/6 | 预算收尾、文件交付、推理截断恢复和消息去重正常 |

以上集成检查合计 **46 组**，并非 46 道真实模型任务。文档检查脚本的业务结果保留 `partial`，这是预期的拒绝/未完全达标情景，不能改写成“文档事实全部正确”。

重新运行现有确定性机制矩阵，得到：

| 机制 | 本轮结果 | 边界 |
|---|---|---|
| 工具输出压缩/恢复 | 96 组；1,440/1,440 原文精确恢复；96/96 配对和跨任务阻断检查通过 | 携带字符加权减少 81.22%，不是 Token 或费用下降 |
| 预留表达的文档契约 | 8/8 缺陷检出；11/11 合格样本接受 | 固定可见表达集，不能当作独立盲测 |
| 记忆作用域 | 48/48 应见事实可见；60 次禁止可见机会中泄露 0；并发版本冲突拒绝通过 | 验证范围过滤，不证明语义召回质量 |
| 来源新鲜度 | 12/12 过期提交阻断；12/12 未变来源提交接受 | 验证版本一致性，不证明来源事实本身真实 |

本地配置只读取了必要字段：个人请求上限为 120 次调用、600,000 Token、1,800 秒；路由 active；验收和质量检查开启。日常数据库的持久化开关中 `llm_cache_enabled=1`、`dev_mode=1`。这说明缓存缺陷与当前保存的设置有关；本轮未通过重启或修改设置强行同步正在运行的服务。

## 已复现缺陷

P1 表示应优先处理的执行/访问/预算边界问题；P2 表示需要修复的正确性或可观测性问题。以下不是对公网实例的漏洞扫描结果。

| 编号 | 优先级 | 缺陷 | 触发条件 |
|---|---|---|---|
| A01 | P1 | 本地聊天与历史接口缺少统一的来源保护 | 另一来源向本机服务发请求 |
| A02 | P1 | 智能模块初始化失败会关闭规划限制和验收，仍可能返回 done | 配置损坏等初始化异常 |
| A03 | P1 | 旧子任务工具在只读模式下仍能写文件 | `spawn_agent` 调用允许的 shell 前缀 |
| A04 | P1 | HTTP 重试没有逐次计入个人请求预算 | 使用当前模型配置并遇到连接错误 |
| A05 | P2 | 取消后仍会发起新的连接重试 | 连接阶段失败并同时收到取消 |
| A06 | P2 | 长度截断回复被缓存，重放时变成正常结束 | 本地响应缓存开启 |
| A07 | P2 | 旧子任务把工具失败报告为成功 | 内层工具返回 error 而未抛异常 |
| A08 | P2 | 缓存命中标志字段不一致，调用记录与预算错误 | 命中本地响应缓存 |
| A09 | P2 | 运行记录静默丢掉 500 条以后的事件 | 较长的工具调用流程 |
| A10 | P2 | 翻译评分器接受意思相反的译文 | 错误答案仍包含匹配关键词 |

### A01：本地接口的来源保护没有统一执行

位置：[public_access.py:148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:148>)、[server.py:2494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2494>)、[server.py:3687](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3687>)。

本机模式下 `public_access.guard()` 基本直接放行；`_check_auth()` 恒为真；普通 JSON 响应设置 `Access-Control-Allow-Origin: *`。新建对话和 personal/research/intelligence 部分接口各自检查 Origin，但 `/api/chat` 和 `/api/messages` 没有获得同样保护。

复现先确认带外部 Origin 的 `/api/topic/new` 返回 403，然后用同一组外部 Origin、`Sec-Fetch-Site: cross-site` 和 `Content-Type: text/plain` 请求已有测试对话的 `/api/chat`，得到 HTTP 200；固定模型要求写入的哨兵文件确实生成。随后读取该对话历史同样返回 200 和通配 CORS。

另用**默认安全设置的 Edge**，从另一个实际运行的 loopback HTTP 端口加载页面，跨来源调用测试服务：聊天 200、生成 1 个文件、历史正文可读。这里验证的是不同来源之间缺少隔离。任意公网网页能否直接访问某个浏览器版本的 loopback 地址，还取决于浏览器本地网络访问策略；本轮没有把该条件外推为“任意网页都必然能攻击”。

影响：保护了配置/新建对话，并不足以保护能驱动本地工具的聊天入口。来源校验不应由每个业务路由自行决定。

修复方向：在统一 HTTP 入口校验 Host/Origin 和本地会话凭证；写请求强制 JSON；取消普通本地 API 的通配 CORS；把来源检查覆盖到聊天、历史读取、停止和旧管理接口。保留正式同源页面的使用体验。

验收：相同探针应被拒绝，且不创建消息、不运行模型、不产生文件；同源请求和合法断网重放继续通过。共享模式另行保持既有防护，本问题不等同于公网模式已被攻破。

### A02：可选模块故障变成执行策略放行

位置：[server.py:5283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5283>)、[tools/registry.py:338](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:338>)、[intelligence/runtime.py:149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:149>)。

`Service.begin()` 的异常被当成可选智能功能失败吞掉，`_intelligence` 保持 None。然而规划限制也放在这个对象的 `before_tool()` 中，最终验收缺失时又使用 `status=disabled`，不必然令聊天变为 partial。

复现使用同一个固定模型行为：用户说“先只做任务规划，等待开始执行后再生成文件”，模型却请求 `write_file`。正常配置时文件被拦截；把隔离副本中的智能配置改成损坏 JSON 后，同样的请求实际写出文件，并返回 HTTP 200、`status=done`、`verification.status=disabled`。

影响：当模型不遵守规划提示时，框架的强制限制会随一个“可选功能”的异常一起消失。初始化失败也不能表示验收通过。

修复方向：将执行阶段、授权和必要交付条件移出可选路由/学习模块；核心策略不可用时拒绝副作用工具，或明确进入仅答复的降级状态。只有关闭可选路由，才可以无感保留普通聊天；不能同时无感关闭执行约束。

验收：损坏配置、策略存储不可用等故障均不得放行规划阶段的文件写入；无法验收必须返回明确的未验证/部分完成状态。

### A03：旧 spawn_agent 的只读白名单允许写入

位置：[tools/spawn_agent.py:25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:25>)、[tools/spawn_agent.py:158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:158>)。

`_is_bash_read_only()` 只检查命令前缀，允许 `echo`、任意 `python -c`、curl/wget 等。`allow_write=False` 时执行 `echo audit > readonly-proof.txt`，真实生成了文件。探针走的是注册器及实际 bash 实现，未伪造写入结果。

该旧工具仍由 server 导入，位于 task_management 发现分组；不能因已有新的后台协作服务而认为它不再可达。新 `personal/delegation.py` 的确认任务卡与这个旧工具是两套入口。

修复方向：只读模式移除通用 shell/解释器，仅开放受约束的读取工具；或者下线旧入口，统一使用受控的任务执行通道。如果要保证任意代码只读，需要操作系统权限边界，命令前缀检查无法提供这种保证。

验收：重定向、命令连接、解释器写入等不得通过只读子任务；正常目录/文件读取仍可完成。

### A04：个人请求账本漏记内部重试

位置：[llm.py:880](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:880>)、[personal/budget.py:44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:44>)、[server.py:6071](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6071>)。

聊天循环在一次 `chat_stream_cached()` 外预扣一次预算，但基础 `LLMConfig` 默认 `connection_attempts=3`，流式适配器会在内部继续连接。路由实际选中配置槽时设置 attempts=1；关闭路由、观察模式、保留当前模型或回退到基础配置时，仍可能走默认 3 次路径。

复现设置 `max_model_calls=1`，前两次连接失败，第三次返回 usage=10+5。真实适配器调用 HTTP 边界 3 次，最后账本却是 `model_calls=1`、`charged_tokens=15`。失败尝试没有独立保留估算或未知用量状态。

影响：当前上限限制的是一部分逻辑调用，并非全部模型请求尝试；网络不稳时实际请求数和用量不确定性被低估。不能据此推断失败请求一定被计费，也不能把它们当成确定零费用。

共享模式的 `reserve_model_call()` 在每次尝试前执行全站日额度预留，是另一道保护；本缺陷不能描述成“公网日额度完全可绕过”。研究的 `ModelClient.complete()` 已把预算放在重试循环内，是可参考的现有实现。

修复方向：统一重试入口，或为每次传输尝试提供预算/审计回调；为 attempt 分配身份，分别记录已知 usage、未知 usage、等待和失败，不让最后一次成功覆盖前两次的不确定性。

### A05：取消后仍主动进行下一次连接

位置：[llm.py:882](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:882>)、[llm.py:900](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:900>)。

连接重试循环没有检查取消事件，退避使用 `time.sleep()`。取消检查在收到流式数据之后才执行。

复现第一次连接失败时设置取消事件，第二、第三次 `urlopen` 仍然被调用，且两次开始时取消已经为 true。这与“已发出的网络请求不能立刻强杀”是不同问题：这里发起的是新的请求。

修复方向：每次尝试前检查取消和剩余时间；退避用 `cancel_event.wait(delay)`；使用请求总截止时间约束单次网络超时。验收应保证取消后不再创建下一次请求。正在执行的工具仍可采用协作式取消，但界面须准确说明状态。

### A06：缓存把半截回答重放为完整回答

位置：[llm.py:1081](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1081>)、[llm.py:1115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1115>)。

缓存写入只排除 `interrupted`，没有排除 `finish_reason=length`；缓存命中则统一返回 `finish_reason=stop`。

复现第一次模型返回 `unfinished answer,`、length；第二次相同调用不走网络，返回相同半截正文但 stop。上层据此会丢失长度截断信号，影响续写与完成判定。

修复方向：只缓存明确完整的 stop 纯文本结果，或持久化并准确重放终态；修复后清理/失效旧版本中可能混入的 length 缓存。保留工具调用不缓存、连接错误不缓存的既有约束。

### A07：子任务把 error 字典计作成功

位置：[tools/spawn_agent.py:182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:182>)。

`execute_tool()` 通常把异常变为 error 字典返回，旧 `spawn_agent` 却只看调用是否抛异常，然后无条件填写 `success=True`。

复现读取不存在的临时文件：返回中清楚包含“文件不存在”，但总结为“1 成功 / 0 失败”，并显示成功标记。

修复方向：复用 `tools.execution.result_failed()` 判断统一结果信封；失败步骤保持失败状态，后继依赖按策略阻断或明确降级。更好的方向是淘汰旧的字符串总结协议，返回结构化步骤结果。

### A08：缓存命中没有传递到预算与调用记录

位置：[llm.py:1090](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1090>)、[server.py:6131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6131>)、[intelligence/router.py:101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:101>)。

适配器发 `_cache_hit=True`，调用方读 `event.get('cache_hit')`。探针中缓存命中事件真实存在，但按服务器读取方式得到 False。

同时缓存事件 `usage={}`，`ChatBudget.record()` 会保留输入预估并加入输出预估；因此纯本地重放仍占用资源账本，调用审计也不会标成 local_cache。不能把这说成供应商真实收费，但会导致预算提前收尾、费用来源/用量完整性显示不准确。

修复方向：统一事件字段，区分逻辑轮次预算与外部 API 预算；缓存命中明确记录外部请求数和 Token=0，保留防无限循环的逻辑步数限制。

### A09：较长运行的审计记录没有完整读取路径

位置：[intelligence/store.py:110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:110>)。

`Store.run()` 返回最早 500 条普通事件、最早 200 条 trace，没有 cursor、has_more 或 truncated 标志。

复现保存 500 条工具事件，再保存一次模型调用。数据库中有 501 条，运行详情只返回 500 条，最后的模型调用不可见，也没有分页提示。数据库内容并未丢失，缺陷在对 UI 和评测调用方提供的读取接口。

影响：长流程越接近结束，越可能看不到最终调用或故障；通过运行详情汇总 token/模型调用的脚本也可能只能看到前缀。提高到 120 次模型调用后，应同时考虑每轮多个工具和验收事件的数量。

修复方向：提供稳定游标分页和总数；运行摘要从完整事件账本聚合；UI 默认展示尾部并可取回历史。验收至少覆盖 501/1,001 条事件和重复分页去重。

### A10：翻译评分器存在明确的语义误放

位置：[scripts/eval_live_matrix.py:136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:136>)。

固定测试要求翻译“我每天学习”。评分器仅检查 study/learn 和 every day/each day/daily 等关键词。

直接向实际 `judge_chat()` 提供 `I do not study every day.`，三个检查全部为 true，`quality_pass=True`。否定改变了原句意思，但关键词保持不变。

这证明该指标只能作为形式/关键词检查，不能充当完整翻译正确率。它不意味着既有真实输出必然错了，也不能据此擅自改写历史 16/16 等结果；应对已保存的译文重新核对，记录评分规则版本和分数变化。

修复方向：为小型固定题集使用独立标注的等价答案/语义判定；显式保留否定、主体、时态、频率和额外内容的反例。若引入模型判分，应保留人工抽审和仲裁，避免同一 Agent 自审成为唯一真值。不要只为这一个 `not` 字符串打补丁。

## 另一个已验证的安全边界：模型参数不是用户批准

位置：[tools/file_tools.py:402](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:402>)、[tools/bash.py:210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:210>)。

在 `allow_outside=False` 的临时工作区，向外部路径写文件先被拒绝；相同调用仅加上模型可填写的 `confirm=True` 后，实际写入成功。bash 的危险操作也允许通过模型参数确认。这是代码显式提供的行为，不应冒充本轮新发现的解析错误。

项目文档已经说明本机工具不是 OS 沙箱。这个说明是准确的，但它也意味着“工作区锁定”“危险操作确认”不能被解读成可靠的用户授权关口。通用 shell/解释器还可绕过普通文件工具的路径检查。

如果要处理不可信网页/文件后自主运行代码，建议使用由 UI/运行时维护的批准记录：绑定 request、工具、参数摘要、有效期及一次性消费；模型只能请求批准，不能自行签发。任意代码执行还应进入独立权限的进程/容器。若继续保持完全受信任的个人模式，界面和说明应直接展示这个能力范围。

## Harness 各部分的质量判断

这里区分负责执行 Agent 的运行框架，以及测量它表现的评测框架。

| 部分 | 判断 | 依据与限制 |
|---|---|---|
| 请求幂等、会话交互、后台协作 | 基础较扎实 | ChatRequests 事务领取；最终回执先持久化；新协作结果事务投递；本轮相关 HTTP/Edge 回归通过。它们不等于任意外部业务操作 exactly-once |
| 上下文恢复 | 工程机制有证据 | 精确归档、分页恢复、消息配对；96 组矩阵重现。恢复原文不代表压缩后的模型必然能选择正确证据 |
| 角色/项目记忆 | 范围管理可靠性较好 | 范围、优先级、版本冲突均有确定性验证。它不是系统权限隔离，也没有证明长期语义召回 |
| 研究来源生命周期 | 设计较清晰 | 原文、版本、提交复核和 stale 状态有证据。BM25 对同义改写/复杂跨文档推理仍需独立题集 |
| 执行权限与降级 | 应优先修复 | 本轮 A01/A02/A03，以及模型自行确认的边界，影响安全自主执行 |
| 预算、取消、终态 | 有机制但一致性不足 | 研究与主聊天重试策略不同；缓存丢失终态；取消未贯穿连接尝试 |
| 交付验收 | 有用但覆盖有限 | 文件可读、契约、来源审阅、有限返工可减少失败；basic_pass/done 不能代表全部业务语义正确 |
| 可观测性 | 信息丰富但存在缺口 | 调用、事件、原始数据有存储；缓存标志、隐藏重试和事件截断会影响解释 |
| 评测设计 | 机制实验较好，泛化质量证据有限 | 固定分母、失败保留、消融、按题聚类和未知 usage 口径值得保留；翻译误放、可见预留集与有限真实题型需要补齐 |

既有评测文档保留了真实失败、普通 RAG 在固定题集更省的负结果、不同模型用量不全及小样本限制。这些口径比只展示成功演示可信。其不足不是缺少更多漂亮的总分，而是缺少与实际使用匹配的独立任务，以及针对评分器本身的误放测试。

## 优化顺序

### 第一阶段：统一不可绕过的执行边界

1. 统一 HTTP 入口保护，覆盖旧 API、聊天和历史。
2. 从可选 intelligence 中抽出执行阶段和授权策略；核心策略不可用时保守停止副作用操作。
3. 下线或收敛旧 `spawn_agent`；统一结果语义与真实用户批准记录。
4. 修复预算重试、取消和缓存终态，保留失败尝试的未知用量。

每项先将本报告中的反例变为会失败的回归断言，再改实现，并运行相关既有集成检查。无需为了修复这些问题换整个 Agent 框架。

### 第二阶段：让长期运行可诊断、可维护

- 给事件接口加分页、完整聚合和截断提示；增加磁盘/数据保留策略。当前 `api_logs.db` 约 49.3 MB，访问日志约 9.4 MB，尚不能据此说已出现磁盘故障，但开发日志和归档长期保留需要上限及备份恢复演练。
- 拆分 `server.py` 的职责。本次快照该文件为 7,025 行，`_run_chat` 单函数为 1,535 行，含 244 个 if/for/while/try 语法节点。规模本身不是 bug；它使请求接入、策略、模型传输、工具执行、交付和收尾的一致性更难维护。先抽出有行为测试保护的边界，避免大范围重写。
- 将 per-turn 状态和配置快照集中管理，减少进程全局变量与旧执行路径。对同一消息的完成记录和可恢复副作用引入 operation 身份；业务写入超时先查询/对账，再决定重试。
- 为主聊天提供全局并发/排队和按用户任务树的额度。当前请求预算、研究预算、子任务预算各有范围，不能自然解释成一次用户目标的总费用上限。
- 保持单进程部署前提。当前取消事件、锁和队列在内存中；直接开多个 worker 共享 SQLite 不会自动获得协调与容错。本轮没有做生产压测，不给出 QPS 承诺。
- 建立可复现的发布/回归基线。当前大量实现仍是未提交修改/新增文件；本轮通过源码 SHA256 保存准确被测版本。后续提交、依赖锁定和持续集成需要把代码、配置模板与证据版本绑定。

### 第三阶段：扩展独立任务和评测器测试

优先选真实会使用、能独立判对错的任务：多文件代码修改与执行、表格公式/数据核对、含矛盾来源的研究、跨会话需求变更、工具出错后的恢复、执行中插话和取消。按用户目标、最终产物、约束遵循、恢复行为和资源消耗分别报告。

给评分器加入“格式正确但意思错误”“文件存在但内容错误”“引用存在但不支持结论”“实际失败但状态成功”的负例。保留原始模型输出并支持离线重评分；不要通过反复重跑模型挑选较好的结果。

记忆和经验优化要测实际增益：同义改写、旧偏好被纠正、记忆过期、跨角色不得泄露、没有相关记忆时不强行注入。GEPA 当前评的是结构化交付规划，不能把其分数当成端到端文件生成提升。

## 复现与证据位置

以下命令在项目根目录运行。第一条仅在隔离副本执行既有基础回归；第二条执行本文故障探针。故障探针退出 0 表示探针正常运行，**不表示产品无缺陷**；JSON 的 `bug_observed=true` 是发现问题。加 `--expect-fixed` 时，只要仍复现任一缺陷就退出 1。

```powershell
.\.venv\Scripts\python.exe -X utf8 artifacts/audit-20261017/run_audit.py
.\.venv\Scripts\python.exe -X utf8 artifacts/audit-20261017/probe_boundaries.py
```

机制矩阵命令（输出目录需为未使用的新目录）：

```powershell
Push-Location artifacts/audit-20261017/sandbox
..\..\..\.venv\Scripts\python.exe -X utf8 scripts/eval_feature_matrix.py --output ../mechanism-matrix-new --split holdout
..\..\..\.venv\Scripts\python.exe -X utf8 scripts/smoke_shared.py
..\..\..\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --homework
..\..\..\.venv\Scripts\python.exe -X utf8 scripts/smoke_turn_completion.py
Pop-Location
```

探针默认针对本次已保存源码快照；修复后要先更新被测快照，再用 `--expect-fixed` 检查，避免误把旧副本结果当成修复后的结果。

- [汇总结果](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/evaluation-summary.json>)
- [缺陷复现结果](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/boundary-probes.json>)
- [复现脚本](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/probe_boundaries.py>)
- [基础回归运行器](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/run_audit.py>)
- [机制矩阵结果](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/mechanism-matrix/summary.json>)
- [本次源码 SHA256 清单](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/source-manifest.json>)
- [源码规模与脱敏配置摘要](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/artifacts/audit-20261017/source-review-metadata.json>)

回归日志和各集成脚本的 JSON/截图保存在同一审计目录及其 sandbox/artifacts/local 下。尚未验证的范围：新的付费模型语义表现、任意公网网页的浏览器访问条件、生产多用户负载、进程/断电恢复、业务外部写入的一致性和真实账单。本报告未修复上述业务缺陷，也未将固定响应验收换算为真实 Agent 成功率。
