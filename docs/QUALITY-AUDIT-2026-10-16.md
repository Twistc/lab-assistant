# 本地产品质量审查与修复

开发者：lxy。日期：2026-10-16。范围为本地 lab助手的聊天、角色、交付、研究与设置。实验使用独立应用副本和数据库；未改写用户历史，也未部署公网。维护进度见 [进度记录](QUALITY-PROGRESS-2026-10-16.md)。

本报告记录第一阶段工程审查。用户随后指出真实写作覆盖不足，已追加 27 个真实生成/修改请求及针对性修复；当前 Python 全量为 260 项，最终小范围修订相关 44 项通过。真实写作中出现的失败、自动审阅漏判与未验证边界统一见 [真实写作审查](LIVE-WRITING-AUDIT-2026-10-16.md)，不要把下文工程回归数量当作真实写作成功次数。

## 实际复现的缺陷

| 触发条件 | 修复前行为与根因 | 当前实现 |
|---|---|---|
| 给新建对话接口发送损坏 JSON / 非 UTF-8 | 解析异常被吞掉，替换为 `{}`，返回 200 并创建空对话 | `Handler._read_json_body` 严格解析；分发前返回 400，合法空对象仍兼容 |
| 错误、负数或过大的 Content-Length | 研究接口转换整数发生未捕获异常；没有统一读取边界 | `RequestBodyError` 统一错误；长度、传输方式、字节数检查；研究请求 12 MB、其他本地请求 64 MB；读取超时 15 秒 |
| 研究设置同时修改模型和无效预算 | 400 前模型已经保存；界面报错但实际配置变了 | `research.settings.save_settings` 先校验所有字段及范围，再保存；空 Key 保留原值 |
| 并发保存研究设置 | 共用 `.tmp` 文件，实测 3 请求中一个 500；可能丢失独立字段 | 共用 `_config_lock`，锁内读取、合并；唯一临时文件与替换；并发更新各自字段均保留 |
| 第一个配置保存后第二个文件写入失败 | 可留下只修改一半的配置 | `config_files.save_json_files` 全部暂存后替换，异常时恢复已替换文件；失败不清缓存 |
| 保存研究设置后切换模型 | 保存清空缓存；切换持锁调用 `get_model_config` 再次获取同一个不可重入锁，HTTP 超时 | 改为 `RLock`；模型保存也使用共享锁和原子单文件替换 |
| 删除模型 Key | `do_DELETE` 赋局部 `_model_config`，实际保存仍使用全局旧对象 | 显式更新全局缓存，保存结果与状态一致；损坏 DELETE 请求不删除配置 |
| 研究已提交 done，但 worker 尚未退出，此时取消 | `active` 仍有任务，cancel 无条件写 cancelling，后面无人收尾 | `Store.request_cancel` 事务条件更新，只更新 queued/running/cancelling，保留已提交终态 |
| 研究引擎在读取设置时异常 | 异常发生在引擎 try/finally 之前，Future 失败但任务停留 queued | Service worker 兜底 `fail_active_task`，仅把活动态转失败；排队取消在模型调用前检查 |
| 首次历史请求尚未返回就切换对话 | 旧请求被正确判为过期并返回 null，初始化仍读 `.messages`，覆盖新对话为错误页且加载计数未结束 | 初始化同时判空和核对视图序号；启动提示在 finally 结束；失败 HTTP 不当作空历史 |
| 项目虚拟环境运行应用，调用 Python 生成文件 | `run_python` 固定启动系统 `py`；新机器缺依赖，依赖检查和执行可能不在同一环境 | 普通源码运行用 `sys.executable`；shell 的 python 优先应用环境；requirements 补 python-docx |

取消和完成是并发操作：如果结果已经完成提交，取消返回完成状态是正确结果；不能为了响应按钮把终态写回处理中。配置保存采用异常回滚，**不是跨两个文件的断电事务**；测试覆盖普通写入失败，不声称可抵御任意磁盘故障。

## 验证证据

