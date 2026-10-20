# 执行确认误识别与工具能力视图修复

日期：2026-10-17。项目：lxy 独立开发的 lab助手。接续 [执行编排审查](ORCHESTRATION-AUDIT-2026-10-17.md)。

## 1. 用户事故与根因

本地真实会话 `be55aa99c1a8` 已完成四步任务规划。第二条用户原文为：

> 开始执行刚才的任务，复用已经创建的任务图。
> 每个节点开始和完成时，分别调用 start_node、complete_node 更新状态。
> 实际运行脚本并核对结果，最后交付生成的文件。

运行 `b5214ccfcfe901054ce149488ba08f09` 的 `requirements` 仍记录 `planning_only=true`，数据库阶段仍为 `plan`。本轮有 6 次模型调用事件、9 次发现工具调用记录，未实际写文件或执行节点。发现计数到第七次后停止，同批剩余调用被拒绝。原始用户消息、工具结果和事件保存于 [incident.json](../artifacts/local/phase-transition-20261017/incident.json)。

问题链条如下：

1. 旧 `phase_request` 要求“开始执行”后必须接标点、空白或句末，正常宾语“刚才的任务”不满足。因此模型理解了执行要求，程序却仍处于规划阶段。
2. `start_node/complete_node` 确实已注册，但阶段过滤将其隐藏；发现入口统一返回“不存在或未授权”，丢失了“存在但暂受阶段限制”的原因。
3. 旧 `list_tools` 读取全局注册表，并把常驻工具称为“可直接调用”；其输出又因过长被归档。它与本轮实际 schema 不一致，进一步诱导模型反复查找。
4. 收尾调用没有传入实际停止码，快照默认还是 `budget_reserve`；模型据此给出“工具通路坏了、需恢复环境”等没有证据的归因。

这是上一轮修复的覆盖遗漏。上一轮真实用例只发送“开始执行”，证明了短指令的阶段切换，不能证明带宾语、礼貌前缀或多句补充也有效。停止阈值在这次事故中生效，但只能控制损失，不能解决错判的阶段。

## 2. 实现

- `intelligence.requirements.phase_request` 对当前真实用户消息按分句识别明确祈使表达，支持任务宾语、礼貌前缀、继续执行和按已有计划执行。先排除引号、代码和引用块，再区别问句、条件/历史描述、否定及明确暂停；同一消息有冲突时保留规划限制。仍是有限语法，不宣称任意自然语言都能理解。
- `execution_phase` 事件记录上一个阶段、当前识别信号、最终阶段和解析器版本。普通无阶段变动的请求不额外写该事件；等待阶段的追问也能看出为何没有解除。
- `tools.capabilities.lookup_definition` 分离请求授权与阶段可用性。已获授权但规划中受限的工具，发现与执行都返回同一个 `planning_only`，包含 `exists=true/phase/tool` 和可操作原因。未授权工具仍不泄露内部目录。
- `list_tools`、分组索引和系统工具清单共享请求目录。直接可用列表来自最近一次实际发送的 schema；另列可按需查询及阶段受限工具。工具目录属于执行元数据，不再拆成归档分页。
- `Capabilities.last_restriction` 保留最后一次阶段/权限限制。收尾快照传入实际停止码和阶段信息，明确不把“发现无进展”推断为工具缺失或环境损坏。

### 复测发现的审阅上下文缺口

完整任务实际推进后，固定数据的独立审阅探针又复现了“CSV 存在，但审阅只收到报告正文”的问题：20 行样本结果与班级均分被判缺少引用。原实现支持网页/资料证据，没有把同轮工作区输入传入审阅。报告原文声称脚本执行也不能替代真实执行记录。

新增 `intelligence/workspace_evidence.py`，只回读本轮产物清单内、工作区边界内的文件。文件清单附大小与哈希，有限大小的 CSV/JSON 作为 `workspace_data` 进入同一来源账本；报告本身不成为自己的支持证据。真实 `run_python` 的退出码、脚本路径及哈希进入执行快照，脚本随后改动时标为 `matches_current_file=false`，不将旧运行套给新版本。

