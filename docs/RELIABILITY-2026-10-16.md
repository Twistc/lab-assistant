# 资料型任务执行可靠性修复

开发者：lxy。范围：本地个人助手，保持原研究、角色、记忆、文件与请求幂等接口。

## 实施与验收计划

- [x] 实时思考与历史片段使用数据库消息身份合并；复制、刷新、增量同步不重复。
- [x] 明确文本要求自动绑定本轮交付文档；保留软目标，不给生成脚本套用文档条件。
- [x] 搜索结果清洗、相关性与重复检测、多引擎回退、有界停止；返回真实诊断。
- [x] 资料型文档在交付前自动进行原文定位和语义审阅；未覆盖或缺少证据不能标成内容已验证。
- [x] JEV 执行中有限选择、阶段优先路由、失败回退、共享预算；无配置时明确记录。
- [x] 输入估算按真实用量校准，保留交付预算；收尾无工具且不强制长思考，停止原因明确。
- [x] 离线回归、隔离 HTTP/浏览器实验、真实搜索/模型小规模实验、更新技术说明。

## 原案例及原因

只读复盘的历史请求为 `bfb18abc-9bfc-49b8-862a-1fb97fed0d45`，题目《计算机2026年就业情况》，要求两千字以内。原运行 9 次模型调用、9 次搜索，约 102 秒，累计 123864 tokens。搜索多次返回年份和计算机百科，旧工具把“非空结果”当成功，没有按相关性切引擎，也没有记录无新增来源。产业收入数字虽然来自统计公报，但不能直接证明招聘需求或薪酬变化。

原文档的可读性通过，`contract_count=0`，并未正式检查用户明确的字数要求。模型在思考里自定接近 2000 字的目标，又反复重述计划。输入粗估约 45601、实际约 21148，旧的 `next_input * 2 + 2048` 提前触发收尾。原轮 JEV 为 disabled、路由为 shadow、快速槽为空，全部调用仍是 `deepseek-v4-pro`。

末尾重复的收尾思考并非数据库重复保存：数据库尾片段只有一份，POST 累计思考和同步历史尾片段在前端被合并到一起。真实长请求还发现轮询替换 live 对象后 POST 仍向旧引用写入，造成前面片段丢失；增量同步还可能把旧过程片段追加到最终回答后方。因此不仅在 POST 收尾重新挂接过程对象，每次 `groupProcess` 也按已保存消息 ID 把过程放回对应最终回复之前，不跨用户、日志或派工回报边界。历史懒加载期间同页重绘也会使旧复制函数误以为用户已离开而退出。

## 当前实现入口

| 问题 | 入口 | 行为 |
|---|---|---|
| 原要求没有正式验收 | `intelligence/requirements.py`、`runtime.Turn.verify` | 识别明确题目/字数/Word 格式；没有文件、多文档归属不清显示缺口；真实用户插话可修改对应条件 |
| 搜索重复失败 | `tools/web_search.py`、`search_quality.py` | 清洗和相关性筛选，四引擎依次回退；默认连续两次无新 URL 或共六次搜索后停止 |
| 结论没有依据 | `evidence_review.py`、`review_client.py` | 文档逐段语义审阅、原文引句定位、指标范围保护，文件/来源变更使缓存失效 |
| 模型只补免责声明 | `runtime.Turn.repair_hint` | 最多一次证据返工，指出具体段落，要求实际删除或改写缺证断言；仍未解决就 partial |
| 没搜到被说成尚未发布 | `EvidenceReview.review` | 即使模型标为 analysis，也拦截无原文支持的“需待统计发布”等断言 |
| 预算过早收尾 | `personal/budget.py`、`server.py` | 从 usage 校准估计，预留生成/修订/交付，路由后复查预算；进入预算收尾前尝试最终文件审阅，收尾关闭推理 |
| 重复或丢失思考 | `public/chat_identity.js`、`index.html`、`server.py` | POST 和历史共用消息 ID，补回被替换的过程对象；复制容忍同页重绘、拒绝跨对话写剪贴板 |

审阅只在明确验收或准备结束时触发，不在每次写草稿后调用。正常结束与预算收尾均执行此逻辑；预算收尾前的审阅只预留交付预算，不再预留下一次完整生成。剩余次数、Token 或时间不足则保留未验证，不绕过限额。字数、文件格式和引用定位由程序负责；语义审阅只给受限证据判断。轻事务和原研究工作台继续使用原入口。配置、执行事件和证据问题可在“智能策略”查看。

## 实验和配置

