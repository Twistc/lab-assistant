# 伙伴导航与界面结构

维护日期：2026-10-11。本章对应本地 lab助手的伙伴侧栏和界面整理。

## 1. 设计与数据边界

导航层次是“主助手 → 专属伙伴 → 该伙伴的对话”。`general` 始终排在第一位，默认显示“日常伙伴 · 小圆”和“主助手”标识。工程、研究和轻事务伙伴在下方；自定义伙伴也进入相同结构。归档角色有历史时仍可查看，但不提供新建入口。

分组依据是既有的 `personal_topic_agents.agent_id`，不按名称或最近点击的伙伴猜测归属。没有旧绑定的历史仍属于 `general`。点击另一个伙伴只展开导航，不改变当前对话、角色记忆或后台任务。真正点击某条历史时，才调用原有 `switchTopic(topicId)`。

## 2. 代码职责

| 文件 | 核心职责 |
| --- | --- |
| `public/companion-sidebar.js` | 角色目录、对话分组、展开状态、滚动位置、主助手标识、按角色生成欢迎页 |
| `public/index.html` | 拉取对话，`renderTopics` 调用分组模块，`createTopicRow` 保留打开、重命名、删除、运行状态及费用展示 |
| `public/personal.js` | 顶部当前角色、主助手徽标与模块入口；原有状态刷新仍校验当前 `topic_id` |
| `public/agents.js` | 角色选择器与设置，主助手排序优先 |
| `public/workspace.css` | 白绿样式、伙伴卡片、阅读宽度、输入区、弹窗和手机布局 |
| `public/research.css` | 研究模块使用相同色板 |
| `public/onboarding.js` | 按伙伴展开记录和直接新建的引导文案 |
| `personal/agents.py` | 角色元数据、对话归属装饰与旧默认角色名称迁移 |

角色目录来自 `GET /api/personal/agents?include_archived=1`，因此没有对话的新角色也可见。对话来自 `GET /api/topics`，后端 `decorate_topics()` 提供 `agent_id`、名称、昵称和归档状态。角色接口暂时失败时，内置角色和对话自带元数据提供回退展示；原有对话不会因此丢失。

## 3. 点击后发生什么

| 控件 | 处理入口 | 核心行为 |
| --- | --- | --- |
| 伙伴标题 | `handleAction → toggle` | 更新 `expanded[agentId]`，保存浏览器状态，只展开/折叠该组 |
| 组内“新对话” | `handleAction → new` | `newTopic({agent_id: id})`，后端按指定角色创建并绑定，无需再次选择角色 |
| 顶部“＋” | 原有 `newTopic()` | 打开角色选择器 |
| 历史条目 | `createTopicRow → switchTopic` | 使用原有缓存、草稿和请求序号保护，切换到正确的对话 |
| 重命名 | `renameTopicItem` | 修改标题并刷新分组，不改角色归属 |
| 删除 | `deleteTopicItem` | 调用既有删除接口，删除当前项后优先切到同角色的其他对话 |
| 全局搜索 | 既有搜索处理器 | 搜索所有伙伴的标题和消息，结果显示所属角色；清空后恢复分组 |
| “管理”/“伙伴设置” | `PersonalAgents.openManager` | 打开原有角色管理，保存或归档后通过 `lab-assistant:roles-changed` 刷新目录 |
| 欢迎页建议 | `[data-starter]` 点击委托 | 仅在输入框为空时填入建议，不自动发送，不覆盖草稿 |

脚本加载顺序是 `agents.js → companion-sidebar.js → personal.js → collaboration.js → onboarding.js`。欢迎页由 `welcomeHTML(currentTopic)` 根据当前角色生成，实际发送仍走原有聊天运行时。

## 4. 状态与时序

- **展开状态**：`lab:companion-navigation:v1` 保存在 `localStorage`，内容为角色 ID 到布尔值的映射。真正切换当前对话时展开所属角色；后台刷新不强制展开用户刚刚折叠的组。
- **渲染去重**：签名包含角色目录、对话元数据、当前对话、展开状态及费用展示偏好。未改变时不重建 DOM。
- **滚动与焦点**：重建时恢复侧栏和每个伙伴历史区的滚动位置，并尽量保留伙伴按钮的键盘焦点。切回主助手时将其标题带回顶部；打开其他角色对话时保证相应入口可见。
- **目录并发**：`refreshProfiles()` 递增请求序号，旧响应不能覆盖新响应。搜索期间不以伙伴列表替换搜索结果。
- **消息并发**：本模块不创建新的消息轮询或模型循环。对话切换仍使用原有 `switchSeq` 等校验，后台协作仍由既有状态机管理。
- **窄屏手势**：顶部模块栏可以横向滚动，该区域不触发侧栏/文件面板手势；侧栏触摸开始时测量实际宽度，不再固定为 280px。

## 5. 名称迁移与主题

`initialize_agents()` 只在内置 `general` 的旧名称恰为“通用伙伴”、且没有其他角色占用“日常伙伴”名称时改名。迁移递增 `revision` 并保存角色历史快照，重复启动不会重复迁移。用户改过的名称保持原样，不复制记忆或重建对话。

白色主题仍是默认，主题变量在 `index.html` 的 `THEME_VARS.white`。`workspace.css` 使用同一组变量，不另外保存主题状态；黑色、灰色主题继续沿用原有选择。助手消息头像仍使用原有头像设置，伙伴图标只用于导航身份。

每个角色的历史区有最大高度并单独滚动，避免长期使用后一个角色占满整个侧栏。主助手卡片、顶部当前角色标识和欢迎页同时表达当前职责。研究工作台使用同一白绿配色，保留从当前对话进入和返回的关联。

## 6. 验证与复现

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_agents -q
.\.venv\Scripts\python.exe -X utf8 scripts\smoke_companion_ui.py
```

角色测试覆盖名称迁移、幂等性、自定义名称/冲突保护，以及既有的记忆隔离和交接行为。浏览器脚本在临时项目副本中启动真实 HTTP 服务，使用固定模型响应，覆盖分组、草稿、搜索、归档、自定义角色、键盘打开、重命名/删除、聊天、主题、手机侧栏与研究往返。不读取真实聊天库，不调用付费模型。

结果与截图位于 `artifacts/local/companion-ui.json` 和 `artifacts/local/companions-*.png`。这些检查验证本地界面与既有接口的衔接，不代表生产负载或多用户隔离测试。Python 名称迁移需要重启本地服务；静态页面更新后刷新即可加载。