审阅增加 `local_data` 类型，要求引用实际数据片段并核算样本结论。程序禁止用工作区样本作为 `external_fact` 的证据；需要现实资料的任务仍不能仅靠 local_data 通过。数据修改或删除、脚本修改、产物列表变化会改变审阅缓存依据。这是可追溯的模型审阅，不是通用数值证明器；本次评测的数学正确性另由独立脚本核算。

代码位置：[requirements.py](../intelligence/requirements.py)、[capabilities.py](../tools/capabilities.py)、[discover.py](../tools/discover.py)、[meta_tools.py](../tools/meta_tools.py)、[response_guard.py](../personal/response_guard.py)。

## 3. 回归与真实测试

新增 `tests/test_phase_transition.py`：正常指令及否定/问句/引用/条件表达、重启后的完整用户确认、工具发现限制原因、目录与实际 schema 一致、目录不归档、收尾原因保真。首批六个测试在修改前出现 12 个断言失败（含子用例），0 个运行异常，记录见 [before.log](../artifacts/local/phase-transition-20261017/before.log)。

最终全量 **352 项 Python 测试通过**。其中新增 7 项阶段/目录回归、4 项工作区证据回归和 5 项任务完成一致性回归。覆盖数据快照、执行记录、修改/删除失效、工作区边界、不得冒充外部事实、原子完成、重复完成幂等及旧任务文件备份同步。真实 HTTP 桩验证规划阻止写入、重启后继续等待、完整确认句实际写入、三次真实工具失败后按正确原因收尾；已有六组交付/浏览器回归、三组工具发现/建图 HTTP 与 Edge 显示回归通过。质量异常桩的六项检查通过，最终 partial 是其故意缺资料情形的预期结果。最终记录见 [unit-final.log](../artifacts/local/phase-transition-20261017/unit-final.log)、[http.json](../artifacts/local/phase-transition-20261017/http.json)，此前 351 项记录保留于 [unit.log](../artifacts/local/phase-transition-20261017/unit.log)。

### 真实模型学生成绩任务

隔离运行四步任务，使用与事故相同的完整执行确认句，先建图、实际重启、保持规划的追问、再确认执行。第一轮已实际调用 `start_node` 4 次、`complete_node` 4 次、`run_python` 3 次、`finish_task` 1 次，没有发现循环；生成 CSV、统计脚本、报告及辅助脚本。

但第一次完整复测最终状态为 **partial**，文档内容审阅未完成。执行阶段计费预算记录 21 次 / 325385 Token / 179.226 秒；不把节点执行成功写成全链路成功。保留 [首次未通过记录](../artifacts/local/phase-transition-20261017/first-live-partial/live.json)。首轮测试在验收断言失败前没有留存成品，不能据此独立确认数值正确；测试脚本已改为先保存失败现场的文件、审阅事件和任务图，再作断言。

后续独立审阅探针使用固定虚构数据，先发生一次 provider error，随后取得有效响应并复现缺数据引用；其 [修改前有效响应](../artifacts/local/phase-transition-20261017/review-probe-before.json) 为 needs_revision。补齐同轮数据后，[修改后响应](../artifacts/local/phase-transition-20261017/review-probe.json) 为 reviewed、0 项问题，单次审阅预算记录 6195 Token / 22.791 秒。前后使用相同固定报告与 CSV；这是一个可复现案例，不是一般审阅准确率。

完整复测的最新结果见 [second-live/live.json](../artifacts/local/phase-transition-20261017/second-live/live.json)。完整 Agent 运行和单独审阅检查分开记录，不混合计算成功率。

第二轮真实执行返回 **done**，报告审阅为 **reviewed**；复用原任务与节点 ID，实际调用 start_node 4 次、complete_node 4 次、run_python 2 次、bash 1 次、finish_task 1 次，没有循环停止事件。执行预算记录为 17 次 / 277588 Token / 243.754 秒。期间出现 WinError 10053 连接中断并由已有重试恢复，因此不将耗时差异解读为算法效率变化。

独立代码从保留的 CSV 重算了 20 人总分、均分，及语文/数学/英语班级均分 **79.90 / 79.25 / 79.80**，与报告一致；见 [独立核算](../artifacts/local/phase-transition-20261017/second-live/independent.json)、[CSV](../artifacts/local/phase-transition-20261017/second-live/live-students.csv)、[脚本](../artifacts/local/phase-transition-20261017/second-live/live-stats.py)、[报告](../artifacts/local/phase-transition-20261017/second-live/live-report.md)。

