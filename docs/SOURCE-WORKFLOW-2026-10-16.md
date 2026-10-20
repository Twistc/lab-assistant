# 来源、上下文与写作验收：设计修正和实测

2026-10-16；本地 lab助手（Lab Assistant），开发者 lxy。只修改和验证本地版本，未部署公网。本文接续 [真实写作审查](LIVE-WRITING-AUDIT-2026-10-16.md)，记录从具体句式修补转向通用来源与交付协议的改动。测试使用临时应用、独立数据库及工作区，不把案例加入用户日常聊天。

## 1. 结论与边界

原问题涉及三个不同层面：搜索服务返回无关页面或失败；已获得的有效原文未进入写作/审阅上下文；生成器和审阅器把“文件已写好”“有事实依据”“原题已完成”混为一谈。换一个提示词或安装 skill 无法同时解决三者。

当前已修复来源丢失、工具清单缺入口、引用标识混淆、审阅缓存不随片段更新、协议错误原因丢失，以及 DeepSeek 推理模式切换导致的 HTTP 400。事实与任务完成度改用统一协议，删除薪资/就业句式专用正则。真实完成了导入样本报告、官方文档说明、概念文和只改标题任务；无可用来源的薪资任务仍是 partial，不能宣传为可靠完成了现实调研。

内置搜索的外部可用性仍未解决：实测 Bing 会返回首词/年份百科，搜狗会验证码，DDG 会连接失败。可选标准搜索服务的协议已接入并测试，实际服务尚无配置。语义审阅依然可能误判，引用存在只证明能定位到给定原文，不保证来源权威或事实全部真实。

## 2. 根因对应的通用修改

| 原因 | 可能影响的任务 | 修改与约束 |
|---|---|---|
| 原文只剩字符串和开头预览，跳转/截断信息丢失 | 长网页、官方英文资料、数据位于文末的报告 | `web_fetch` 结构化输出；来源账本保留原文、真实 URL、哈希和截断范围；归档外保留 `source_context` |
| 导入资料只服务研究模块，聊天写作看不到 | 内部资料写报告、研究结果转文档 | `read_source_evidence` 当前版本原文进入同一账本；修复实际工具清单；交付前再检查版本 |
| 写作者和审阅器看到不同段落 | 中文写作引用英文文档，原文超过上下文窗口 | `read_evidence` 定位/分页加入审阅候选；两者使用同一个原文池，携带片段 ID 与偏移 |
| 仅按整篇来源 hash 缓存 | 初次缺证，之后在同篇文章中找到新证据 | 缓存绑定实际审阅窗口；新窗口使旧判断失效，同窗口重复读取复用结果 |
| 只审内容，没有检查是否回答原题 | 现实调研被私自改为方法建议稿 | 独立 `coverage` 字段；陈述正确也不代表任务 complete |
| 正则逐个补薪资/就业断言 | 医疗、销量、行业比较等其他主题 | 统一逐陈述协议，检查对象/指标/年份/范围；supported 必须有可定位的原文引用 |
| 审阅引文改写、标签扩展导致整个结果丢失 | 来源支持但误报未验证，或者负面诊断被上限消息覆盖 | 引用程序生成的 span_id；负面判断保留；严格校验身份/覆盖/引用；保留协议失败原因 |
| 搜索失败不共享，通用导航被解析成结果 | 多角色并发检索、连续换词撞验证码 | 同查询单飞、失败缓存、按引擎冷却；删除通用导航链接回退 |
| 非推理工具恢复后重新开启推理 | 任意 DeepSeek 长工具链 | 服务和模型适配器共用兼容性检查；保留工具历史并保持协议兼容模式 |
| 只改标题仍让模型重写全部正文 | 文档小修改 | 专用原子标题操作及修改前后正文比较；不凭模型口头确认 |

## 3. 实际调用链

```mermaid
flowchart TD
    R[用户原始需求] --> Q[Requirements 自动文件条件]
    R --> S[检索导入资料或外部搜索]
    S --> L[SourceLedger: 线索 / 已读原文 / 失败]
    L --> C[有界 source_context 与 read_evidence]
    C --> W[生成 Word 或修改标题]
    W --> D[从实际成品检查标题 / 字数 / 格式 / 正文差异]
    D --> E[EvidenceReview: 任务覆盖与逐陈述语义审阅]
    L --> E
    E --> F[程序校验陈述 ID / 引用偏移 / 来源版本]
    F --> O[完成或部分完成，保留文件和具体问题]
    F -->|有剩余修订额度| C
```

`workflow.phase` 是每轮根据实际状态生成的上下文提示，不是另一个持久化任务调度器。硬约束仍由工具预算、搜索/网页读取进展限制、程序验收和 `review_terminal` 执行。模型仍可能写出错误草稿，系统必须阻止错误草稿被标记为完整通过。

### 3.1 来源身份与读取

`intelligence/source_ledger.py` 中：

