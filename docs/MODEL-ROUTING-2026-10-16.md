# Jev 与三档模型接入

2026-10-16，本地实现与验证。开发者：lxy。

## 当前可用状态

本地服务已通过正规 `restart.bat` 重启，进程 PID 19708、健康接口 HTTP 200。用户后续提供百炼 Key，智能配置更新到 revision 6，下一轮自动生效，无需再重启。原有 18 个对话、4 个研究任务保留；真实任务验收使用临时副本，未写入用户日常会话。

| 层次 | 当前配置 | 实际状态 |
|---|---|---|
| 有限判断 | `jev-1.13.0`，TypeSafe | 配置已开启；最新基本复测两次真实调用成功（666/961 ms），此前 HTTP 451 失败证据保留，异常时自动回退 |
| 低成本生成 | `qwen3.7-flash`，百炼北京兼容 API | 用户 Key 已保存，真实问答、结构化 JSON、工具调用与跨模型接续均通过 |
| 普通执行 | `deepseek-flash` | 复用现有 DeepSeek 配置；真实问答和文件工具调用验证 |
| 复杂执行/审阅 | `deepseek-v4-pro` | 复用现有 DeepSeek 配置；真实故障恢复及 Word 审阅验证 |

这里的“低成本”是用途和价格定位，不声明 Flash 的参数量是 4B/7B。没有下载本地模型；千问现已完成真实接口验证。

## 凭据配置

用户已经提供可访问 `qwen3.7-flash` 的**阿里云百炼北京地域 API Key**，已读取指定文件并通过本地配置 API 保存，无需再提供其他字段。以后可在“智能策略 → 策略配置 → 低成本模型（可选）”更换 Key。保存后从下一轮请求生效，输入框重新显示空白是凭据脱敏，页面会标明已配置。

也可使用 `DASHSCOPE_API_KEY` 环境变量；环境变量需由启动服务的进程继承。Jev 与 DeepSeek 的凭据已经有了，不需要再提供。百炼 Key 失效或接口异常时自动回退 DeepSeek；原默认主模型不变。此前 Jev 异常来自供应商地域限制，不是缺少百炼配置；最新基本复测恢复成功，未尝试绕过地域限制。

本地运行地址：`http://127.0.0.1:9890`。以后启动运行项目根目录 `start.bat`，需要重新加载代码时用 `restart.bat`。本次已重启，不要求用户再操作一次。公网实例没有更新。

## 路由规则与可靠性

1. `Turn.analyze` 对规则明确的任务记录 `rules_sufficient`，例如问候不再额外请求 Jev。不确定时才请求 Jev；低置信、缺凭据、超时或响应异常保留原判断。Jev 默认 3 秒超时，不生成正文、不执行工具、不替用户确认派工。
2. 简单请求和独立摘要可选 economy；普通文档使用 fast；复杂任务和审阅使用 strong；信息不足的普通聊天保留主模型。已有工具历史不交给 economy。研究仍使用自己的阶段和质量流程。
3. 选择前验证凭据、工具/图片/JSON 能力、上下文容量与工具调用/结果配对。economy 不可用先回退 fast；其他候选不可用保留原模型。执行记录中的 `fallbacks` 给出具体原因。
4. 可选档位连接阶段不原地重试；economy 的连接/读取超时为 30 秒。一次 economy API 失败后下次用 fast，进一步失败或工具失败升 strong；失败档位在本请求排除。聊天继续遵循原最多两次无输出重试，研究摘要最多三个调用，全部计入原预算。30 秒不是严格总流式墙钟上限，整体时间仍由原任务预算控制。
5. 只在没有正文和工具调用产出时自动重试调用。已经执行的工具、副作用和已经流出的正文不整轮重放。收尾阶段的无输出故障也能在结束分支前回退。
6. `llm.generation_options` 区分 DeepSeek `thinking` 与千问 `enable_thinking`；`wire_messages` 保留工具配对并移除不适用的推理字段。不同供应商和地址不继承主 Key、额外请求头。千问预设按钮清除原候选密钥，用户新输入的 Key 正常覆盖。
7. 结构化研究调用在确认 JSON、内容非空和正常长度后才记成功；失败 usage 仍计入预算。审阅始终使用强档，不因便宜模型可用而降档。

## 修改入口

| 文件 | 实际改动 |
|---|---|
| `intelligence/config.py`、`intelligence_config.example.json` | economy 字段、旧配置补齐、校验、独立凭据遮蔽与保存、千问空 Key 模板 |
| `intelligence/router.py` | 候选顺序、能力/凭据回退、失败排除、32K 价格区间保护 |
| `intelligence/runtime.py` | 规则明确时省略 Jev，常规文档档位，记录失败模型 |
| `llm.py` | 共用供应商参数、消息适配、可选调用超时和连接重试次数 |
| `research/model.py` | 非流式协议一致、跨档有限恢复、坏 JSON/空响应计费与回退 |
| `server.py` | 新档进入聊天回退；收尾故障在退出前恢复 |
| `public/intelligence.js` | 低成本设置、千问预设、密钥状态、回退原因；兼容仍未重启的旧配置接口 |
| `tests/test_model_routing.py` | 新增 14 项正常/异常边界回归 |
| `scripts/smoke_intelligence.py` | HTTP 故障升级、界面保存、预设替换密钥回归 |
| `scripts/smoke_live_routing.py` | 可复现的真实 Jev/DeepSeek 隔离问答及 Word 任务 |