### 任务图根节点遗漏与最后的确定性回放

第二轮 Agent 的实际交付和内容审阅已通过，但完整测试脚本仍以失败退出：四个工作节点 done、task_instances.status=done，根节点却仍是 pending。旧 `TaskExecutor.finish_task` 只改总任务状态，依赖模型额外完成根节点；首轮模型恰好操作根节点不能证明程序保证一致性。

修复为 `DAG.complete_task` 在 SQLite `BEGIN IMMEDIATE` 事务内校验工作叶子全部完成、没有失败/受阻节点，再同步聚合节点、总任务与快照。快照失败会整体回滚；有未完成叶子时拒绝提前完成。重复完成不刷新完成时间、不重复记忆沉淀，并可修正旧版“任务 done / 根 pending”的记录。

用第二轮保留的真实图快照在新 SQLite 中执行同一修复路径：全部 5 个节点 done、原 ID 保持、快照一致、重复完成不触发额外完成副作用，见 [dag-replay.json](../artifacts/local/phase-transition-20261017/dag-replay.json)。未为这个确定性的状态修复再付费重跑整条模型任务；最终依据为第二轮真实文件/审阅结果 + 独立算术核对 + 原图回放 + 全量回归，不将第二轮测试脚本的原始失败抹掉。

### 本地历史任务核对与修复

交付核对时发现，用户原会话的任务 `efa6ce11fc8d` 后来已于本地时间 20:14:51 完成四个工作节点，工作区保有 `students.csv`、`stats.py` 和 `report.md`，但根节点仍为 pending。对已有文件独立重算 20 人总分/均分与班级均分 **82.20 / 85.45 / 84.30**，全部相符。这是用户原工作区的另一份数据，不与隔离第二轮的 79.90 / 79.25 / 79.80 混算。

补充回归发现，重复 `finish_task` 虽能修复数据库中的历史聚合节点，但提前返回会漏掉 `dag.json` 备份同步。新增用例修改前有 1 项断言失败，记录见 [legacy-file-before.log](../artifacts/local/phase-transition-20261017/legacy-file-before.log)；已在幂等返回前同步备份，并验证重复两次仍不重复记忆沉淀、不改原完成时间。

对原任务保存修复前记录后，使用同一 `DAG.complete_task` 路径修复并同步文件：5 个节点、数据库快照和文件备份一致，任务/节点 ID 及原完成时间保持。没有重新执行用户脚本或新建任务。核算和前后快照见 [legacy-reconciliation.json](../artifacts/local/phase-transition-20261017/legacy-reconciliation.json)。

## 4. 复跑与边界

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -p test_phase_transition.py -v
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_execution_contract.py --output artifacts/local/phase-transition-20261017
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_execution_contract.py --live --student-case --output artifacts/local/phase-transition-20261017
```

最后一条使用真实模型，每请求限 30 次 / 400000 Token / 300 秒，配置只存在于临时环境。独立算术检查从 CSV 重算每位学生的总分、均分和三科班级均分，对照实际报告；任务图检查比较原任务/节点 ID，防止重新建图假装复用。本文不据一个真实样本推断一般成功率、成本收益或并发稳定性。

## 5. 本地交付核对

最终代码已重启加载至 `http://127.0.0.1:9890`。健康检查 status=ok、bridge_ready=true，实际 HTTP 进程 PID 为 10000，工作目录仍是本项目。20 个会话 ID、当前会话、4 个研究任务及状态、委派状态计数均与重启前相同。原成绩统计任务的 5 个节点在重启后均为 done。

预算保留为每请求 120 次模型调用 / 600000 Token / 1800 秒；初始循环预算 120、上下文阈值 200000 保持。最后启动日志检查未发现 Traceback、ERROR、FATAL 或 Exception 匹配；这只是本次启动核对，不代表未来不会发生供应商或网络错误。重启前后选定字段及检查结果见 [service.json](../artifacts/local/phase-transition-20261017/service.json)。

源码图谱已重新生成并校验：242 个文件、4162 个符号、123 项工具声明、200 个 HTTP 分支。后续若出现新的失败，请保留对应 run_id 和工具执行事件，按实际阶段、能力限制原因、调用结果及产物验证继续定位。