- 搜索结果存为 leads，不作为原文证明。
- 网页原文使用解析后的 URL 生成 canonical `id`；导入原文按 memory ID 与版本生成身份。
- 导入资料自身的 source ID 保存为 `library_source_id`，与审阅引用的 `id` 分开。
- 最多 8 个原文来源、每个 60000 字符；这是有界读取快照，截断不会被伪装成全文。
- 选段窗口为 1000 字符、步长 700；写作上下文最多 4500 字符，审阅最多 9000 字符。审阅优先已定位过的片段，但不保证所有相关内容都能进入窗口。
- `read_evidence(source_id,query,offset)` 只读取当前请求的原文。关键词定位和分页都会更新焦点；未知来源 ID 被拒绝，不联网重抓。
- 交付前查询导入资料的 current/version；变更则删除旧原文，查询异常则保持 unverified。

### 3.2 审阅协议与状态

先从实际 Word/文本回读生成 `p1.s1` 等陈述 ID。审阅输入包含原始任务、成品路径/哈希/标题、全部陈述及来源片段。

`coverage` 只判断正文是否回答原题；文件已经生成、字数是否满足等由程序提供和验证，避免审阅模型误判“还没有附件”。用户只要求分析虚构样本时，忠于该样本即可，不添加真实市场调研要求。

每条陈述给出 supported / insufficient / contradicted / analysis / limitation。supported 引用 `source_id + span_id`，并确认对象、指标、年份、范围均匹配。程序恢复实际引用文本与偏移，验证全部陈述被唯一覆盖；不接受未知来源、遗漏陈述或改写引文。现实趋势不能仅用 analysis 标签豁免。

审阅结果为 reviewed / needs_revision / unverified；文件程序结果另有 basic_pass / contract_pass 等。任务需要现实资料但没有任何获得原文支持的事实时，不能靠写成建议稿变成 done。次数耗尽进入禁止新工具的交付阶段，避免改出一个永远无法再检查的版本。

缓存键包含任务、成品 SHA256 和实际审阅选段。来源 URL 或整篇 hash 不变而选段变了，也必须重审；只是重新抓取时间变化则不用重审。针对性回归先实际复现了关键词定位和分页两条失败，再确认修复后初审缺证→定位新片段→复审通过→重复读取无额外调用。

默认最多两次审阅；单文件最多 40 段、120 条陈述、14000 字符，最多 4 份文件。超限标记未验证，不宣称已审全文。审阅请求、重试与收尾共享本轮预算；`ReviewDeferred` 不扣尚未发出的审阅次数。debug 下可查 `review_output` 与 `review_call`，错误类型与正文缺证分开记录。

### 3.3 搜索配置及插件取舍

新增 `tools/search_providers.py` 支持 `builtin`、Tavily 和 SearXNG。将 `search_config.example.json` 复制为未跟踪的 `search_config.json`：

| 字段 | 含义 |
|---|---|
| `provider` | 默认 builtin；可选 tavily / searxng |
| `base_url` | Tavily 可留空使用官方默认地址；SearXNG 填自己的服务地址 |
| `api_key` | 默认空；不会进入工具结果或版本库 |
| `api_key_env` | 默认 `LAB_SEARCH_API_KEY`，可从环境读取凭据 |
| `fallback` | 标准服务失败后是否尝试原有搜索引擎 |

配置身份参与缓存，避免换接口/凭据后复用旧结果。相同失败查询单飞共享，验证码冷却 300 秒，其他故障冷却 30 秒。所有结果仍经过相关性筛选，随后需要读取原文。测试用本地 HTTP 服务验证请求参数、返回解析与凭据不进入结果，另验证 HTTP 429 后降级；未调用真实 Tavily 或 SearXNG。

本轮没有安装 skill 或 MCP 插件。现有扩展入口保留。Skill 可描述检索方法，但不能消除验证码、提供未获得的原文或修复模型接口协议；稳定资料入口适合接标准搜索服务，再统一接入来源账本。如果将来接 MCP 搜索，也应映射到同一来源结构，不能让插件结果绕开验收。

### 3.4 推理工具链和标题操作

真实运行遇到 HTTP 400：为了从推理截断恢复，下一次调用暂时关闭推理并完成工具步骤；再开启 DeepSeek 推理时，历史中该步骤没有 `reasoning_content`，供应商拒绝。`llm.compatible_thinking_config` 对实际消息检查，存在这类记录时保持非推理模式；不能伪造内容或丢掉真实执行历史。兼容性检查同时用于主循环和底层适配器。

`retitle_document` 直接修改首个可识别标题，保留正文和正文排版，写临时文件、回读、再原子替换。`DocumentEdit` 在请求开始前记录原文，核验正文文本不变；不宣称重新核实旧正文事实。最后一轮边界检查实际复现了“用户指定旧文件，却选中更新的不相关文件”的误判，现优先使用用户明确提到的已有文件；提到多份已有文件时返回 unverified，不擅自选一份。未指明文件时仍使用最近 Word 作为原文，复杂多文档修改不属于这个标题操作的验收范围。

## 4. 实际验证

最新 Python 全量 **279 项通过**，进程退出码为 0。日志：[source-workflow-release-regression.log](../artifacts/local/source-workflow-release-regression.log)。前一轮 278 项和所有已保存的真实失败记录继续保留。

