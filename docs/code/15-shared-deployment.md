# lab助手：共享部署、首次访问与边界

产品中文名为 **lab助手**，英文名为 **Lab Assistant**。由 lxy 负责当前版本的开发与维护。存储键和本地目录属于运行配置。角色 ID、历史消息 ID 和浏览器主题不会因为改名而重建。

同时移除了基础 `tools/perspective.py` 身份提示中写死的作者用户名，避免新访客被默认认作开发者。身份信息以当前对话明确提供的信息为准；共享版还额外提醒模型不要把共享记忆中的姓名直接当作当前访客身份。

## 运行模式

`LAB_PUBLIC_MODE=1` 启用无账号的共享体验版。所有访问者共享同一个实例、角色、对话、文件、研究资料和记忆。角色记忆范围控制助手上下文，不是访客之间的隐私权限。任何能访问域名的人都能进入，不能描述为“只有好友可访问”。未启用该变量时保留本机个人版工具能力。

入口 `GET /api/app-info` 返回品牌、头像、新手指引版本、shared 和 shell_enabled。它不返回密钥。`Handler.do_GET/do_POST/do_DELETE` 在原路由前调用 `public_access.guard()`；POST JSON 解析后调用 `handle_body()`。未知管理接口默认关闭，不能只通过隐藏按钮实现限制。

## HTTP 与文件边界

`public_access.py` 中的 GET_APIS、POST_APIS 是显式开放表，保留聊天、角色、记忆、项目、后台交接、研究和工作区文件。模型密钥、外部模型源、任意目录浏览、工作区重设、代码执行、网页代理及调试原始日志不开放。

公开文件接口不进入基础任意路径处理分支：先验证 topic_id 真实存在，再固定到 `data/missions/<topic_id>/workspace`。`Path.resolve()` 加 `is_relative_to()` 检查真实路径，拒绝 `../`、相邻同前缀目录和跳出工作区的符号链接。上传文件名不能包含目录，下载用 attachment 和 nosniff，避免上传 HTML 在站点源内执行。附件进入模型前同样验证路径。单文件最多 8 MB、HTTP 请求最多 12 MB、单次消息最多 30000 字符、附件最多 10 个；HTTP 上传路径对单个对话执行 64 MB 容量检查。

静态文件路径也采用真实目录归属检查。JSON 结果使用 no-store；共享版取消原先的通配跨域响应头，对 API 校验 Origin、Sec-Fetch-Site、传输类型与长度。公开页面允许从外部聊天或网站点击链接进入，不会把正常跨站导航误判成跨站 API 操作。没有 Origin 的 API 客户端仍可访问已开放接口，这是无登录共享产品的预期行为。

## 模型工具与成本

工具允许表同时用于暴露 schema 和 `tools.registry.execute_tool()` 执行入口。折叠工具最终仍进入 execute_tool，因此不能借 `execute_advanced_tool` 调用 bash、run_python、MCP 或热重载。公开版允许写出代码与文档、阅读和修改工作区文件，但不运行系统命令或代码测试。浏览器端和模型提示均说明这个区别。

`reserve_model_call()` 在每次实际网络尝试前，以 SQLite `BEGIN IMMEDIATE` 原子预留日额度。聊天、子任务、研究和重试合并计数。`data/public_usage.db` 使用 UTC 日期，默认每天最多 300 次调用、3000000 预算单位；预算单位为序列化输入的 UTF-8 字节数加最大输出 Token，刻意保守，不是模型精确 Token 数或人民币账单上限。失败不退款，进程重启不清零。`LAB_DAILY_CALLS`、`LAB_DAILY_TOKENS` 可在服务配置中调整。

部署配置把个人单次预算设为 20 次调用、90000 Token、600 秒；研究为 12 次调用、60000 Token、600 秒。时间限制仍在调用边界检查，不保证精确到秒强制终止。服务器限制内存、进程数和 CPU，Nginx 对请求和聊天入口限流。额度限制不能替代认证，也不承诺抵御分布式滥用。

## 新手指引与头像

个人助手默认使用白色主题。`public/index.html` 在 head 内读取兼容键 `lab_assistant_theme`，并在正文渲染前设置主题变量，避免首次加载闪过黑色背景；已保存的黑色、灰色或白色选择会保留。缺失、无效或无法读取本地设置时回退到白色。

`public/onboarding.js` 创建原生 dialog：认识角色 → 选角色与异步协作 → 记忆和项目 → 研究与文件成果。`onboarding.css` 使用与研究工作台一致的浅色、绿色风格，并适配窄屏。