## 实际验证

- 全量 **293 项 Python 测试通过**。首次全量发现两个旧测试配置缺少新增超时属性，补默认值后重新全量通过。日志：`artifacts/local/model-routing-regression.log`。
- 智能策略 **7 组 HTTP/Edge 检查通过**：无配置兼容、实际路由记录、缺 Key 回退、连续 API 失败升级、并发/幂等、真实 Excel 修复、Jev 协议失败回退、配置凭据保存与角色隔离等按 7 组断言记录；模型返回使用明确的替身。报告：`artifacts/local/intelligence-smoke.json`。
- 原收尾 **6 组 HTTP/Edge 检查通过**：预算停止、工具链、下载、后台协作与历史同步。报告：`artifacts/local/turn-completion.json`。
- 三个**真实模型**隔离任务通过：问候 2.54 秒，建议请求 3.04 秒，Word 17.58 秒。这是各一个固定样本，不代表平均延迟或成功率。
- 建议请求实际 Jev 返回耗时 864 ms，角色 general 置信度 0.91、难度 simple 置信度 1.0；正文由 Flash 生成。
- Word 首次 Flash 返回无效工具参数 JSON，程序拒绝执行并返回错误；下一步升级 Pro，重新生成成功，原题、300 字上限、三条建议、Word 可读和强模型审阅均通过。最终有 176 个非空白字符、151 个汉字（含标题），1 次语义审阅。这说明恢复路径生效，不是所有模型输出都无错误。
- 正式本地服务只读页面检查：Jev 开关已开、低成本预设已加载、密钥输入框空白；桌面及 390px 移动宽度无横向溢出、无页面脚本异常。记录：`model-routing-local-ready.json`、`model-routing-live-ui.json` 和两张配置页面截图。

真实任务原始回执、模型路由、工具调用、文件和验收记录均在 `artifacts/local/model-routing-live-20261016/`。Jev 复核的旧证据和本次失败步骤保留，没有用重复生成覆盖失败记录。

复现命令，在项目目录执行：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_intelligence.py
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_turn_completion.py
# 下面会真实调用配置的付费接口；每次使用新的 label，避免覆盖记录。
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_live_routing.py --live --label model-routing-check-new
```

## 用户提供百炼 Key 后的补充实测

- 最小真实千问请求 HTTP 200，返回 `OK`，517 ms、18 Token；凭据只写入忽略的本地配置，没有出现在模板、报告和接口回显。
- 隔离问候明确选中 `economy / dashscope / qwen3.7-flash`，2.04 秒完成；三条用户任务均 `done`，Word 格式、题目、长度和强模型审阅通过，本轮没有无效工具参数。
- 使用项目真实流式适配器，千问正确调用 `add(a=19,b=23)`；完整工具消息交给 DeepSeek Flash，最终回复包含 42。独立 JSON 调用返回可解析的 `{"answer":42}`。证据：`artifacts/local/qwen-protocol-live-20261016.json`。
- Jev 本次两条任务与单独复查都返回 HTTP 451。服务端 JSON 明确为 `Typesafe is not available in your region.`；系统保留规则判断并继续生成，所有用户任务完成。严格验收脚本的 `jev_returned` 断言因此失败，**没有把整套实测标成全通过**，也没有覆盖之前的成功记录。
- 原始记录：`artifacts/local/qwen-routing-live-20261016/`、`qwen-key-preflight-20261016.json`、`jev-after-qwen-recheck-20261016.json`、`jev-service-diagnostic-after-qwen.json`。当前不需要更多 Key；Jev 服务能否在当前地域恢复可用属于外部条件。

## 尚未验证与边界

后续基本复测（同日）：293 项 Python、19 组 HTTP/Edge 和三个真实模型案例全部通过；Jev 两次调用成功，Word 初稿字数超限被验收拦截，修订后文件检查与 Pro 审阅通过。正式页面桌面/移动只读检查正常。完整记录见 [基本复测报告](BASIC-RECHECK-2026-10-16.md)，原始记录为 `artifacts/local/basic-recheck-live-20261016/`。该轮未修改产品代码，未覆盖此前任何成功或失败证据。

千问真实可用性及少量中文问答、JSON、工具样本已经验证；没有大规模质量评测或账单核对。配置的输入 0.2、输出 0.8 元/百万 Token 是当日北京地域输入不超过 32K 的标价；实际超过该区间显示未知。DeepSeek 分时与缓存价格未硬写成统一单价，Jev 无配置报价时也显示未知，不把未知算免费。

未进行大样本质量/成本对照，不能据此宣称节约百分比、分类准确率或生产可用性。用户原有外部搜索的验证码/网络限制、可选本地 embedding 和 Ollama 未配置的问题不由这次模型路由消除；主模型问答、文件工具与 BM25 路径仍可运行。
