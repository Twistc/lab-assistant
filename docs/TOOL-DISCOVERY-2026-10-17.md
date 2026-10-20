# 任务规划陷入工具发现循环：复盘与修复

维护日期：2026-10-17。范围为本地 Lab Assistant；不改公网实例、历史会话、模型凭据或上一轮提高的运行预算。

## 1. 原始故障与证据

用户要求规划学生成绩统计项目：准备 `students.csv` 和 `stats.py` 可并行，运行脚本生成 `report.md` 依赖前两步，核对与交付依赖第三步。本轮只登记任务图，等待用户说“开始执行”。

会话 `741c5c3311fc`，运行 `bb9529f9f060bb82ffa01aed49b3c055`。以只读方式检查 `data/intelligence.db` 的运行和事件、聊天记录及原始调用记录，脱敏摘要保存在 [incident.json](../artifacts/local/tool-capabilities-20261017/incident.json)。

| 可观察指标 | 故障运行 | 修复后真实复测 |
|---|---:|---:|
| 模型调用 | 17 | 3 |
| `discover_tools` | 7 | 0 |
| `restore_tool_result` | 9 | 0 |
| `create_task` | 0 | 1 |
| 已知输入 Token | 279261 | 38234 |
| 已知输出 Token | 8539 | 879 |
| 时间 | 126.427 秒后用户取消 | 请求预算计时 13.497 秒；HTTP 含读图 13.872 秒 |
| 结果 | 未建图 | 四步已登记，等待确认，没有生成交付文件 |

故障运行最后一次调用因取消没有完整 usage；287800 是已知 Token 合计，不是完整成本。复测使用同一需求文本和隔离的新数据库，不是严格控制历史上下文的统计 A/B，不能将本表换算成通用节省率或任务成功率。

故障运行实际使用 `deepseek-v4-pro`、路由 `strong`。Jev 事件为 `rules_sufficient`：规则已判定 `engineer/complex`，未调用外部 Jev。这次故障不能归因于廉价模型能力不足。

## 2. 根因链

1. `Requirements.document` 因需求提到“报告”而成立；旧 `Turn.request_tools` 把整个工程规划按单篇文档裁剪，最终只剩 21 个工具，删除了 `create_task/get_task_dag`。
2. 系统提示的“可直接使用工具”清单在裁剪前生成，仍声称 `create_task` 可以直接调用。文字能力声明与模型实际收到的参数 schema 矛盾。
3. `create_task` 是常驻工具，不在任何折叠分组；旧发现入口只能查分组；旧执行网关又拒绝常驻工具。模型无法通过备用路径得到参数并执行。
4. 每次发现返回一大组完整 schema，超过通用归档阈值后被压成预览。模型为找参数反复恢复分页，但这些分页根本不包含 `create_task`。
5. 没有对此类“不断发现工具而没有业务操作”的确定性停止条件，模型继续遍历无关分组。更高的总预算只会让这个错误路径运行更久。

模型反复检查、猜测入口是上述不一致的表现。只添加“不要循环”的提示不能修复缺失的调用路径。

## 3. 实现

### 工具能力契约

- `tools/capabilities.py` 为每个请求建立线程内的已授权内置工具目录，考虑工具启用配置、公共模式和角色记忆隔离；请求结束清理，避免线程复用时串用目录。
- `server._run_chat` 在所有工具筛选之后用 `sync_manifest` 生成清单。每次调用都与实际 schemas 一致；收尾调用的清单明确为空，调试事件记录 `tool_names`。
- `Turn.request_tools` 仅对非复杂、非纯规划的文档任务使用小清单。用户明确点名的工具保留，运行中消费的真实用户补充也参与匹配。
- `discover_tools(group=...)` 返回紧凑的名称/用途索引；`discover_tools(name=...)` 返回单个完整 schema，包括有权限但被场景裁剪的常驻工具。
- `execute_advanced_tool` 可以执行这些已授权工具；禁用工具和不允许跨角色使用的记忆工具仍不能通过网关访问，元工具不能递归转发。
- 发现结果作为执行元数据保留，不进入普通业务输出的分页归档；其余长工具输出的持久化和恢复保持原流程。

### 无进展停止

`Capabilities.lookup` 计数每个执行阶段的发现调用：连续第 7 次发现，或第 3 次重复相同查询，会返回 `tool_discovery_stalled`。无参数和非法参数调用也计数。正常成功的非发现操作可以开启新的阶段；失败操作和 `restore_tool_result` 不算进展。

主循环检测停止原因后进入现有无工具收尾路径，报告实际结果与未完成事项，以 `partial` 返回；不会装作完成，也不会用收尾再次启动发现工具。此机制针对工具发现循环，不宣称覆盖所有可能的 Agent 循环。

### 规划与执行分阶段

`Requirements.planning_only` 识别明确的“本轮只规划、等待确认、再执行”。这一阶段不要求生成未来的文档，`Turn.context` 明确当前阶段；同轮收到“开始执行”等确认后重新激活文件要求。`计划书/规划报告` 这种本轮明确需要产出的文档不会被误认为只建图。