| 控件 | 处理逻辑 |
|---|---|
| 首次访问 | 读取 app-info；检查 `lab-assistant:onboarding:v1`；没有已打开的其他 dialog 时展示 |
| 下一步 / 上一步 | 更新当前步骤，重绘内容并移动键盘焦点到标题 |
| 开始体验 / 稍后再看 / Escape | 关闭对话框并写入浏览器本地完成标记，恢复原焦点 |
| 顶部新手指引 | 不论本地标记如何都可重新打开；个人助手与研究页都有入口 |
| 跨标签完成 | storage 事件同步关闭仍打开的首次访问指引 |

完成标记只保存在当前浏览器，不写共享数据库；一个朋友完成不会让另一个朋友看不到指引。没有账号，因此换浏览器或清除站点数据后会再次显示。脚本加载失败不阻塞聊天。

个人助手的过程气泡原先使用 `/icon.png`，最终答案使用 `/assistant-avatar.jpg`；现在二者统一使用后者，并统一裁切位置。该文件与用户提供的图片 SHA-256 一致。用户自身头像设置独立，不会被此修复覆盖。

## 服务器结构与维护

```text
HTTPS deployment.example.com
  Nginx :443（证书、限流、长请求代理）
    → 127.0.0.1:9890（单进程 ThreadingHTTPServer）
      → 聊天 / 两个后台协作线程 / 研究线程池
      → data → /var/lib/lab-assistant
      → DeepSeek API
```

代码位于 `/opt/lab-assistant/releases/<release>`，current 符号链接指向运行版本；Python 环境在 `/opt/lab-assistant/venv`。配置密钥在 `/etc/lab-assistant/model_config.json`，仅 root 和专用服务账号可读。上传包按源码目录和扩展名筛选，不包括本机 data、日志、虚拟环境和私人聊天。服务账号不能登录系统、不能修改应用代码与模型配置。配置文件内容不应出现在日志或版本库。

`deploy/lab-assistant.service` 使用专用系统账号、ProtectSystem、ProtectHome、NoNewPrivileges 和资源上限。工作数据单独持久化。当前执行状态包含进程内锁、取消事件和问题对象，应保持一个应用进程；不能直接多进程负载均衡共享同一数据目录。

`deploy/nginx.conf` 将 HTTP 重定向到 HTTPS，保留 ACME 验证路径；开启 HTTP/2 与 JS/CSS/JSON gzip 压缩。`deploy/proxy.conf` 为长聊天请求设置 1200 秒代理等待、关闭代理缓冲。Nginx 把 HEAD 的后端请求方法映射为 GET，并按 HTTP 语义向客户端省略响应体，解决后端仅实现 GET 导致 HEAD 返回 501 的问题。旧个人主页保留在 `/homepage/`。Certbot 定时续期并在续期后 reload Nginx。

常用命令：

```bash
systemctl status lab-assistant
journalctl -u lab-assistant -n 100 --no-pager
systemctl restart lab-assistant
nginx -t
systemctl status certbot.timer
```

部署脚本 `deploy/deploy.py stage --release <name>` 只上传；`install` 才安装和切换。脚本只在 SSH 连接阶段自动重试，不自动重放已经开始的远程命令。上线前备份 Nginx 配置；服务未就绪时不切换 Nginx。已有数据目录不会被上传覆盖。

## 验证与已知边界

- `tests/test_public_access.py`：管理 API、请求长度、跨域、路径穿越、符号链接、上传下载、附件校验、嵌套工具、并发日额度和本机模式。
- `scripts/smoke_shared.py`：真实 HTTP 与 Edge，验证首次访问、完成标记、手动重开、头像、上传下载、角色入口、研究导航、手机布局及 JS 错误；`--url https://deployment.example.com` 检查部署站点，不自动创建聊天或消耗模型额度。
- `scripts/smoke_collaboration.py` 可在 `LAB_PUBLIC_MODE=1` 下覆盖共享版后台协作和消息竞态。
- `scripts/smoke_chat_delivery.py` 覆盖重复问候、刷新、断线重试、其他客户端发送和切换对话。

这是一份有限范围的部署加固和功能验收，不是完整渗透测试。没有多用户隐私隔离；公共信息可能被其他访客修改。文件容量检查不是文件系统级磁盘配额；需要按实际使用量清理和备份。工程角色可以生成和审阅代码，公网版暂不提供代码执行沙箱。
