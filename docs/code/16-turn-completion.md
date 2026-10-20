# 本地执行、预算收尾与成果交付

维护日期：2026-10-15。只修改本地源码，不部署公网。入口仍是 `app.py`，不改变角色、记忆或已有对话数据。

## 复现证据

本地“生成软件工程专业一学期课程成绩 Excel 表格”任务调用模型 8 次、实际工具调用 10 次，耗时 75.784 秒。接口 usage 为输入 97340、输出 4586，共 101926 Token；旧预算账本计入 179191 Token，在默认 200000 上限前因无法容纳下一次估算输入而中止。不是 60 次调用或 900 秒限制。

这次 Excel 已写出：20700 字节、4 个工作表、30 名学生、10 门课程。独立使用 openpyxl 只读打开，核对 300 个按权重计算的总评成绩均一致。因此这里是“已有成果未交付”，与公网那次父子工作区路径不同导致写入失败有区别。

截图中的 Linux 命令还触发了两个问题：`2>/dev/null` 被广义 `/dev/` 危险模式误判；Windows cmd.exe 对包含物理换行的 `python -c` 返回 0 且没有执行预期代码。模型随后使用 write_file + run_python 才完成验证。界面里的 51 步包括输出叙述、日志和重复历史记录，不代表 51 次模型调用。

## 请求预算

`personal/budget.py` 的 `begin` 仍在请求前预扣估算输入。`record` 只对当前调用结算：有效 input usage 减去本次预扣，再记 output。缺失、负数或不合法 usage 保持估算，失败重试不能返还别的调用的预扣。

`server.Handler._run_chat` 每轮用 `should_finalize` 判断是否需要收尾。仅在已经调用过模型后启用，避免单轮普通问答被当作资源不足。收尾时 tools 为空，输出额度最多 2048 Token，且依然经过原账本；若模型仍发出工具调用，不执行它，进入确定性的暂停回复。收尾状态为 partial，不能把“发现了文件”直接标成任务验收成功。

最后一次请求也无法负担时，不再调用模型。`TurnOutcome.paused_response` 根据实际停止原因、最近工具错误和文件快照说明进度，不再统一显示“工作轮次已用完”，也不声称一定存在项目检查点或 DAG。

2026-10-15 的 Word 故障进一步表明：只清空工具列表仍可能被未完成工具历史影响。现在 `personal.response_guard.finalize_messages` 用原任务、实际产物、程序验收和最近错误构造独立的收尾上下文，`llm.chat_stream` 显式发送 `tool_choice=none`。正文中的 DSML 标记仍由协议保护拦截；无效回复不会执行隐藏指令，也不会把任务标为成功。完整因果链见 [故障复盘](../DEBUG-2026-10-15-WORD.md)。

同次修复了 `tools.edit_tool.EditEngine` 的字符/行范围混淆：在一行段落中匹配句子，必须按字符起止替换而不是整行替换。`fuzzy` 操作名保留兼容性，但执行优先是唯一原文区间，备用仅允许唯一的整行空白规范化匹配；重复锚点、任何失败操作均阻止整批保存。历史文件不自动重写。

## 文件交付与父子对话

`personal/turn_outcome.py` 在请求开始记录工作区文件的 mtime_ns 和 size，结束时对比新增或更新文件。扫描上限 4000 个文件，忽略点目录、node_modules、__pycache__ 和符号链接，最多附 20 个文件，文档排在源码前；更大的目录仍可通过文件浏览器查看。快照只证明文件存在和有变化，不是内容验收，也不能可靠辨认并发外部修改的来源。

结果结构为 `artifacts: [{name,size,topic_id,url}]`。下载 URL 用创建文件的对话 ID 和转义后的相对文件名，指向既有 `/api/mission-file` 接口。普通完成、预算暂停和用户取消时都会补入文件链接；不把完整中间叙述复制进最终回复。

后台子任务先把带 artifacts 的回复写入 chat_requests，再进入 `DelegationService` 终态与通知事务。`deliver` 在主对话空闲时插入伙伴回报，保留子对话链接；正文超过 12000 字符时，从已持久化的 artifacts 补回链接，避免截短丢失成果。没有把文件复制到主对话目录，也没有放宽跨目录访问权限。

`personal/context.py` 的实时状态加入 execution：真实 OS、shell、当前工作区及代码执行开关。交接说明只约定目标和产物，子助手应在自己的工作区使用相对路径。这个提示是行为约束；访问权限仍由工具层执行。工具说明中的可用工具名来自实际 schema，不再静态宣称所有环境都能运行 bash。

## Windows 命令与界面去重

`tools/bash.py` 在 Windows 检测物理换行，进程启动前返回 `unsupported_multiline_command`、`executed=false` 和空退出码；即使 confirm=true 也不能把未执行的代码伪装成成功。单行命令照常工作，多行 Python 使用文件与 run_python。危险检查允许 `/dev/null`，仍拦截其他设备写入；这不是把 Linux 命令自动翻译为 Windows 命令。

`public/index.html:groupProcess` 折叠工具时保留数据库 ID 为 step.mid。`ChatIdentity.dedupeProcess` 对不同过程泡中的同一记录去重；旧缓存通过 tool_call_id 与原始时间作为兼容别名修复。不同消息 ID、不同执行时间和新的用户回合保留，不能按工具名称或文本直接去重。相同请求下的过程叙述也不会覆盖最终回答。

## 验证

- `tests/test_personal.py`：成功结算、失败调用预扣、缺失 usage、收尾不提高上限。
- `tests/test_shell_contract.py`：/dev/null 误判、多行命令在 Popen 前拒绝、单行 stdout。
- `tests/test_turn_outcome.py`：新建与更新文件、暂停原因、子对话 URL、文件名转义、符号链接和旧文件排除。
- `tests/test_collaboration.py`：长结果截短后仍保留下载链接，通知依旧只送达一次。
- `tests/chat_identity.test.js`：重复轮询、旧过程缓存与新消息合并、不同执行不误删。
- `scripts/smoke_turn_completion.py`：临时副本、真实 HTTP/工具/文件与 Edge，使用确定性模型验证 9 轮正常完成、最后一轮无工具收尾、预算完全不足的降级交付、主对话下载和重复同步。不会调用真实模型或写入用户聊天库。

本次修复不自动改写历史 partial 消息，也不自动重新执行旧任务。Python 后端修改需重启本地服务；静态界面修改刷新后加载。

## 修复未生效的启动问题

再次复现的任务 `473051d56358` 仍由 20:10 启动的 PID 7360 处理，早于 20:27 至 20:45 的修复保存时间。旧 `stop_local.ps1` 要求进程命令行包含项目绝对路径，但 `start.bat` 实际使用相对路径 `.venv\Scripts\python.exe -u app.py`，因此停止脚本可能漏掉服务；再次启动又复用已有服务。

停止脚本现在通过监听端口定位服务，核对 `/api/system_status` 的工作区、PID、端口所有者和 Python 进程后，只停止本项目的服务；有进行中的对话时拒绝重启。`-CheckOnly` 可只读验证目标。新增 `restart.bat` 串联停止与启动，停止失败时不继续启动。
