# 本地基本功能复测

日期：2026-10-16。范围：lab助手本地实例、隔离副本中的自动化回归和少量真实模型任务。结论：本轮覆盖的基本流程全部通过，没有发现新增阻断性产品缺陷。

## 运行状态

- 本地地址：`http://127.0.0.1:9890`；健康接口 HTTP 200，PID 19708，`bridge_ready=true`。
- 智能策略 revision 6，路由 `active`；economy 为 `qwen3.7-flash`，fast 为 `deepseek-flash`，strong 为 `deepseek-v4-pro`；Jev 已启用。
- 正式实例仍有 18 个对话、4 个研究任务，没有运行中的正式任务。本轮未重启服务、未改配置；写入测试使用隔离副本，正式页面检查拦截 API 写请求。

## 自动化回归

| 检查 | 实际结果 | 主要覆盖 | 证据 |
|---|---|---|---|
| Python 全量 | 293 项通过，44.046 秒，退出码 0 | 配置、执行、工具、记忆、研究等现有回归 | `artifacts/local/basic-recheck-20261016-python.log` |
| 智能策略 HTTP/Edge | 7 组通过 | 缺凭据回退、economy→fast→strong 故障升级、共享预算、并发隔离、Excel 修复、幂等、Jev 异常回退、配置脱敏 | `artifacts/local/intelligence-smoke.json` |
| 聊天 HTTP/Edge | 8 组通过 | 连续相同问候、刷新与切换历史、重试回放、丢失响应恢复、并发插话、无 JS 异常 | `artifacts/eval/chat_delivery_fixture.json` |
| 个人助手 HTTP/Edge | 4 组通过 | 记忆新增/编辑/历史/停用、项目保存与新会话关联、研究页返回原会话、静态依赖、桌面/移动布局 | `artifacts/local/personal-ui-acceptance.json` |

上述 19 组 HTTP/Edge 检查使用确定性模型替身，并实际运行接口、浏览器及相关工具，不代表 19 组真实模型质量测试。Python 日志中的 `NativeCommandError` 是 PowerShell 包装 unittest 标准错误流产生的记录；实际结果为 `Ran 293 tests`、`OK`，进程退出码 0。

## 真实模型任务

通过真实凭据，在隔离副本完成以下三个任务，全部断言通过。原始结果、执行记录、生成文件和服务日志位于 `artifacts/local/basic-recheck-live-20261016/`。

| 案例 | 实际调用 | 结果 |
|---|---|---|
| 简单问候 | 规则明确而跳过 Jev；千问生成回复 | `done`，2.53 秒 |
| 建议请求 | Jev 成功返回，耗时 666 ms；千问生成回复 | `done`，2.53 秒 |
| Word《学习计划》，300 字以内、三条建议 | Jev 成功返回，耗时 961 ms；Flash 生成和修改，Pro 审阅 | `done`，15.57 秒 |

Word 初稿为 317 个非空白字符，超出 300 上限，`delivery_check` 明确拒绝。助手据此修改并再次检查，最终文件为 142 个非空白字符、119 个汉字（含标题），`contract_pass`，强模型语义审阅通过。执行链为 `write_document → delivery_check → write_document → delivery_check → 最终交付`；没有无效工具参数、供应商接口错误、协议标记泄漏或调用死循环。这证明本案例的验收反馈与修订链生效，不能描述为初稿一次合格，也不能把模型审阅当作独立事实核验。

上述时间均为单个样本的端到端耗时，不是平均性能。Jev 在本轮两次调用成功；上一阶段曾返回 HTTP 451（服务明确提示地域不可用），旧证据仍保留于 `artifacts/local/qwen-routing-live-20261016/` 及相关诊断文件。本次结果不能保证服务持续可用，原有规则回退继续保留。

## 正式页面只读检查

个人助手、研究平台均返回 HTTP 200；Edge 桌面 1440×1050 与移动 390×844 检查没有 JS 异常或横向溢出。当前会话状态和协作接口正常；智能策略显示千问、Jev 已配置，密钥输入保持脱敏；研究设置仍使用 DeepSeek Pro。记录和截图位于 `artifacts/local/basic-recheck-ui-20261016/`。

临时浏览器检查最初在对话异步加载完成前点击策略入口，出现等待超时；仅修正本地测试辅助脚本，等待当前对话加载完成后再检查，随后通过。此项是测试等待条件修正，没有改动产品 UI。

## 本轮修改与边界

本轮只新增测试记录、更新当前状态文档，并保存本地测试辅助脚本；没有改动产品实现代码、正式配置或用户会话。无需为本轮文档更新重启。

本轮没有重新执行联网搜索稳定性测试、所有复杂研究任务、全部外部工具或高并发压力测试。外部搜索此前的网络/验证码限制，以及可选本地 embedding 未配置，不能据此宣称已解决。本轮真实 Word 是无需外部资料的通用建议任务。

基本测试已收敛，无待修复的新阻断项。后续若验证联网事实报告，应单独记录搜索供应商实际响应、来源证据与事实审阅结果；不将本轮的文件格式/长度通过外推为实时资料质量保证。

## 复现

在项目目录执行：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_intelligence.py
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_chat_delivery.py
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_personal.py
# 真实调用配置的付费接口；使用新的 label 保留原始记录。
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_live_routing.py --live --label basic-recheck-new
```