- 全量 Python：**233 项通过**，`artifacts/local/quality-unittest.log`；新增配置失败/写入回滚、任务完成取消交错、执行前异常、队列取消、Word/Excel 实际生成读取及解释器一致性检查。
- 前端 Node：**17 项通过**，消息身份合并、不同轮重复文本、过程/正文时序及人民币金额处理。
- 隔离 HTTP / Edge：**8 组通过**，`scripts/smoke_runtime_boundaries.py` → `artifacts/local/runtime-boundaries.json`。覆盖无效输入无写入、并发设置、缓存清空后切模型、Key 删除、初始对话切换；研究 UI 覆盖资料上传、刷新不中断、引文原文、导出、修改后 stale、继续核查 v2、取消、设置和删除来源。
- 角色界面：**11 组通过**，`companion-ui.json`，包含角色列表、草稿、归档、历史、任务卡收起/恢复、暗/白主题、390px 视口与研究返回。
- 文档质量：**8 组通过**，`task-quality-homework.json`，沿用真实薪资作业措辞，验证搜索停止、无来源不冒充事实、有限返工、审阅与复制/同步/刷新。
- 协作 **13 组**、智能策略 **6 组**：独立固定模型响应，报告分别为 `collaboration-fixture.json`、`intelligence-smoke.json`。JEV 使用本机协议替身，不是真实供应商可用性结果。
- 修改后聊天交付 **8 组**通过：连续四次同文问候、刷新/切换、同 ID 重试与载荷冲突、回执丢失后恢复、跨客户端同文消息、旧客户端及执行中插话。报告为 `artifacts/eval/chat_delivery_fixture.json`。
- 真实 DeepSeek 联动：`personal-live-acceptance.json` 的 **9 组业务检查通过**，无页面 JS 错误。真实聊天保存公共记忆和项目，新对话召回；实际写读工作区文件；聊天发起研究，缓存 73 秒的资料更新为 91 秒后旧报告过期，恢复后报告 `done`、`stale=0`、全部引用当前 v2。六次聊天共 13 次模型调用，研究首次与重跑累计 7 次调用；这是固定小案例，不是成功率基准。

真实联动脚本最后在 Windows 临时 SQLite 文件清理时报错，业务检查此前已经完成并保存。已为脚本添加退出后有限清理重试、优先移除临时配置、分别保存 live/UI 日志；另跑无付费 UI 4 组检查验证清理退出正常，没有把重复付费执行当作清理验证。

本地已在空闲时重启到本轮代码，地址 `http://127.0.0.1:9890`，原 17 个会话保留。日常页面需 Ctrl+F5 加载更新后的脚本。完整停止后仍使用根目录 `start.bat` 启动；新环境先运行 `setup.bat` 安装包括 Word 生成库的依赖。源码图谱校验覆盖 210 个源文件、3851 个符号。

复现命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 -m unittest discover -s tests -v
node --test tests/chat_identity.test.js tests/money.test.js
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_runtime_boundaries.py
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_task_quality.py --homework
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_companion_ui.py
# 真实供应商调用，使用隔离数据，会计费：
.\.venv\Scripts\python.exe -X utf8 scripts/smoke_personal.py --live
```

## 仍然存在的边界

外部搜索可能不可达或只给无关结果；程序能停止无效搜索并阻止缺证事实冒充已核实，但不能保证外部数据可获取。JEV 当前保持关闭，上次官方请求 HTTP 451；本轮未重新测试官方服务。模型生成与语义审阅都可能出错，固定测试通过不等于事实准确率。

验证对象是单机、本地共享使用的产品。未进行大规模负载、多进程持久队列、整机断电或打包 exe 的回归；冻结可执行程序仍按系统解释器回退，未声明已验证。此次没有改动公网实例。

自动审批检查拦截了删除以下本轮遗留临时副本的操作（包括后续缩小到指定配置文件的删除），理由仅为 `blocked by policy`，未提供更详细原因。主目录不受影响；它们可由用户在文件管理器清理，其中 personal 副本包含测试时复制的本地模型配置，文档不记录密钥内容：

- `C:\Users\Twist\AppData\Local\Temp\lab-runtime-boundaries-vf9qz3fr`
- `C:\Users\Twist\AppData\Local\Temp\lab-assistant-personal-acceptance-om47nri_`
