# Jev 复核与低成本模型路由建议

本文保留 2026-10-16 17:27 的复核与方案快照；当时没有修改配置。后续已按用户要求实现三档路由并启用 Jev，当前实现、验证和待填凭据见 [最新接入报告](MODEL-ROUTING-2026-10-16.md)。下文“当前/尚未”的表述均指该历史快照。

## Jev 当前结论

使用用户此前提供的密钥，请求官方 `https://api.typesafe.ai/v1/systemone`，`jev-1.13.0` 返回 HTTP 200，1128 ms，两个 choice 均通过现有门槛。随后使用项目实际 `intelligence.jev.decide` 和原有 3 秒超时，以完整 Unicode 输入复核：

| 输入 | 角色 / 难度 | 耗时 | 当前门槛 |
|---|---|---|---|
| 中文工程实现与测试请求 | engineer / complex | 1002 ms | 两项均 accepted |
| 中文原始报告研究请求 | researcher / complex | 1088 ms | 两项均 accepted |
| 中文问候 | general / simple | 791 ms | 两项均 accepted |

接口与项目适配器目前可用。早先 HTTP 451 是当时记录，不能继续用来断言当前不可用或密钥无效。当前正式配置仍为 `jev.enabled=false`，且配置与环境未提供 Jev 密钥；测试成功没有自动改变这个开关。

中间有一次测试工具自身的编码错误：PowerShell 将管道中的中文脚本文本替换成问号，导致 Jev 返回 uncertain。这不是产品对中文输入的真实结果，已撤回该判断。保留 `jev-adapter-recheck-20261016.json` 与 `jev-language-comparison-20261016.json` 供排查，但其中损坏的中文输入不得用于能力评价；修正后以转义构造输入，核对中文存在且没有问号替换，并记录 UTF-8 字节。

有效证据：[最小请求](../artifacts/local/jev-recheck-20261016.json)、[项目适配器 Unicode 复核](../artifacts/local/jev-unicode-recheck-20261016.json)。三个固定中文案例不代表分类准确率；[官方语言说明](https://docs.typesafe.ai/concepts/state)仍说明英文是主要训练语言，其他语言准确性需按实际任务评测。

## 当前路由缺口

正式配置 `routing=active`，fast 为 `deepseek-flash`，strong 为 `deepseek-v4-pro`。`router.select` 仍是 `current/fast/strong` 选择：不确定任务保留当前模型，复杂任务、审阅或失败升级到 strong。当前默认模型本来就是 Pro，所以启用路由不代表大部分请求都已经变便宜。

fast/strong 的输入、输出价格字段目前为空，账本无法据此核算成本差异；还没有第三个独立的超低成本槽。新增供应商需要独立 base_url、凭据、能力配置与协议适配，不能只改模型名并沿用 DeepSeek 的 Key。

## 优先方案：增加低成本档，保留普通执行和复杂任务档

| 层次 | 建议 | 使用范围 |
|---|---|---|
| 确定性程序 | 本地代码 | 文件检测、字数、明确按钮动作、格式与结构校验 |
| 决策 | Jev，可选且低置信回退 | 不明确意图/难度、候选相关性；不负责写正文和事实审阅 |
| 低成本生成 | 优先试验 `qwen3.7-flash` | 短改写、短摘要、结构化提取、简单问答，先限制短上下文 |
| 普通执行 | `deepseek-flash` | 常规工具调用、普通文件流程与中等任务 |
| 复杂执行/审阅 | `deepseek-v4-pro` | 工程规划、复杂研究、困难返工、关键内容审阅 |

这是后续方案，尚未配置或实测千问。先在隔离案例中验证 JSON、中文提取、工具调用、跨模型历史配对和故障升级，再放入正式路由。不要通过全局替换默认模型影响研究模块。便宜档失败应有限升级，而不是在弱模型上反复重试；在完整子任务边界切换，保留稳定调用链。每个步骤只传所需上下文，避免把完整历史发给一个很小的分类任务。

成本验收按整个任务的生成、审阅和失败重试合计，比较通过要求的结果，不能仅比较单价或单次输出速度。现有简单正则规则可确定的动作无需额外调用 Jev；Jev 可用也不表示每条消息都值得增加一次外部请求。

## 查询时的官方人民币价格

单位：元 / 百万 Token；未计输入缓存优惠、Batch、赠送额度。

| 模型 | 输入 | 输出 | 条件 |
|---|---:|---:|---|
| qwen3.7-flash | 0.2 | 0.8 | 百炼北京地域，单次输入不超过 32K |
| deepseek-flash | 1 / 2 | 4 / 8 | 空闲 / 高峰时段；输入为缓存未命中 |
| deepseek-v4-pro | 4.5 / 9 | 13.5 / 27 | 空闲 / 高峰时段；输入为缓存未命中 |

千问 3.7 Flash 在 32K–256K 档变为输入 0.6、输出 2.4；256K–1M 档为 1.2、4.8。因此低成本步骤应限制上下文，不能将短上下文价格直接套用到整个长任务。

同页较新的 `qwen3.8-flash` 为输入 0.8、输出 2.7，并不是这里最便宜的选择。便宜型号不等于已知参数规模的小模型，不能把 Flash 品牌当作 4B/7B 的证明。

价格来源：[DeepSeek](https://api-docs.deepseek.com/zh-cn/quick_start/pricing)、[阿里云百炼](https://help.aliyun.com/zh/model-studio/model-pricing)。[百炼 Function Calling 文档](https://help.aliyun.com/zh/model-studio/qwen-function-calling)列出 Qwen3.7-Flash 支持工具调用；这是供应商能力说明，本项目适配仍未实测。

本机为 RTX 3060 Laptop 6 GB、约 16 GB 内存。真正的小模型可另以 [Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)量化与短上下文做本地实验，但尚未安装、未测延迟/显存/工具稳定性，不作为目前默认部署建议。先采用云端低成本档，可减少个人开发阶段的运行维护负担。
