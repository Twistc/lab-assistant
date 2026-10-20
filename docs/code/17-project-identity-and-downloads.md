# 项目身份、旧文件记忆与下载文件名

项目：lab助手（Lab Assistant）；独立开发者：lxy；由 lxy 负责当前版本的开发与维护。维护日期：2026-10-10。

## 文件下载

本地 `/api/mission-file` 原先仅返回 `application/octet-stream`，没有 `Content-Disposition`。浏览器从接口路径推导下载名为 `mission-file`，丢失实际 Excel 文件的 `.xlsx` 扩展名；工作区内的文件本身并未丢失后缀。

`file_delivery.file_headers(path)` 统一生成本地与共享模式的 HTTP 头：正确的 Content-Type、ASCII 兼容文件名、RFC 5987 UTF-8 原名、nosniff 与 no-store。Excel/文档默认 attachment；图片、PDF 与音视频采用 inline，使既有预览继续可用。文件名只取最后一段，控制字符不进入原始 HTTP 头。此修改只更新本地源码，未发布服务器。

## 旧称呼的实际来源

用户询问本项目实习价值的本地对话 `62e52540eff7`，消息 195 至 209 记录了 system_status、目录读取、README.md、CHANGELOG.md、docs/TECHNICAL.md 和 docs/INTERVIEW.md 的读取。旧更新日志和目录名称未及时更新，模型混用了历史名称和当前身份，并把主 HTTP 后端错误地猜为 Flask。

这些文档在 `data/chat.db` 的 `file_crystals` 表中留下 51 条文件切片/摘要。公共、角色、项目记忆位于 `data/research.db` 的 `personal_memories`，本次没有发现包含旧项目称呼的活跃个人记忆。旧聊天在 `chat.db.messages`，完整工具输出在 `research.db.lab_outputs`；它们是历史执行证据，不应作为当前产品配置。

## 当前身份的读取链

开发者于 2026-10-10 确认：由 lxy 负责当前版本的开发与维护。`product.authorship` 固定提供这一事实，`product.code_source` 指向当前本地实现。`BASELINE.json` 记录当前项目身份和本地 Git 基线；技术说明按模块及源码位置展开。

`project_identity.py` 维护中文名、英文名、开发者、入口、框架、存储和检索方式。`personal/context.py` 的 `refresh_context` 在每次模型调用前将 product 事实注入系统上下文，所有角色共用，聚焦重组后也会重新注入。开发者 lxy 是产品归属，不代表当前访客的姓名。角色昵称与用户自定义角色性格独立保留。

`public_access.app_info` 从同一模块提供 name、english_name 和 developer。README、更新日志、技术文档、面试路线、桌面启动器和介绍页面使用当前品牌。底层兼容键与历史物理路径不承担产品命名职责；当前项目的开发归属以开发者确认的 product.authorship 为准。

更新文档后，对这些来源的旧文件晶体统一标记 stale，后续读取从当前文件重新切片。历史聊天与工具回执仍可追溯，模型必须依据当前 product 事实介绍项目。文件缓存失效前使用 SQLite backup 保存可恢复快照。

作者信息更正时，清理了 106 条已更新项目文档的文件晶体，将 6 条归档工具输出和 9 条聊天中的文件读取结果改为明确的缓存失效提示，保留原工具调用 ID。后续恢复这些缓存会要求重新读取本地文件。两份数据库与修改前文档已备份到 `artifacts/local/authorship-backup-20261010-001828/`，没有改动用户输入或业务任务文件。

## 判断项目能力

主服务入口 `app.py → server.py → http.server.ThreadingHTTPServer`；可选 `sync/sync_server.py` 可使用 Flask，不能据此概括主服务。研究检索采用 BM25，旧记忆模块另有可选向量能力。只阅读项目说明不能声称已经完整审查源码，项目评估要引用具体实现、测试与边界，不能保证面试结果。