- Python 全量 220 项、Node 17 项通过。覆盖新增自动要求、搜索退避、指标错配、引用/文件变更、审阅预算、坏 DOCX 降级、用户插话更新，以及既有角色、协作、记忆、工具和研究测试。
- `scripts/smoke_thinking_copy.py` 的 8 项实际 Edge 检查通过，包含同页重绘期间继续复制、切换视图取消、历史完整加载、键盘复制和剪贴板 API 回退。第 8 项回放实际长请求的思考片段：故意放在最终回答之后，并通过懒加载恢复全文，验证仅有一个过程框且复制与原片段一致。测试只在浏览器注入数据、不写日常会话，并恢复原剪贴板。
- `scripts/smoke_task_quality.py` 在独立数据库和工作区中，用真实 HTTP、Edge、文件工具和确定性模型完成“无关搜索回退 → 生成错误结论 → 自动识别 → 修订 → 再审阅 → 交付”，6 项检查通过。每次模型调用故意延迟两秒；服务端完成后再延迟 POST 回包四秒，让轮询先拿到最终回复，验证复制、同步和刷新一致。
- `scripts/smoke_task_quality.py --budget-finalize` 的 7 项检查通过：在修订文件后主动触发预算收尾，确认修订后第 2 次审阅仍执行，再由快速模型交付。任务状态保留 `partial`，不能把预算中止改成正常完成；确定性案例的文档证据审阅状态为 `reviewed`。
- `scripts/smoke_chat_delivery.py` 的 8 项检查通过：连续相同问候、切换/刷新、重复请求回放、丢失回执重试、另一个客户端同步、旧客户端和运行中插话；没有额外执行模型来重放旧回执。Windows 测试退出时等待 SQLite 句柄释放，临时数据清理成功。
- 真实 Word 实验用隔离空白会话、本机模型配置，单请求限 18 次模型调用、180000 tokens、300 秒；没有把实验写入日常会话。过程曾发现 Markdown 按普通换行误拆段落、复制时引用失效，以及“免责声明未真正修订事实”的问题，已修复并补回归。
- 最新真实实验原始响应、调用账本和 DOCX 分别在 `artifacts/local/task-quality-live-response.json`、`task-quality-live-run.json`、`task-quality-live-files/`。该次请求 14 次调用、164537 tokens、约 97.29 秒，因预算收尾为 `partial`；两次无有效进展的搜索后停止，最终总结实际使用 `deepseek-flash`，生成和审阅使用 pro。Word 可读、1326 个非空白字符，符合字数上限，但没有获取可核验来源。该次完整浏览器实验曾因过程错位失败，不能写成完整真实端到端通过；修复后用上述真实响应回放和延迟 POST 实验验证界面，不再重复付费生成全文。
- `scripts/check_terminal_review.py` 对保存的真实 DOCX 副本调用一次实际审阅模型，使用捕获时的剩余 Token 与调用次数，验证预算收尾阶段能审阅修订文件并保留交付余量。控制检查通过，内容审阅为 `needs_revision`，总验收为 `unverified`，还剩 13388 tokens。它成功识别了原稿剩余缺证结论，不代表文档事实检查通过；记录在 `artifacts/local/task-quality-terminal-review.json`。
- 实际接口确认 `deepseek-flash` 可输出，当前本地路由 active，快速槽为 flash、复杂槽为 `deepseek-v4-pro`；模板仍为 shadow、模型/密钥为空。审阅会增加用量，没有宣称免费或必然省 Token。
- JEV 本轮两次实测 HTTP 451，当前保留关闭；不能据此断言密钥错误。历史 10 月 15 日的 HTTP 200 仅为当时结果。探测摘要 `artifacts/local/reliability-provider-probes.json` 不包含密钥。