HTTP / Edge 使用真实服务、浏览器及文件操作，生成模型为确定性替身：作业流程 **8 组通过**，含缺证修订、部分完成、自动条件和过程复制；收尾流程 **6 组通过**，含预算/取消与工具恢复。两者不是实际模型能力测评。本轮未改前端，没有为凑轮次重复整个界面测试矩阵。

真实模型生成、审阅、工具和成品记录：

| 场景 | 实际结果 | 调用 / charged_tokens | 证据 |
|---|---|---|---|
| 导入园区用能样本→Word | done / contract_pass / reviewed；限制在虚构样本，120→96、少20%，没有外推成本或行业 | 6 / 48289 | [energy](../artifacts/local/live-writing-20261016/source-workflow-final/energy/) |
| 读取 Python 官方 TaskGroup 文档→Word | done / contract_pass / reviewed；使用 read_evidence 定位英文原文 | 8 / 87047 | [official_docs](../artifacts/local/live-writing-20261016/source-workflow-final/official_docs/) |
| 计算机基础概念与学习建议→Word | done / contract_pass / reviewed；不强制实时资料 | 5 / 36994 | [concepts](../artifacts/local/live-writing-20261016/source-workflow-final/concepts/) |
| 只改标题，原有完整链路 | done；正文 SHA256 相同；仍绕用代码工具 | 9 / 84817 | [retitle](../artifacts/local/live-writing-20261016/source-workflow-final/retitle/) |
| 新标题工具，预置原 Word | done；实际调用 retitle_document；正文 SHA256 相同 | 4 / 32034 | [retitle_seeded](../artifacts/local/live-writing-20261016/retitle-operation/retitle_seeded/) |
| 用户原始薪资作业 | partial / unverified；来源原文为零，生成了含缺证结论的草稿；两次审阅协议未通过，不能称为完成 | 8 / 74885 | [salary](../artifacts/local/live-writing-20261016/source-workflow-salary-final/salary/) |

这是不同输入和不同工具可见性的个例，不用于宣称平均调用减少、节费比例或成功率。先前 v2/v3 的失败记录仍保留，包含工具不可见、HTTP 400、引用 ID/格式混淆。

最新协议修复后，没有重新生成薪资文章来掩盖原问题，而是对该实际文件做一次真实审阅回放。**1 次调用、3471 charged_tokens、20.278 秒**，原文件与审阅副本 SHA256 相同，结果 **needs_revision / coverage partial**：15 条陈述缺证或标签不一致，并保留具体原因。证据：[salary-replay-diagnostics](../artifacts/local/source-workflow-semantic-salary-replay-diagnostics.json)。原端到端失败结果没有回写为成功。

真实审阅器的固定案例另外覆盖：无来源薪资、无来源药物有效率、企业样本外推全国/招聘、方法稿替代现实比较、未查到推断未发布、明确学习建议、正确样本计算。正确样本曾被过度要求现实资料、随后出现引用改写问题，已分别修正并回放。最后的样本正负对照见 [span-ids](../artifacts/local/source-workflow-semantic-span-ids.json)，原始 7 例记录见 [semantic](../artifacts/local/source-workflow-semantic.json)。固定案例检查不能称为通用事实准确率。

复现命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -q
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --homework
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_turn_completion.py
# 下列调用真实配置的模型并产生费用；label 必须新建，已有证据不可覆盖。
.\.venv\Scripts\python.exe -X utf8 scripts/audit_live_writing.py --live --label new-check --cases energy official_docs concepts retitle_seeded
.\.venv\Scripts\python.exe -X utf8 scripts/audit_evidence_semantics.py --live --label new-replay --replay-dir artifacts/local/live-writing-20261016/source-workflow-salary-final/salary --expected needs_revision
```

## 5. 交付与后续

进度和本地加载状态见 [维护检查点](SOURCE-WORKFLOW-PROGRESS.md)。启动仍为项目根目录 `start.bat`，更新已运行服务用 `restart.bat`；停止脚本会验证工作区、监听 PID 和活动聊天，本次另检查研究任务为空闲。无需新增数据库迁移。源码图谱已重新生成，221 个源文件的哈希/位置及本地文档链接校验通过。

最终加载受阻：通过原有 `restart.bat` 重启的调用被自动审批拒绝，仅给出 `blocked by policy`，未尝试绕过。2026-10-16 17:10 现有 9890 仍为 PID 9504、HTTP 200，18 个会话与 4 个研究任务保留且无活动任务；这不代表新代码已加载。需要用户手动执行 `restart.bat`。状态证据：[local-ready](../artifacts/local/source-workflow-local-ready.json)。

剩余边界：真实外部搜索服务未配置；语义审阅仍非形式证明；选段/文件/审阅预算均有上限；本轮来源账本为请求级，不自动共享所有其他会话的已读原文。Jev 未因本轮修复而启用，不把搜索失败等同于 Jev 判定。实际模型路由、费用和推理策略应看每轮事件，不从配置开关推断实际调用效果。