这是有限文本解析和上下文约束，并不是一套能理解所有表达方式的通用授权状态机。

### 真实节点与依赖

`create_task(request, nodes=[...])` 支持由主模型一次提交明确步骤及依赖，例：

```json
{
  "request": "学生成绩统计项目；本轮只建图，等待确认",
  "nodes": [
    {"id": "data", "task": "准备 students.csv", "dependencies": []},
    {"id": "script", "task": "编写 stats.py", "dependencies": []},
    {"id": "run", "task": "运行脚本生成 report.md", "dependencies": ["data", "script"]},
    {"id": "check", "task": "核对与交付", "dependencies": ["run"]}
  ]
}
```

`task.planner.structured_plan` 在写库前验证 1～100 个节点、唯一 ID、非空说明、存在的依赖、无自依赖和无环。明确计划不会额外调用模型，也不会把可并行的起点强行串成一条链。

`TaskExecutor.init_task` 先创建节点，再把局部步骤 ID 映射成持久化 ID，同时保存边与调度依赖。修复旧逻辑中“只画了边、调度器却认为没有依赖”以及“依赖保存为 step_1 等不存在 ID”的问题。

兼容边界：只传 `request` 时仍保留旧三步骨架降级；当前 schema 提醒模型提供具体 `nodes`。已有会话的 DAG 继续复用，不擅自重建或覆盖。根容器不算业务步骤，X6 另补两条根容器到并行起点的展示连线。

## 4. 验证与过程记录

- 全量 Python 回归 317 项通过，其中本次新增 12 项能力/图依赖回归，覆盖筛选、真实清单、隐藏常驻工具恢复、禁用工具不可绕过、发现停止、非法查询、阶段切换、任务 ID 映射与非法图写入前拒绝。日志：[tool-capabilities-unit.log](../artifacts/local/tool-capabilities-unit.log)。
- `scripts/smoke_tool_capabilities.py` 使用真实 HTTP、工具分发、SQLite 和 Edge，模型由确定性桩替代：直接建图、隐藏常驻工具经发现/网关恢复、无进展停止三组通过；无进展场景第 8 次模型调用为无工具收尾。每次桩调用核对提示中的实际清单与 schemas 一致。记录：[http.json](../artifacts/local/tool-capabilities-20261017/http.json)。
- `scripts/smoke_tool_capabilities.py --live` 使用临时独立应用、当前本地模型配置和用户原始需求，限制 12 次调用 / 120000 Token / 150 秒。本次只消耗 3 次调用；工具轨迹为 `create_task → update_task_brief → 最终回复`。四个步骤均 pending，依赖数量为 `[0,0,2,1]`；无交付文件，等待确认。记录：[live.json](../artifacts/local/tool-capabilities-20261017/live.json)、[live.log](../artifacts/local/tool-capabilities-20261017/live.log)。
- Edge 实际点击会话标题，画布显示 1 个根节点 + 4 个步骤、3 条步骤间依赖，页面脚本错误为零；截图：[live-dag.png](../artifacts/local/tool-capabilities-20261017/live-dag.png)。
- `scripts/smoke_turn_completion.py` 六组现有 HTTP/Edge 检查通过：正常工具链及下载、预算末轮收尾、没有总结额度的暂停交付、截断恢复、子任务文件回报、历史同步去重。
- 过程中的失败也保留结论：首个 HTTP 测试错误地把 X6 的两条根节点展示边也计入业务依赖，调整测试为只统计四个业务节点间的边；负例发现“计划书”原先未进入文档识别，补齐识别并回归通过。一次 PowerShell 重定向命令返回 1，但 unittest 日志为 317 项 OK；后续使用 Python 内部写日志独立核对，317 项、0 failure、0 error，实际退出码 0。
- 源码地图与函数/接口/按钮索引已重新生成，233 个源文件的哈希、索引位置和本地文档链接检查通过。

复跑：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -p test_tool_capabilities.py -v
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_tool_capabilities.py
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_tool_capabilities.py --live
```

最后一条会调用已配置的真实模型；测试在隔离目录运行，结束清理临时配置，结果不包含凭据。未代替用户执行生成文件的后续阶段。

## 5. 交付状态与剩余边界

本地 9890 服务已重启，启动后健康检查通过，19 个原会话和 4 个研究任务的 ID/状态保持一致；重启前确认无运行中的对话、研究和后台交接。应用状态与预算回读记录见 [service.json](../artifacts/local/tool-capabilities-20261017/service.json)。原会话未清除，用户可开新对话重发原规划请求，点击会话标题检查任务图，确认后再发送“开始执行”。

保留本机 120 次调用 / 600000 Token / 1800 秒及初始工具循环 120 轮，上下文容量仍为 200000。没有把本次问题转化为降低全局预算。

本次真实模型样本为 1，不证明任意任务必然无循环；未来无进展模式仍需依据轨迹增补。没有重测外部 Jev 可用性或搜索网络，也未对公网部署做修改。复杂多文档需求、任意措辞的阶段约束和纯文本不产生工具的重复推理仍受各自的既有边界约束。