复现：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -q
node --test tests/chat_identity.test.js tests/money.test.js
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --budget-finalize
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_chat_delivery.py
# 读取本地页面，注入浏览器合成数据；不提交日常聊天
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_thinking_copy.py
# 会使用本机配置并产生实际 API 用量；所有任务都运行在隔离副本
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --live
# 已有真实捕获文件时，只审阅其隔离副本；会产生一次实际 API 用量
.\.venv\Scripts\python.exe -X utf8 scripts/check_terminal_review.py
```

## 追补：薪资作业入口漏判

用户在已更新的本地服务中提交“完成一个作业，然后把文件发给我……题目是，这几年计算机的毕业生薪资情况，要求是一千字左右”。真实请求为 `efb14292-b44d-431a-9f5e-402e5d15ee5b`，会话 `d5aca4240e83`。结果仍被标为 `done/basic_pass`，9 次模型调用、127478 tokens、约 79 秒。前次测试没有覆盖这种表述，不能由“220 项通过”推断所有文档入口均已修好。

记录确认搜索停止机制生效：两次搜索、无新增来源、`stop_search=true`。但 `Requirements` 只识别“文档/文章/字数”等词，没有把“作业 + 一千字左右”或“题目 + 长度目标”作为文本任务；得到 `document=false`。`review_delivery` 和 `verify` 又共同依赖此标志，于是没有自动要求、没有审阅调用，搜索停止后的直接写作阶段也没有启用。模型以“作业、区间性描述、不是官方统计”为理由写入无来源的薪资数字，文件可读性检查不能识别这一问题。

此次修复在入口识别文字作业与题目/长度组合，同时保留“编程作业”“理解论文”等非文档请求。事实审阅改由本轮实际 DOCX/TXT/MD 交付物与事实需求触发，不再把意图分类作为必要条件；实际文本产物也能绑定已识别的明确题目/长度要求。增加无引用的薪资区间/比例检查，即使语义审阅误标为 analysis 也拒绝把它当作已核实；明确的假设计算允许保留。该规则只补充语义审阅，不是通用事实检测器。

实际 Word 共 1132 个非空白字符、1036 个汉字，含标题；正文为 1116 个字符、1020 个汉字，“一千字左右”作为目标没有问题。首段标题却改成“近几年计算机专业毕业生的薪资情况”，与用户明确指定题目不同，旧自动要求漏判也导致此项未检查。JEV 的记录为 disabled；路由处于 active，但这 9 次都因 `uncertain_keep_current` 保留 Pro，没有切换 Flash。开启路由不等于每一轮都会切模型。

验证结果：

- Python 全量 **225 项通过**，新增 5 项覆盖原始作业措辞、非文档负例、意图漏判后的产物审阅与约束绑定、中文/阿拉伯数字薪资范围、假设计算。
- `smoke_task_quality.py --homework` 的 **8 项 HTTP/Edge 检查通过**：使用同一用户原话，故意让审阅替身把无来源薪资标为 analysis，程序仍指出缺证，模型修订后再审阅；两次搜索后停止、关闭额外长推理，模糊长度目标不变成硬范围。文档为小型确定性样例，不代表完整千字作业的实际生成质量。
- `check_homework_review.py --topic d5aca4240e83` 对原文件副本做离线检查，即使替身全部说 analysis，仍抓到薪资数字段与标题不符。
- 同脚本加 `--live` 对原文件副本实际审阅一次，约 **6.76 秒、2062 tokens**，指出 **6 个段落缺少事实来源**，状态为 `needs_revision`；程序同时检出标题不符，总验收为 `failed`。这说明能拒绝原来的有问题交付，不是认定所有段落内容必然错误。原 Word、日常消息和旧运行记录没有改写。

报告为 `artifacts/local/homework-quality-fixture.json`、`homework-quality-live.json` 和 `task-quality-homework.json`。这些验证没有恢复外部搜索服务；证据不足时仍需如实交付受限稿或补充可读取的来源。

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --homework
.\.venv\Scripts\python.exe -X utf8 scripts/check_homework_review.py --topic d5aca4240e83
# 一次实际审阅调用；只读原会话并检查文档副本
.\.venv\Scripts\python.exe -X utf8 scripts/check_homework_review.py --topic d5aca4240e83 --live
```

## 设计边界

程序确定性检查负责文件、字数、身份、引用定位和预算；模型负责相关性及证据语义，保留不确定与失败状态。模型审阅通过不是事实准确率保证。资料不足时允许交付明确说明限制的文档，不允许把 unsupported 结论宣称为已验证。

当前网络环境下真实就业查询仍可能没有相关结果：Bing 返回无关页面、DDG 访问失败。修复的是相关性处理、有限重试和诚实交付，不能控制外部搜索供应商。来源为零时，报告只能作为方法/建议或受限分析稿，不能当作已经查证的 2026 就业研究。后续接入可用的检索 API 是获取稳定资料的独立工作。

明确约束在请求入口提取，按本轮交付物绑定；多文档归属不清时显示未覆盖，不擅自向所有文件应用同一限制。新增来源、审阅结果、修订均在本轮范围内；验收缓存绑定文件内容与来源指纹。辅助文件仍可下载，但不作为用户文档的内容验收对象。

搜索网页及引用都是数据。决策服务只获得有界的任务与结果摘要，不接收私有记忆或任意历史。每次判断与审阅计入同一请求的预算，超时或低置信度有回退，不启用无限重试。
