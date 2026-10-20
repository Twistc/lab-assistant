# 全量源码与符号索引

本文由 `scripts/build_code_atlas.py` 从当前工作区静态提取。链接定位当前源文件；生成日期不表示这些功能均已运行验收。


[返回导读](README.md) · [可搜索源码地图](atlas.html)

## api_logger.py

启动、HTTP、模型和外围基础设施；190 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:1>)。

依赖：`json`, `os`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:17>) |
| `set_enabled` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:33>) |
| `ApiLogger` | class | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:39>) |
| `ApiLogger.__init__` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:42>) |
| `ApiLogger._conn` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:49>) |
| `ApiLogger._ensure_schema` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:57>) |
| `ApiLogger.save_request` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:82>) |
| `ApiLogger.save_response` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:103>) |
| `ApiLogger.fetch_logs` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:124>) |
| `ApiLogger.count_logs` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:154>) |
| `get_logger` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:174>) |
| `save_raw_request` | function | [181](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:181>) |
| `save_raw_response` | function | [186](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:186>) |

## app.py

启动、HTTP、模型和外围基础设施；53 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/app.py:1>)。

依赖：`json`, `os`, `pathlib`, `research.engine`, `server`, `shutil`, `sys`, `threading`, `urllib.request`, `webbrowser`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/app.py:12>) |

## attention_metrics.py

启动、HTTP、模型和外围基础设施；315 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:1>)。

依赖：`json`, `math`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_live_usage` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:34>) |
| `invalidate_cache` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:41>) |
| `_est_tokens` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:54>) |
| `_get_token_limit` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:68>) |
| `m1_from_peak` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:82>) |
| `m1_work_memory_pct` | function | [95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:95>) |
| `m2_context_growth` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:128>) |
| `m3_memory_stock` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:157>) |
| `m4_task_discipline` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:172>) |
| `m5_book_usage` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:235>) |
| `composite` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:252>) |
| `compute_all` | function | [295](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/attention_metrics.py:295>) |

## config.py

启动、HTTP、模型和外围基础设施；64 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/config.py:1>)。

依赖：`os`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_env` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/config.py:12>) |

## config_files.py

启动、HTTP、模型和外围基础设施；49 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/config_files.py:1>)。

依赖：`json`, `os`, `pathlib`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_stage` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/config_files.py:12>) |
| `save_json_files` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/config_files.py:26>) |

## context_focus.py

启动、HTTP、模型和外围基础设施；108 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:1>)。

依赖：`json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `extract_title` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:37>) |
| `apply_focus_filter` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:42>) |
| `pressure_focus_level` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:61>) |
| `read_focus_state` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:74>) |
| `read_focus_state.integer` | function | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:75>) |
| `consume_focus_round` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/context_focus.py:100>) |

## crypto_utils.py

启动、HTTP、模型和外围基础设施；55 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:1>)。

依赖：`base64`, `cryptography.hazmat.primitives.ciphers.aead`, `json`, `os`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `init` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:11>) |
| `set_key_b64` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:22>) |
| `get_key_b64` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:33>) |
| `encrypt` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:38>) |
| `decrypt` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/crypto_utils.py:48>) |

## custom_providers.py

启动、HTTP、模型和外围基础设施；130 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:1>)。

依赖：`json`, `pathlib`, `threading`, `urllib.error`, `urllib.parse`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_all` | function | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:15>) |
| `get` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:23>) |
| `runtime_config` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:27>) |
| `public_list` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:37>) |
| `_save` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:47>) |
| `upsert` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:54>) |
| `remove` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:83>) |
| `probe` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:91>) |
| `query_balance` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/custom_providers.py:111>) |

## db.py

启动、HTTP、模型和外围基础设施；743 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:1>)。

依赖：`datetime`, `json`, `memory.msg_vectors`, `os`, `random`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `Database` | class | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:139>) |
| `Database.__init__` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:140>) |
| `Database.conn` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:166>) |
| `Database.close_thread` | function | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:170>) |
| `Database._get_conn` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:177>) |
| `Database._retry` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:195>) |
| `Database._execute` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:219>) |
| `Database._executemany` | function | [223](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:223>) |
| `Database._commit` | function | [227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:227>) |
| `Database._fetchall` | function | [231](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:231>) |
| `Database._fetchall._do` | function | [233](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:233>) |
| `Database._fetchone` | function | [238](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:238>) |
| `Database._fetchone._do` | function | [240](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:240>) |
| `Database._executescript` | function | [245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:245>) |
| `Database.create_topic` | function | [248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:248>) |
| `Database.get_topic` | function | [258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:258>) |
| `Database.list_topics` | function | [262](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:262>) |
| `Database._snippet` | function | [268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:268>) |
| `Database.search` | function | [280](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:280>) |
| `Database.search._slot` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:294>) |
| `Database.update_topic` | function | [360](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:360>) |
| `Database.rename_topic` | function | [371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:371>) |
| `Database.add_topic_cost` | function | [380](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:380>) |
| `Database.delete_topic` | function | [388](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:388>) |
| `Database.set_active_topic_id` | function | [412](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:412>) |
| `Database.get_active_topic_id` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:416>) |
| `Database.get_meta` | function | [420](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:420>) |
| `Database.set_meta` | function | [425](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:425>) |
| `Database.list_meta_keys` | function | [430](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:430>) |
| `Database.set_topic_meta` | function | [438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:438>) |
| `Database.get_topic_meta` | function | [443](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:443>) |
| `Database.add_message` | function | [449](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:449>) |
| `Database.add_system_message` | function | [467](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:467>) |
| `Database.add_system_message._do` | function | [470](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:470>) |
| `Database.mark_message_error` | function | [481](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:481>) |
| `Database.update_message_text` | function | [489](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:489>) |
| `Database.update_message_thinking` | function | [494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:494>) |
| `Database.add_messages_batch` | function | [499](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:499>) |
| `Database.get_messages` | function | [516](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:516>) |
| `Database.get_thinking_by_ids` | function | [573](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:573>) |
| `Database.message_count` | function | [585](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:585>) |
| `Database.set_working_state` | function | [589](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:589>) |
| `Database.get_working_state` | function | [595](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:595>) |
| `Database.clear_working_state` | function | [605](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:605>) |
| `Database.migrate_from_json` | function | [613](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:613>) |
| `Database._sync_session_to_db` | function | [660](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:660>) |
| `Database._read_session_file` | function | [682](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:682>) |
| `get_db` | function | [733](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:733>) |

## deploy/deploy.py

启动、HTTP、模型和外围基础设施；97 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/deploy/deploy.py:1>)。

依赖：`argparse`, `datetime`, `ipaddress`, `json`, `paramiko`, `pathlib`, `re`, `shlex`, `sys`, `tarfile`, `tempfile`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/deploy/deploy.py:25>) |

## desktop.py

启动、HTTP、模型和外围基础设施；502 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:1>)。

依赖：`System`, `System.Drawing`, `System.Windows.Forms`, `clr`, `ctypes`, `os`, `subprocess`, `sys`, `threading`, `time`, `tkinter`, `traceback`, `urllib.request`, `webbrowser`, `webview`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_is_web_url` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:30>) |
| `_clear_pip_window` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:36>) |
| `_splash_thread` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:43>) |
| `_splash_thread.close` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:98>) |
| `_splash_thread.tick` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:108>) |
| `_splash_log` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:134>) |
| `start_splash` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:143>) |
| `_set_window_icon` | function | [147](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:147>) |
| `_set_window_icon.enum_cb` | function | [163](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:163>) |
| `_set_maximized_bounds` | function | [200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:200>) |
| `_set_dwm_frame` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:235>) |
| `_on_loaded` | function | [269](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:269>) |
| `_do_native_drag` | function | [278](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:278>) |
| `WinApi` | class | [287](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:287>) |
| `WinApi.minimize` | function | [290](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:290>) |
| `WinApi.toggle_max` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:294>) |
| `WinApi.is_maximized` | function | [306](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:306>) |
| `WinApi.close` | function | [310](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:310>) |
| `WinApi.set_frame_color` | function | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:314>) |
| `WinApi.open_external` | function | [322](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:322>) |
| `WinApi.open_pip` | function | [336](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:336>) |
| `WinApi.start_drag` | function | [382](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:382>) |
| `server_alive` | function | [404](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:404>) |
| `_server_cmd` | function | [412](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:412>) |
| `main` | function | [424](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/desktop.py:424>) |

## file_delivery.py

启动、HTTP、模型和外围基础设施；33 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_delivery.py:1>)。

依赖：`mimetypes`, `pathlib`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `file_headers` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_delivery.py:20>) |

## file_search/__init__.py

本机文件检索与平台适配；16 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/__init__.py:1>)。

依赖：`core`。

## file_search/adapters/__init__.py

本机文件检索与平台适配；5 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/__init__.py:1>)。

依赖：`everything`, `native`。

## file_search/adapters/everything.py

本机文件检索与平台适配；152 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:1>)。

依赖：`__future__`, `core`, `os`, `pathlib`, `re`, `subprocess`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `EverythingEngine` | class | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:20>) |
| `EverythingEngine.__init__` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:25>) |
| `EverythingEngine._find_es` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:33>) |
| `EverythingEngine._run_es` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:55>) |
| `EverythingEngine._parse_output` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:70>) |
| `EverythingEngine.search` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:96>) |
| `EverythingEngine.count` | function | [125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:125>) |
| `EverythingEngine.is_available` | function | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/everything.py:139>) |

## file_search/adapters/native.py

本机文件检索与平台适配；193 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:1>)。

依赖：`__future__`, `core`, `fnmatch`, `os`, `pathlib`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `NativeEngine` | class | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:18>) |
| `NativeEngine.__init__` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:28>) |
| `NativeEngine._scan` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:38>) |
| `NativeEngine._scan._should_skip` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:54>) |
| `NativeEngine._load_or_scan` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:105>) |
| `NativeEngine.search` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:115>) |
| `NativeEngine._resolve_roots` | function | [155](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:155>) |
| `NativeEngine.count` | function | [179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/adapters/native.py:179>) |

## file_search/core.py

本机文件检索与平台适配；178 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:1>)。

依赖：`__future__`, `abc`, `dataclasses`, `json`, `os`, `pathlib`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SearchResult` | class | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:17>) |
| `SearchResult.__str__` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:26>) |
| `SearchEngine` | class | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:32>) |
| `SearchEngine.search` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:38>) |
| `SearchEngine.count` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:57>) |
| `FileCache` | class | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:64>) |
| `FileCache.__init__` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:78>) |
| `FileCache._key` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:85>) |
| `FileCache.get` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:90>) |
| `FileCache.set` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:105>) |
| `FileCache.clear` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:112>) |
| `FileCache.cache_dir` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:124>) |
| `register_engine` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:133>) |
| `get_search_engine` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:138>) |
| `search` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/file_search/core.py:162>) |

## guardian.py

启动、HTTP、模型和外围基础设施；595 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:1>)。

依赖：`ctypes`, `http.server`, `json`, `multiprocessing`, `os`, `rpc_server`, `signal`, `socket`, `sqlite3`, `state_manager`, `subprocess`, `sys`, `threading`, `time`, `traceback`, `urllib.request`, `version_manager`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_log_write` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:55>) |
| `_read_port_setting` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:73>) |
| `get_local_ip` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:89>) |
| `check_health` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:100>) |
| `GuardianHandler` | class | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:113>) |
| `GuardianHandler.log_message` | function | [116](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:116>) |
| `GuardianHandler._json` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:119>) |
| `GuardianHandler._serve_html` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:128>) |
| `GuardianHandler.do_OPTIONS` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:142>) |
| `GuardianHandler.do_GET` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:149>) |
| `GuardianHandler._do_GET` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:157>) |
| `GuardianHandler.do_POST` | function | [203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:203>) |
| `GuardianHandler._do_POST` | function | [211](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:211>) |
| `GuardianHandler._do_POST.do_rollback` | function | [226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:226>) |
| `Guardian` | class | [260](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:260>) |
| `Guardian.__init__` | function | [261](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:261>) |
| `Guardian.active_slot` | function | [295](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:295>) |
| `Guardian.active_script` | function | [299](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:299>) |
| `Guardian.active_dir` | function | [303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:303>) |
| `Guardian._script_label` | function | [306](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:306>) |
| `Guardian._start_slot` | function | [311](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:311>) |
| `Guardian._stop_slot` | function | [341](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:341>) |
| `Guardian._read_output` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:353>) |
| `Guardian.start_active` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:364>) |
| `Guardian._cleanup_orphans` | function | [388](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:388>) |
| `Guardian.restart_active` | function | [392](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:392>) |
| `Guardian.enter_emergency` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:416>) |
| `Guardian.exit_emergency` | function | [427](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:427>) |
| `Guardian.shutdown` | function | [438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:438>) |
| `Guardian.monitor_loop` | function | [447](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:447>) |
| `Guardian._monitor_loop` | function | [456](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:456>) |
| `main` | function | [506](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:506>) |

## image_gen.py

启动、HTTP、模型和外围基础设施；188 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/image_gen.py:1>)。

依赖：`PIL`, `colorsys`, `datetime`, `io`, `json`, `math`, `os`, `random`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_match_theme` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/image_gen.py:40>) |
| `generate` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/image_gen.py:48>) |
| `generate_from_json` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/image_gen.py:176>) |

## intelligence/__init__.py

智能决策、模型路由、交付验收与经验优化；1 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/__init__.py:1>)。

## intelligence/api.py

智能决策、模型路由、交付验收与经验优化；73 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:1>)。

依赖：`intelligence`, `intelligence.runtime`, `json`, `personal.store`, `public_access`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `handle` | function | [9](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:9>) |

## intelligence/config.py

智能决策、模型路由、交付验收与经验优化；147 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:1>)。

依赖：`copy`, `json`, `math`, `os`, `pathlib`, `re`, `tempfile`, `threading`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `slot` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:16>) |
| `number` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:34>) |
| `validate` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:40>) |
| `load` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:87>) |
| `secret` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:102>) |
| `public` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:106>) |
| `save` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/config.py:114>) |

## intelligence/contracts.py

智能决策、模型路由、交付验收与经验优化；119 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:1>)。

依赖：`intelligence.text_requirements`, `json`, `math`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ContractError` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:15>) |
| `ContractError.__init__` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:16>) |
| `ContractError.result` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:20>) |
| `capabilities` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:25>) |
| `normalize` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:35>) |
| `normalize.column` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:86>) |
| `correction_fields` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:100>) |
| `has_requirements` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/contracts.py:117>) |

## intelligence/delivery_feedback.py

智能决策、模型路由、交付验收与经验优化；57 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/delivery_feedback.py:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `next_action` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/delivery_feedback.py:4>) |
| `compact_report` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/delivery_feedback.py:22>) |
| `incomplete_document_response` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/delivery_feedback.py:38>) |

## intelligence/document_edit.py

智能决策、模型路由、交付验收与经验优化；49 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/document_edit.py:1>)。

依赖：`intelligence.verification`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DocumentEdit` | class | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/document_edit.py:7>) |
| `DocumentEdit.__init__` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/document_edit.py:8>) |
| `DocumentEdit.verify` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/document_edit.py:35>) |

## intelligence/evidence_review.py

智能决策、模型路由、交付验收与经验优化；220 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:1>)。

依赖：`hashlib`, `intelligence.review_client`, `intelligence.source_ledger`, `intelligence.verification`, `intelligence.workspace_evidence`, `json`, `pathlib`, `re`, `research.evidence`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `needs_external_sources` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:32>) |
| `statements_for` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:39>) |
| `EvidenceReview` | class | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:48>) |
| `EvidenceReview.__init__` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:49>) |
| `EvidenceReview.observe` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:59>) |
| `EvidenceReview._document` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:65>) |
| `EvidenceReview._check` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:80>) |
| `EvidenceReview.review` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/evidence_review.py:151>) |

## intelligence/experience.py

智能决策、模型路由、交付验收与经验优化；118 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:1>)。

依赖：`intelligence.store`, `json`, `re`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `terms` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:13>) |
| `Experience` | class | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:21>) |
| `Experience.__init__` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:22>) |
| `Experience.decode` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:26>) |
| `Experience.list` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:29>) |
| `Experience.propose` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:50>) |
| `Experience.review` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/experience.py:80>) |

## intelligence/jev.py

智能决策、模型路由、交付验收与经验优化；106 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/jev.py:1>)。

依赖：`intelligence.config`, `json`, `math`, `public_access`, `research.model`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `parse_choice` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/jev.py:21>) |
| `decide` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/jev.py:41>) |

## intelligence/optimizer.py

智能决策、模型路由、交付验收与经验优化；149 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:1>)。

依赖：`gepa`, `hashlib`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.context`, `research.model`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_cases` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:22>) |
| `grade` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:49>) |
| `Adapter` | class | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:65>) |
| `Adapter.__init__` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:66>) |
| `Adapter.evaluate` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:69>) |
| `Adapter.make_reflective_dataset` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:86>) |
| `Adapter.propose_new_texts` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:89>) |
| `optimize` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:98>) |
| `DemoModel` | class | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:139>) |
| `DemoModel.complete` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:141>) |
| `DemoModel.json` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/optimizer.py:146>) |

## intelligence/requirements.py

智能决策、模型路由、交付验收与经验优化；154 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:1>)。

依赖：`intelligence.text_requirements`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `phase_request` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:11>) |
| `explicit_title` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:52>) |
| `Requirements` | class | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:57>) |
| `Requirements.__init__` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:58>) |
| `Requirements.update` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:74>) |
| `Requirements.specs` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:99>) |
| `Requirements.merge` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:124>) |
| `Requirements.public` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:141>) |
| `Requirements.snapshot` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:144>) |
| `Requirements.restore` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/requirements.py:148>) |

## intelligence/review_client.py

智能决策、模型路由、交付验收与经验优化；65 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:1>)。

依赖：`copy`, `llm`, `research.model`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ReviewDeferred` | class | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:8>) |
| `ReviewProtocolError` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:12>) |
| `ReviewClient` | class | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:16>) |
| `ReviewClient.__init__` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:17>) |
| `ReviewClient.json` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/review_client.py:20>) |

## intelligence/router.py

智能决策、模型路由、交付验收与经验优化；120 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:1>)。

依赖：`intelligence.config`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `sensitive_input` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:8>) |
| `heuristic` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:12>) |
| `complete_tool_pairs` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:23>) |
| `select` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:39>) |
| `call_metrics` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/router.py:101>) |

## intelligence/runtime.py

智能决策、模型路由、交付验收与经验优化；524 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:1>)。

依赖：`intelligence`, `intelligence.contracts`, `intelligence.document_edit`, `intelligence.evidence_review`, `intelligence.experience`, `intelligence.jev`, `intelligence.requirements`, `intelligence.review_client`, `intelligence.router`, `intelligence.search_quality`, `intelligence.store`, `intelligence.text_requirements`, `intelligence.verification`, `intelligence.web_sources`, `json`, `pathlib`, `re`, `research.engine`, `threading`, `time`, `tools.execution`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `service` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:43>) |
| `current` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:51>) |
| `detach` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:55>) |
| `Service` | class | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:59>) |
| `Service.__init__` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:60>) |
| `Service.scopes` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:65>) |
| `Service.begin` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:69>) |
| `Turn` | class | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:75>) |
| `Turn.__init__` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:76>) |
| `Turn.bind_execution` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:122>) |
| `Turn.accept_user_input` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:127>) |
| `Turn.before_tool` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:149>) |
| `Turn.request_tools` | function | [167](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:167>) |
| `Turn.request_tools.tool_name` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:169>) |
| `Turn.direct_document_action` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:185>) |
| `Turn.review_terminal` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:193>) |
| `Turn.review_delivery` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:198>) |
| `Turn.check_delivery` | function | [229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:229>) |
| `Turn._refresh_source_versions` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:239>) |
| `Turn.event` | function | [246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:246>) |
| `Turn.analyze` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:252>) |
| `Turn.context` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:275>) |
| `Turn.choose` | function | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:314>) |
| `Turn.record_call` | function | [321](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:321>) |
| `Turn.tool_result` | function | [328](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:328>) |
| `Turn._judge_search` | function | [351](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:351>) |
| `Turn.declare` | function | [369](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:369>) |
| `Turn.reject_contract` | function | [385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:385>) |
| `Turn.verify` | function | [401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:401>) |
| `Turn.repair_hint` | function | [443](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:443>) |
| `Turn.propose_note` | function | [478](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:478>) |
| `Turn.finish` | function | [484](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:484>) |
| `annotate` | function | [496](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/runtime.py:496>) |

## intelligence/search_quality.py

智能决策、模型路由、交付验收与经验优化；112 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:1>)。

依赖：`hashlib`, `html`, `intelligence.web_sources`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `clean` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:16>) |
| `url_key` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:20>) |
| `assess` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:28>) |
| `SearchProgress` | class | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:54>) |
| `SearchProgress.__init__` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:55>) |
| `SearchProgress.stopped` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:62>) |
| `SearchProgress.blocked` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:65>) |
| `SearchProgress.observe` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:70>) |
| `PageProgress` | class | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:83>) |
| `PageProgress.__init__` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:85>) |
| `PageProgress.stopped` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:91>) |
| `PageProgress.duplicate` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:94>) |
| `PageProgress.observe` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:97>) |
| `PageProgress.public` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/search_quality.py:110>) |

## intelligence/source_ledger.py

智能决策、模型路由、交付验收与经验优化；145 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:1>)。

依赖：`hashlib`, `intelligence.search_quality`, `intelligence.web_sources`, `json`, `math`, `re`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `source_excerpts` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:12>) |
| `source_excerpts.terms` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:14>) |
| `SourceLedger` | class | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:49>) |
| `SourceLedger.__init__` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:50>) |
| `SourceLedger.observe` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:55>) |
| `SourceLedger.context` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:107>) |
| `SourceLedger.review_context` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:114>) |
| `SourceLedger.focus_range` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:117>) |
| `SourceLedger.fingerprint` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:124>) |
| `SourceLedger.validate_imports` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/source_ledger.py:131>) |

## intelligence/store.py

智能决策、模型路由、交付验收与经验优化；198 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:1>)。

依赖：`contextlib`, `hashlib`, `intelligence.contracts`, `json`, `pathlib`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dumps` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:11>) |
| `Store` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:15>) |
| `Store.__init__` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:16>) |
| `Store.connect` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:58>) |
| `Store.start` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:69>) |
| `Store.recover_interrupted` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:76>) |
| `Store.execution_phase` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:81>) |
| `Store.finish` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:101>) |
| `Store.event` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:106>) |
| `Store.run` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:110>) |
| `Store.runs` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:126>) |
| `Store.contract` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:131>) |
| `Store.contracts` | function | [165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:165>) |
| `Store.add_prompt` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:169>) |
| `Store.prompts` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:177>) |
| `Store.activate_prompt` | function | [182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:182>) |
| `Store.active_prompt` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:195>) |

## intelligence/text_requirements.py

智能决策、模型路由、交付验收与经验优化；108 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:1>)。

依赖：`intelligence.requirements`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `integer` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:21>) |
| `unit_name` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:38>) |
| `parsed_requirements` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:43>) |
| `parsed_requirements.add` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:45>) |
| `ground` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:84>) |
| `effective` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/text_requirements.py:106>) |

## intelligence/verification.py

智能决策、模型路由、交付验收与经验优化；248 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:1>)。

依赖：`csv`, `hashlib`, `intelligence.contracts`, `intelligence.text_requirements`, `io`, `json`, `math`, `openpyxl`, `openpyxl.utils.cell`, `pathlib`, `pypdf`, `re`, `xml.etree.ElementTree`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `CheckLimit` | class | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:20>) |
| `safe_path` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:24>) |
| `contract_spec` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:34>) |
| `bounded_zip` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:40>) |
| `check_table` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:50>) |
| `docx_paragraphs` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:60>) |
| `check_text` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:81>) |
| `verify_file` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:111>) |
| `verify` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/verification.py:235>) |

## intelligence/web_sources.py

智能决策、模型路由、交付验收与经验优化；23 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/web_sources.py:1>)。

依赖：`re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `search_index` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/web_sources.py:6>) |
| `access_challenge` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/web_sources.py:19>) |

## intelligence/workspace_evidence.py

智能决策、模型路由、交付验收与经验优化；61 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/workspace_evidence.py:1>)。

依赖：`hashlib`, `intelligence.verification`, `pathlib`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WorkspaceEvidence` | class | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/workspace_evidence.py:8>) |
| `WorkspaceEvidence.__init__` | function | [9](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/workspace_evidence.py:9>) |
| `WorkspaceEvidence.observe` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/workspace_evidence.py:14>) |
| `WorkspaceEvidence.sync` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/workspace_evidence.py:28>) |

## lab助手.bat

启动、HTTP、模型和外围基础设施；8 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/lab助手.bat:1>)。

## llm.py

启动、HTTP、模型和外围基础设施；1163 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1>)。

依赖：`api_logger`, `base64`, `copy`, `custom_providers`, `json`, `llm_cache`, `os`, `public_access`, `ssl`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `is_transient_conn_error` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:42>) |
| `LLMError` | class | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:47>) |
| `LLMConfig` | class | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:51>) |
| `LLMConfig.__init__` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:53>) |
| `LLMConfig.from_config` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:72>) |
| `LLMConfig.to_dict` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:102>) |
| `LLMConfig.clone_with` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:111>) |
| `_build_messages` | function | [120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:120>) |
| `image_mime_type` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:152>) |
| `is_vision_model` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:157>) |
| `build_multimodal_content` | function | [168](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:168>) |
| `strip_image_content` | function | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:197>) |
| `_schema_size_bytes` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:239>) |
| `_strip_inner_descriptions` | function | [247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:247>) |
| `_drop_definitions` | function | [270](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:270>) |
| `_collapse_deep_objects` | function | [286](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:286>) |
| `_prune_compositions` | function | [308](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:308>) |
| `compact_tool_schema` | function | [328](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:328>) |
| `_build_tools` | function | [351](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:351>) |
| `_log_raw_request` | function | [374](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:374>) |
| `_log_raw_response` | function | [383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:383>) |
| `_parse_tool_arguments` | function | [396](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:396>) |
| `_content_to_text` | function | [425](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:425>) |
| `_to_anthropic_blocks` | function | [447](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:447>) |
| `_to_anthropic_messages` | function | [477](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:477>) |
| `_to_anthropic_tools` | function | [546](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:546>) |
| `_norm_usage_anthropic` | function | [564](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:564>) |
| `_chat_stream_anthropic` | function | [578](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:578>) |
| `compatible_thinking_config` | function | [790](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:790>) |
| `generation_options` | function | [803](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:803>) |
| `wire_messages` | function | [812](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:812>) |
| `chat_stream` | function | [817](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:817>) |
| `set_cache_enabled` | function | [1047](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1047>) |
| `is_cache_enabled` | function | [1053](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1053>) |
| `chat_stream_cached` | function | [1057](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1057>) |
| `chat_once_cached` | function | [1137](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm.py:1137>) |

## llm_cache.py

启动、HTTP、模型和外围基础设施；223 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:1>)。

依赖：`hashlib`, `json`, `os`, `sqlite3`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:24>) |
| `LLMCache` | class | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:35>) |
| `LLMCache.__init__` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:38>) |
| `LLMCache._conn` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:45>) |
| `LLMCache._ensure_schema` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:53>) |
| `LLMCache.compute_key` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:77>) |
| `LLMCache.get` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:101>) |
| `LLMCache.put` | function | [137](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:137>) |
| `LLMCache._evict` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:156>) |
| `LLMCache.clear` | function | [173](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:173>) |
| `LLMCache.stats` | function | [183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:183>) |
| `get_cache` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:215>) |
| `compute_key` | function | [222](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:222>) |

## local_llm.py

启动、HTTP、模型和外围基础设施；605 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:1>)。

依赖：`__future__`, `json`, `os`, `subprocess`, `sys`, `threading`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `configure` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:85>) |
| `_is_windows` | function | [95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:95>) |
| `_no_window_kwargs` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:99>) |
| `get_config` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:108>) |
| `save_config` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:130>) |
| `base_url` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:154>) |
| `is_local_model` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:159>) |
| `find_mmproj` | function | [178](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:178>) |
| `find_mmproj._rank` | function | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:197>) |
| `resolve_mmproj` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:210>) |
| `supports_vision` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:219>) |
| `_get_json` | function | [236](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:236>) |
| `_invalidate` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:242>) |
| `_spawn_alive` | function | [248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:248>) |
| `probe` | function | [255](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:255>) |
| `effective_ctx` | function | [347](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:347>) |
| `_port_pids` | function | [361](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:361>) |
| `_proc_name` | function | [385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:385>) |
| `_log_path` | function | [401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:401>) |
| `log_tail` | function | [409](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:409>) |
| `_build_cmd` | function | [424](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:424>) |
| `start` | function | [454](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:454>) |
| `stop` | function | [509](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:509>) |
| `status` | function | [532](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:532>) |
| `wait_ready` | function | [558](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/local_llm.py:558>) |

## loop_detector.py

启动、HTTP、模型和外围基础设施；148 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:1>)。

依赖：`collections`, `threading`, `time`, `tools.execution`, `tools.progress`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_classify` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:55>) |
| `_Detector` | class | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:76>) |
| `_Detector.__init__` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:79>) |
| `_Detector.record` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:84>) |
| `_Detector.check` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:91>) |
| `record_call` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:124>) |
| `check_spinning` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:133>) |
| `reset` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/loop_detector.py:142>) |

## mcp_client.py

启动、HTTP、模型和外围基础设施；257 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:1>)。

依赖：`json`, `os`, `subprocess`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_rpc_request` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:37>) |
| `_rpc_notification` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:45>) |
| `MCPServer` | class | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:54>) |
| `MCPServer.__init__` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:57>) |
| `MCPServer.start` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:70>) |
| `MCPServer.stop` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:108>) |
| `MCPServer._send` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:118>) |
| `MCPServer._reader` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:128>) |
| `MCPServer._call` | function | [147](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:147>) |
| `MCPServer.call_tool` | function | [158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:158>) |
| `_load_config` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:192>) |
| `load_mcp_servers` | function | [206](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:206>) |
| `get_mcp_tool_defs` | function | [223](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:223>) |
| `execute_mcp_tool` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:239>) |
| `list_mcp_servers` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/mcp_client.py:249>) |

## memory/__init__.py

长期记忆与文件切片；1 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/__init__.py:1>)。

## memory/cmn_retriever.py

长期记忆与文件切片；582 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:1>)。

依赖：`hashlib`, `json`, `memory.file_crystal_store`, `memory.file_slicer`, `memory.fragment_store`, `memory.msg_vectors`, `memory.relation_store`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:23>) |
| `CMNRetriever` | class | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:36>) |
| `CMNRetriever.__init__` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:54>) |
| `CMNRetriever._import_stores` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:58>) |
| `CMNRetriever.retrieve` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:78>) |
| `CMNRetriever.get_by_hash` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:169>) |
| `CMNRetriever.get_by_id` | function | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:187>) |
| `CMNRetriever.walk_edges` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:215>) |
| `CMNRetriever._get_neighbors` | function | [244](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:244>) |
| `CMNRetriever._expand_via_edges` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:294>) |
| `CMNRetriever._expand_via_ids` | function | [312](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:312>) |
| `CMNRetriever._enrich_with_decay` | function | [335](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:335>) |
| `CMNRetriever._compute_file_decay` | function | [361](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:361>) |
| `CMNRetriever.refresh_decay_all` | function | [376](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:376>) |
| `CMNRetriever.verify_hash` | function | [410](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:410>) |
| `CMNRetriever._verify_file_crystal` | function | [421](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:421>) |
| `CMNRetriever._verify_self_crystal` | function | [476](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:476>) |
| `CMNRetriever.stats` | function | [521](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:521>) |
| `CMNRetriever._table_exists` | function | [565](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:565>) |
| `get_retriever` | function | [578](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_retriever.py:578>) |

## memory/cmn_viz.py

长期记忆与文件切片；358 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:1>)。

依赖：`memory.file_crystal_store`, `os`, `sqlite3`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:17>) |
| `build_network_graph` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:27>) |
| `build_relations_graph` | function | [182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:182>) |
| `build_relations_graph._ensure_node` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:219>) |
| `get_pyramid_tree` | function | [286](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:286>) |
| `pyramid_to_x6` | function | [292](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:292>) |
| `pyramid_to_x6._walk` | function | [297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:297>) |
| `list_indexed_files` | function | [337](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/cmn_viz.py:337>) |

## memory/embedder.py

长期记忆与文件切片；368 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:1>)。

依赖：`json`, `math`, `numpy`, `onnxruntime`, `os`, `re`, `sentence_transformers`, `sys`, `threading`, `time`, `tokenizers`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_onnx_model_dir` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:42>) |
| `_load_onnx_model` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:55>) |
| `_onnx_embed` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:90>) |
| `_tokenize` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:127>) |
| `_hash_to_dim` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:144>) |
| `_tfidf_embed` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:152>) |
| `_tfidf_add_document` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:185>) |
| `_load_st_model` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:201>) |
| `_st_embed` | function | [228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:228>) |
| `_ollama_embed` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:242>) |
| `_openai_embed` | function | [264](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:264>) |
| `embed` | function | [290](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:290>) |
| `cosine_sim` | function | [348](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:348>) |
| `cache_stats` | function | [360](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:360>) |
| `clear_cache` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/embedder.py:364>) |

## memory/entity_store.py

长期记忆与文件切片；250 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:1>)。

依赖：`embedder`, `json`, `os`, `sqlite3`, `sys`, `time`, `vec_index`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:23>) |
| `_normalize_name` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:49>) |
| `EntityStore` | class | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:54>) |
| `EntityStore.__init__` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:55>) |
| `EntityStore._ensure_schema` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:62>) |
| `EntityStore._conn` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:73>) |
| `EntityStore.upsert` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:81>) |
| `EntityStore.get` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:130>) |
| `EntityStore.get_by_name` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:138>) |
| `EntityStore.get_or_create` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:156>) |
| `EntityStore.list_all` | function | [164](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:164>) |
| `EntityStore.search_by_embedding` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:175>) |
| `EntityStore.search_by_name` | function | [205](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:205>) |
| `EntityStore.deactivate_stale` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:216>) |
| `EntityStore.reactivate` | function | [230](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:230>) |
| `EntityStore.stats` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:243>) |

## memory/extractor.py

长期记忆与文件切片；225 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:1>)。

依赖：`json`, `os`, `sys`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_llm_call` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:24>) |
| `_try_load_config` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:65>) |
| `extract_entities` | function | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:139>) |
| `extract_relations` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:153>) |
| `extract_epistemic` | function | [180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:180>) |
| `estimate_importance` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:195>) |
| `extract_all` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/extractor.py:210>) |

## memory/file_crystal_store.py

长期记忆与文件切片；1135 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1>)。

依赖：`hashlib`, `json`, `memory.embedder`, `memory.file_slicer`, `memory.vec_index`, `os`, `prompts.file_crystal_prompts`, `server`, `sqlite3`, `sys`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:30>) |
| `_call_llm_for_summary` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:73>) |
| `_fallback_summary` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:113>) |
| `_fallback_pyramid_summary` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:124>) |
| `_compute_hash` | function | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:139>) |
| `FileCrystalStore` | class | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:146>) |
| `FileCrystalStore.__init__` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:153>) |
| `FileCrystalStore._ensure_schema` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:162>) |
| `FileCrystalStore._ensure_physical_dirs` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:175>) |
| `FileCrystalStore._conn` | function | [189](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:189>) |
| `FileCrystalStore._resolve_source_type` | function | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:197>) |
| `FileCrystalStore._is_authority` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:219>) |
| `FileCrystalStore.build_file_crystals` | function | [225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:225>) |
| `FileCrystalStore.build_slices_only` | function | [316](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:316>) |
| `FileCrystalStore.get_file_status` | function | [430](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:430>) |
| `FileCrystalStore.get_thoughts_for_path` | function | [511](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:511>) |
| `FileCrystalStore.get_thoughts_for_slice` | function | [570](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:570>) |
| `FileCrystalStore.detect_hash_changes` | function | [587](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:587>) |
| `FileCrystalStore.mark_stale` | function | [663](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:663>) |
| `FileCrystalStore.recall` | function | [678](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:678>) |
| `FileCrystalStore.get_by_path` | function | [732](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:732>) |
| `FileCrystalStore.get_by_hash` | function | [749](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:749>) |
| `FileCrystalStore.get_by_id` | function | [761](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:761>) |
| `FileCrystalStore.read_file_slice` | function | [774](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:774>) |
| `FileCrystalStore.stats` | function | [788](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:788>) |
| `FileCrystalStore.build_pyramid` | function | [827](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:827>) |
| `FileCrystalStore.drill_down` | function | [955](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:955>) |
| `FileCrystalStore.drill_up` | function | [972](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:972>) |
| `FileCrystalStore.get_pyramid` | function | [989](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:989>) |
| `FileCrystalStore.get_pyramid.build_node` | function | [1011](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1011>) |
| `FileCrystalStore.read_top_layer` | function | [1028](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1028>) |
| `FileCrystalStore.propagate_stale_upward` | function | [1066](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1066>) |
| `_cosine` | function | [1097](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1097>) |
| `_row_to_dict` | function | [1109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1109>) |
| `get_store` | function | [1130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:1130>) |

## memory/file_slicer.py

长期记忆与文件切片；265 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:1>)。

依赖：`dataclasses`, `os`, `re`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `Slice` | class | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:18>) |
| `_slice_code` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:83>) |
| `_slice_document` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:144>) |
| `_slice_generic` | function | [204](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:204>) |
| `get_slice_strategy` | function | [231](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:231>) |
| `slice_file` | function | [241](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:241>) |
| `slice_content` | function | [255](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_slicer.py:255>) |

## memory/fragment_store.py

长期记忆与文件切片；1724 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1>)。

依赖：`embedder`, `hashlib`, `json`, `math`, `os`, `sqlite3`, `sys`, `time`, `vec_index`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:54>) |
| `FragmentStore` | class | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:154>) |
| `FragmentStore.__init__` | function | [155](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:155>) |
| `FragmentStore._ensure_schema` | function | [163](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:163>) |
| `FragmentStore._conn` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:275>) |
| `FragmentStore.add` | function | [282](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:282>) |
| `FragmentStore.recall` | function | [439](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:439>) |
| `FragmentStore.recall_guaranteed` | function | [508](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:508>) |
| `FragmentStore._fetch_candidates` | function | [547](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:547>) |
| `FragmentStore.rebuild_index` | function | [585](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:585>) |
| `FragmentStore._five_factor_score` | function | [609](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:609>) |
| `FragmentStore._mmr_select` | function | [648](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:648>) |
| `FragmentStore._fetch_causal_neighbors` | function | [688](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:688>) |
| `FragmentStore.recall_archive` | function | [758](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:758>) |
| `FragmentStore.move_to_archive` | function | [813](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:813>) |
| `FragmentStore.move_to_core` | function | [841](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:841>) |
| `FragmentStore.prune` | function | [860](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:860>) |
| `FragmentStore._anchors` | function | [892](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:892>) |
| `FragmentStore.recall_by_topic` | function | [913](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:913>) |
| `FragmentStore.get_latest_fragment_id` | function | [925](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:925>) |
| `FragmentStore._effective_weight` | function | [937](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:937>) |
| `FragmentStore.reinforce` | function | [942](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:942>) |
| `FragmentStore.update_cmn_fields` | function | [961](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:961>) |
| `FragmentStore.promote_to_authority` | function | [1002](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1002>) |
| `FragmentStore.link_cores_to_knowledge` | function | [1006](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1006>) |
| `FragmentStore.link_materials` | function | [1113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1113>) |
| `FragmentStore.find_story_by_topic` | function | [1139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1139>) |
| `FragmentStore.update_story` | function | [1209](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1209>) |
| `FragmentStore.find_similar_knowledge` | function | [1268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1268>) |
| `FragmentStore.update_observation` | function | [1306](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1306>) |
| `FragmentStore.bump_observation` | function | [1372](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1372>) |
| `FragmentStore.mark_contradiction` | function | [1400](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1400>) |
| `FragmentStore.link_stories` | function | [1425](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1425>) |
| `FragmentStore.get_story_chain` | function | [1449](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1449>) |
| `FragmentStore.get_unconsolidated_cores` | function | [1480](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1480>) |
| `FragmentStore.count_unconsolidated_cores` | function | [1501](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1501>) |
| `FragmentStore.get_by_hash` | function | [1514](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1514>) |
| `FragmentStore.forget` | function | [1526](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1526>) |
| `FragmentStore.edit` | function | [1529](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1529>) |
| `FragmentStore.stats` | function | [1558](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1558>) |
| `FragmentStore.list_all` | function | [1583](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1583>) |
| `FragmentStore.search_by_text` | function | [1594](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1594>) |
| `FragmentStore.get_chain` | function | [1607](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1607>) |
| `FragmentStore.get_all` | function | [1642](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1642>) |
| `FragmentStore.get_graph` | function | [1653](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1653>) |
| `FragmentStore.get_task_roots` | function | [1674](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1674>) |
| `FragmentStore.delete` | function | [1687](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1687>) |
| `FragmentStore.delete_all` | function | [1696](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1696>) |
| `_add_col_if_missing` | function | [1708](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1708>) |
| `get_store` | function | [1720](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:1720>) |

## memory/knowledge_pages.py

长期记忆与文件切片；583 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:1>)。

依赖：`embedder`, `json`, `os`, `prompts.consolidation_prompts`, `re`, `sqlite3`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:34>) |
| `_norm` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:76>) |
| `_vec_mean` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:89>) |
| `KnowledgePageStore` | class | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:102>) |
| `KnowledgePageStore.__init__` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:105>) |
| `KnowledgePageStore._ensure_schema` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:112>) |
| `KnowledgePageStore._conn` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:121>) |
| `KnowledgePageStore.absorb` | function | [129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:129>) |
| `KnowledgePageStore._absorb_into` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:162>) |
| `KnowledgePageStore._materialize` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:191>) |
| `KnowledgePageStore.get_page` | function | [229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:229>) |
| `KnowledgePageStore.list_pages` | function | [258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:258>) |
| `KnowledgePageStore.get_page_versions` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:276>) |
| `KnowledgePageStore.backfill` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:294>) |
| `KnowledgePageStore.compose_all` | function | [331](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:331>) |
| `KnowledgePageStore._all_grouped_obs_ids` | function | [357](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:357>) |
| `KnowledgePageStore._find_best_page` | function | [373](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:373>) |
| `KnowledgePageStore._get_obs_text` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:416>) |
| `KnowledgePageStore._get_obs_texts` | function | [424](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:424>) |
| `KnowledgePageStore._get_member_embeddings` | function | [434](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:434>) |
| `KnowledgePageStore._get_latest_content` | function | [461](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:461>) |
| `KnowledgePageStore._gen_page_key` | function | [468](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:468>) |
| `KnowledgePageStore._parse_compose` | function | [483](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:483>) |
| `_get_authority_count` | function | [514](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:514>) |
| `get_page_meta` | function | [535](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:535>) |
| `get_related_books` | function | [562](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:562>) |

## memory/msg_vectors.py

长期记忆与文件切片；245 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:1>)。

依赖：`memory.embedder`, `numpy`, `os`, `sqlite3`, `struct`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_conn` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:46>) |
| `_vec_to_blob` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:52>) |
| `_blob_to_vec` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:56>) |
| `_cosine` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:60>) |
| `_cosine_batch` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:69>) |
| `index_user_message` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:85>) |
| `_load_cache` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:108>) |
| `recall_related_dialogs` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:130>) |
| `recall_with_context` | function | [182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:182>) |
| `stats` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:235>) |

## memory/reflection.py

长期记忆与文件切片；256 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:1>)。

依赖：`fragment_store`, `json`, `llm`, `memory.reflection_loop`, `os`, `re`, `sys`, `threading`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_load_reflection_prompt` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:37>) |
| `_load_checkpoint` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:48>) |
| `_save_checkpoint` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:61>) |
| `_llm_prompt` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:74>) |
| `MemoryAI` | class | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:97>) |
| `MemoryAI.__init__` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:102>) |
| `MemoryAI.trigger_deep_integration` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:110>) |
| `MemoryAI._run_deep_integration` | function | [125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:125>) |
| `MemoryAI._acquire` | function | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:197>) |
| `MemoryAI._release` | function | [204](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:204>) |
| `MemoryAI._store_fragments` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:210>) |
| `MemoryAI._format_messages` | function | [224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:224>) |
| `get_memory_ai` | function | [247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:247>) |
| `trigger_deep_integration_now` | function | [254](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection.py:254>) |

## memory/reflection_loop.py

长期记忆与文件切片；1406 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1>)。

依赖：`hashlib`, `json`, `memory.embedder`, `memory.entity_store`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.knowledge_pages`, `memory.reflection`, `memory.relation_store`, `os`, `prompts.consolidation_prompts`, `prompts.narrative_prompts`, `re`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:24>) |
| `ReflectionLoop` | class | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:57>) |
| `ReflectionLoop.__init__` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:67>) |
| `ReflectionLoop._import_stores` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:72>) |
| `ReflectionLoop.run` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:92>) |
| `ReflectionLoop.build_weak_associations` | function | [179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:179>) |
| `ReflectionLoop.emerge_meta_crystals` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:252>) |
| `ReflectionLoop._generate_meta_crystal` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:353>) |
| `ReflectionLoop.prune_entropy` | function | [379](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:379>) |
| `ReflectionLoop.detect_gaps` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:416>) |
| `ReflectionLoop.promote_authority` | function | [462](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:462>) |
| `ReflectionLoop.link_knowledge_cores` | function | [515](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:515>) |
| `ReflectionLoop.narrative_consolidation` | function | [548](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:548>) |
| `ReflectionLoop.consolidate_observations` | function | [754](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:754>) |
| `ReflectionLoop._count_page_action` | function | [906](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:906>) |
| `ReflectionLoop._parse_obs_decision` | function | [914](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:914>) |
| `ReflectionLoop._link_story_to_topic_chain` | function | [933](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:933>) |
| `ReflectionLoop.build_story_weak_assocs` | function | [960](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:960>) |
| `ReflectionLoop.extract_file_thoughts` | function | [1104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1104>) |
| `ReflectionLoop.backfill_entities` | function | [1266](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1266>) |
| `_cosine` | function | [1362](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1362>) |
| `_avg_pairwise_cosine` | function | [1374](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1374>) |
| `_default_llm_call` | function | [1392](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1392>) |
| `get_loop` | function | [1402](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/reflection_loop.py:1402>) |

## memory/relation_store.py

长期记忆与文件切片；398 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:1>)。

依赖：`embedder`, `json`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:32>) |
| `RelationStore` | class | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:67>) |
| `RelationStore.__init__` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:68>) |
| `RelationStore._ensure_schema` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:72>) |
| `RelationStore._conn` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:89>) |
| `RelationStore.add` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:97>) |
| `RelationStore.upsert_with_invalidation` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:130>) |
| `RelationStore.fetch_active_facts` | function | [184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:184>) |
| `RelationStore.fetch_causal_neighbors` | function | [207](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:207>) |
| `RelationStore.fetch_entity_history` | function | [234](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:234>) |
| `RelationStore.list_all` | function | [251](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:251>) |
| `RelationStore.get` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:277>) |
| `RelationStore.stats` | function | [292](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:292>) |
| `RelationStore.get_edges_by_type` | function | [312](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:312>) |
| `RelationStore.find_weak_assocs_for` | function | [324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:324>) |
| `RelationStore.find_isolated_fragments` | function | [336](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:336>) |
| `RelationStore.count_edges_for_fragment` | function | [358](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:358>) |
| `RelationStore.delete_edge` | function | [369](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:369>) |
| `RelationStore.find_duplicate_edges` | function | [381](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:381>) |

## memory/summary_tree.py

长期记忆与文件切片；446 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:1>)。

依赖：`calendar`, `hashlib`, `json`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:27>) |
| `_hash` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:58>) |
| `_period_for_layer` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:64>) |
| `_parent_period` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:77>) |
| `_parent_layer` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:96>) |
| `_layers_below` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:101>) |
| `SummaryTree` | class | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:118>) |
| `SummaryTree.__init__` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:119>) |
| `SummaryTree._ensure_schema` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:123>) |
| `SummaryTree._conn` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:134>) |
| `SummaryTree.add_leaf` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:142>) |
| `SummaryTree.get_summary` | function | [220](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:220>) |
| `SummaryTree.get_children` | function | [232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:232>) |
| `SummaryTree.get_tree` | function | [251](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:251>) |
| `SummaryTree._build_tree` | function | [267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:267>) |
| `SummaryTree.list_layer` | function | [290](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:290>) |
| `SummaryTree._recompute_upward` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:302>) |
| `SummaryTree._maybe_promote_to_parent_layer` | function | [357](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:357>) |
| `SummaryTree.stats` | function | [438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:438>) |

## memory/vec_index.py

长期记忆与文件切片；182 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:1>)。

依赖：`ctypes`, `ctypes.util`, `json`, `os`, `sqlite3`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_find_vec_dylib` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:26>) |
| `load_vec_ext` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:46>) |
| `has_vec_ext` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:70>) |
| `VecIndex` | class | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:81>) |
| `VecIndex.__init__` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:87>) |
| `VecIndex._get_conn` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:91>) |
| `VecIndex.ensure_table` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:104>) |
| `VecIndex.insert` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:126>) |
| `VecIndex.delete` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:141>) |
| `VecIndex.query` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:152>) |
| `VecIndex.is_available` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/vec_index.py:177>) |

## personal/__init__.py

个人状态、上下文与请求交付；1 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/__init__.py:1>)。

## personal/agents.py

个人状态、上下文与请求交付；218 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:1>)。

依赖：`json`, `personal.store`, `sqlite3`, `time`, `unicodedata`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AgentStoreMixin` | class | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:50>) |
| `AgentStoreMixin.initialize_agents` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:51>) |
| `AgentStoreMixin.agents` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:86>) |
| `AgentStoreMixin.agent` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:93>) |
| `AgentStoreMixin.agent_id_for_topic` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:105>) |
| `AgentStoreMixin.agent_for_topic` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:111>) |
| `AgentStoreMixin.save_agent` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:114>) |
| `AgentStoreMixin.agent_history` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:153>) |
| `AgentStoreMixin.bind_agent` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:159>) |
| `AgentStoreMixin.handoff` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:191>) |
| `AgentStoreMixin.decorate_topics` | function | [196](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:196>) |
| `AgentStoreMixin.same_agent_topics` | function | [208](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:208>) |
| `agent_label` | function | [217](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:217>) |

## personal/api.py

个人状态、上下文与请求交付；131 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:1>)。

依赖：`pathlib`, `personal.agents`, `personal.context`, `personal.delegation`, `personal.store`, `tools.ask_user`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `create_role_topic` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:8>) |
| `handle` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:44>) |

## personal/budget.py

个人状态、上下文与请求交付；80 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:1>)。

依赖：`json`, `pathlib`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ChatBudget` | class | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:7>) |
| `ChatBudget.__init__` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:8>) |
| `ChatBudget.estimate_input` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:20>) |
| `ChatBudget.observe_estimate` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:26>) |
| `ChatBudget.output_allowance` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:31>) |
| `ChatBudget.reason` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:35>) |
| `ChatBudget.begin` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:44>) |
| `ChatBudget.record` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:53>) |
| `ChatBudget.record.measured` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:56>) |
| `ChatBudget.should_finalize` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:64>) |
| `ChatBudget.metrics` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:70>) |
| `ChatBudget.hint` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/budget.py:74>) |

## personal/chat_requests.py

个人状态、上下文与请求交付；80 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:1>)。

依赖：`contextlib`, `hashlib`, `json`, `re`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RequestConflict` | class | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:11>) |
| `ChatRequests` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:15>) |
| `ChatRequests.__init__` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:16>) |
| `ChatRequests.connect` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:27>) |
| `ChatRequests.request_id` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:38>) |
| `ChatRequests.claim` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:45>) |
| `ChatRequests.finish` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:64>) |
| `ChatRequests.recover_interrupted` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:71>) |

## personal/context.py

个人状态、上下文与请求交付；113 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:1>)。

依赖：`intelligence.delivery_feedback`, `json`, `personal.delegation`, `project_identity`, `research.context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `memory_priority` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:35>) |
| `resolve_memories` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:39>) |
| `context_payload` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:50>) |
| `refresh_context` | function | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:75>) |
| `archive_result` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:82>) |
| `restore_output` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/context.py:112>) |

## personal/delegation.py

个人状态、上下文与请求交付；304 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:1>)。

依赖：`concurrent.futures`, `contextlib`, `hashlib`, `json`, `personal.agents`, `personal.store`, `personal.turn_outcome`, `sqlite3`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_delegations` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:38>) |
| `context_tasks` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:44>) |
| `DelegationService` | class | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:51>) |
| `DelegationService.__init__` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:52>) |
| `DelegationService.connect` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:67>) |
| `DelegationService.get` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:76>) |
| `DelegationService.list` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:83>) |
| `DelegationService.offer` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:90>) |
| `DelegationService.decide` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:117>) |
| `DelegationService.cancel` | function | [145](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:145>) |
| `DelegationService.recover` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:162>) |
| `DelegationService._finish` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:176>) |
| `DelegationService._run` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:188>) |
| `DelegationService.deliver` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:221>) |
| `DelegationService.tick` | function | [257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:257>) |
| `DelegationService.start` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:275>) |
| `DelegationService.start.loop` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:277>) |
| `DelegationService.close` | function | [289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:289>) |
| `install` | function | [301](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:301>) |

## personal/memory_decisions.py

个人状态、上下文与请求交付；132 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:1>)。

依赖：`hashlib`, `json`, `personal.store`, `re`, `time`, `tools.task_context`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `user_sources` | function | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:15>) |
| `trusted_evidence` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:34>) |
| `choose_scope` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:48>) |
| `MemoryDecisionMixin` | class | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:72>) |
| `MemoryDecisionMixin.initialize_memory_decisions` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:73>) |
| `MemoryDecisionMixin.memory_decisions` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:82>) |
| `MemoryDecisionMixin.propose_memory` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:87>) |
| `MemoryDecisionMixin.resolve_memory` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:109>) |

## personal/policy.py

个人状态、上下文与请求交付；42 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/policy.py:1>)。

依赖：`db`, `personal.store`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `check_role_tool` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/policy.py:12>) |
| `filter_legacy_recall` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/policy.py:33>) |

## personal/response_guard.py

个人状态、上下文与请求交付；78 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:1>)。

依赖：`json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `finalize_messages` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:6>) |
| `is_hanging_announcement` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:14>) |
| `ToolMarkupFilter` | class | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:30>) |
| `ToolMarkupFilter.__init__` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:38>) |
| `ToolMarkupFilter._possible_prefix` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:43>) |
| `ToolMarkupFilter.feed` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:54>) |
| `ToolMarkupFilter.finish` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/response_guard.py:71>) |

## personal/store.py

个人状态、上下文与请求交付；229 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:1>)。

依赖：`json`, `personal.agents`, `personal.context`, `personal.memory_decisions`, `research.engine`, `time`, `unicodedata`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `clean` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:38>) |
| `PersonalStore` | class | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:47>) |
| `PersonalStore.__init__` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:48>) |
| `PersonalStore.projects` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:55>) |
| `PersonalStore.project` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:59>) |
| `PersonalStore.current_project` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:66>) |
| `PersonalStore.attach` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:72>) |
| `PersonalStore.save_project` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:83>) |
| `PersonalStore.scope` | function | [116](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:116>) |
| `PersonalStore.memories` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:128>) |
| `PersonalStore.put_memory` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:136>) |
| `PersonalStore._put_memory` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:142>) |
| `PersonalStore._owned_memory` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:162>) |
| `PersonalStore.forget` | function | [168](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:168>) |
| `PersonalStore.memory_history` | function | [181](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:181>) |
| `PersonalStore.link_research` | function | [186](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:186>) |
| `PersonalStore.research_tasks` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:192>) |
| `PersonalStore.require_research` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:201>) |
| `PersonalStore.recent_outputs` | function | [211](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:211>) |
| `PersonalStore.state` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:216>) |
| `get_personal` | function | [225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:225>) |

## personal/turn_outcome.py

个人状态、上下文与请求交付；77 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:1>)。

依赖：`os`, `pathlib`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `workspace_snapshot` | function | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:7>) |
| `TurnOutcome` | class | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:30>) |
| `TurnOutcome.__init__` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:31>) |
| `TurnOutcome.record` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:36>) |
| `TurnOutcome.artifacts` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:48>) |
| `TurnOutcome.paused_response` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:58>) |
| `append_artifacts` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/turn_outcome.py:70>) |

## project_identity.py

启动、HTTP、模型和外围基础设施；33 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/project_identity.py:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `project_identity` | function | [9](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/project_identity.py:9>) |

## prompts/consolidation_prompts.py

记忆整理提示模板；127 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/consolidation_prompts.py:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_observation_decision_prompt` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/consolidation_prompts.py:42>) |
| `format_merge_observations_prompt` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/consolidation_prompts.py:82>) |
| `format_page_compose_prompt` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/consolidation_prompts.py:112>) |

## prompts/file_crystal_prompts.py

记忆整理提示模板；68 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/file_crystal_prompts.py:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_crystal_prompt` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/file_crystal_prompts.py:52>) |
| `format_pyramid_prompt` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/file_crystal_prompts.py:61>) |

## prompts/memory_prompts.py

记忆整理提示模板；101 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/memory_prompts.py:1>)。

## prompts/narrative_prompts.py

记忆整理提示模板；153 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/narrative_prompts.py:1>)。

依赖：`time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_narrative_prompt` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/narrative_prompts.py:61>) |
| `format_merge_story_prompt` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/narrative_prompts.py:94>) |
| `format_chain_consolidation_prompt` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/prompts/narrative_prompts.py:128>) |

## public/agents.css

浏览器页面、交互与展示；79 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.css:1>)。

## public/agents.js

浏览器页面、交互与展示；150 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:2>) |
| `label` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:4>) |
| `escape` | function | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:5>) |
| `escape / callback@6` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:6>) |
| `api` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:18>) |
| `catalog` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:26>) |
| `catalog / callback@28` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:28>) |
| `catalog / callback@28` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:28>) |
| `header` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:30>) |
| `message` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:33>) |
| `action` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:36>) |
| `callback@2 / callback@42` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:42>) |
| `chooseForNewTopic` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:46>) |
| `chooseForNewTopic / callback@52` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:52>) |
| `chooseForNewTopic / callback@52` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:52>) |
| `chooseForNewTopic / callback@55` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:55>) |
| `picker.querySelector("[data-ag-close]").onclick` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:63>) |
| `picker.querySelector("#agent-open-manager").onclick` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:64>) |
| `picker.querySelector("#agent-open-manager").onclick / callback@64` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:64>) |
| `chooseForNewTopic / callback@65` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:65>) |
| `picker.querySelector("form").onsubmit` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:66>) |
| `openManager` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:82>) |
| `openManager / callback@84` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:84>) |
| `openManager / callback@86` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:86>) |
| `manager.querySelector("[data-ag-close]").onclick` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:99>) |
| `openManager / callback@100` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:100>) |
| `openManager / callback@100 / callback@100` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:100>) |
| `manager.querySelector(".ag-profile-list").onclick` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:101>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@105` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:105>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@106` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:106>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@106 / callback@112` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:112>) |
| `manager.querySelector("form").onsubmit` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:123>) |
| `manager.querySelector("form").onsubmit / callback@126` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:126>) |
| `callback@2 / callback@139` | function | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:139>) |
| `callback@2 / callback@139 / callback@145` | function | [145](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:145>) |
| `callback@2 / callback@139 / callback@146` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/agents.js:146>) |

## public/chat_identity.js

浏览器页面、交互与展示；125 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:2>) |
| `requestId` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:4>) |
| `keys` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:8>) |
| `dedupe` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:20>) |
| `dedupe / callback@22` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:22>) |
| `dedupe / callback@22 / callback@28` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:28>) |
| `dedupe / callback@22 / callback@35` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:35>) |
| `dedupe / callback@22 / callback@36` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:36>) |
| `contains` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:40>) |
| `contains / callback@42` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:42>) |
| `contains / callback@42 / callback@43` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:43>) |
| `stepKeys` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:46>) |
| `dedupeProcess` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:56>) |
| `dedupeProcess / callback@58` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:58>) |
| `dedupeProcess / callback@58 / callback@62` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:62>) |
| `dedupeProcess / callback@58 / callback@62 / callback@64` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:64>) |
| `dedupeProcess / callback@58 / callback@62 / callback@78` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:78>) |
| `dedupeProcess / callback@58 / callback@82` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:82>) |
| `dedupeProcess / callback@58 / callback@82` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:82>) |
| `dedupeProcess / callback@58 / callback@84` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:84>) |
| `placeProcessBeforeReply` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:90>) |
| `placeProcessBeforeReply / callback@92` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:92>) |
| `placeProcessBeforeReply / callback@93` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:93>) |
| `alignProcessMessages` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:98>) |
| `alignProcessMessages / callback@105` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/chat_identity.js:105>) |

## public/cmn-viz.html

浏览器页面、交互与展示；941 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `initGraph` | function | [411](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:411>) |
| `initGraph / callback@430` | function | [430](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:430>) |
| `initGraph / callback@441` | function | [441](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:441>) |
| `initGraph / callback@444` | function | [444](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:444>) |
| `initGraph / callback@447` | function | [447](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:447>) |
| `updateZoomDisplay` | function | [450](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:450>) |
| `dagreLayout` | function | [457](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:457>) |
| `dagreLayout / callback@460` | function | [460](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:460>) |
| `dagreLayout / callback@462` | function | [462](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:462>) |
| `dagreLayout / callback@465` | function | [465](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:465>) |
| `dagreLayout / callback@471` | function | [471](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:471>) |
| `renderGraph` | function | [478](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:478>) |
| `renderGraph / callback@492` | function | [492](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:492>) |
| `renderGraph / callback@495` | function | [495](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:495>) |
| `renderGraph / callback@530` | function | [530](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:530>) |
| `renderGraph / callback@577` | function | [577](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:577>) |
| `wrapText` | function | [583](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:583>) |
| `showDetail` | function | [603](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:603>) |
| `hideDetail` | function | [654](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:654>) |
| `escapeHtml` | function | [659](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:659>) |
| `escapeHtml / callback@661` | function | [661](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:661>) |
| `formatTs` | function | [663](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:663>) |
| `loadView` | function | [669](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:669>) |
| `loadView / callback@671` | function | [671](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:671>) |
| `showLoading` | function | [718](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:718>) |
| `updateStatus` | function | [722](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:722>) |
| `renderNetworkLegend` | function | [727](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:727>) |
| `renderRelationsLegend` | function | [739](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:739>) |
| `renderRelationsLegend / callback@741` | function | [741](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:741>) |
| `renderPyramidLegend` | function | [752](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:752>) |
| `renderSidebar` | function | [762](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:762>) |
| `loadFileList` | function | [834](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:834>) |
| `loadFileList / callback@843` | function | [843](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:843>) |
| `loadFileList / callback@857` | function | [857](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:857>) |
| `loadFileList / callback@857 / callback@858` | function | [858](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:858>) |
| `loadFileList / callback@857 / callback@858 / callback@860` | function | [860](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:860>) |
| `callback@871` | function | [871](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:871>) |
| `callback@871 / callback@877` | function | [877](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:877>) |
| `callback@891` | function | [891](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:891>) |
| `callback@899` | function | [899](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:899>) |
| `callback@904` | function | [904](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:904>) |
| `callback@909` | function | [909](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:909>) |
| `callback@914` | function | [914](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:914>) |
| `callback@922` | function | [922](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:922>) |
| `callback@930` | function | [930](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:930>) |
| `callback@930 / callback@932` | function | [932](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/cmn-viz.html:932>) |

## public/collaboration.js

浏览器页面、交互与展示；275 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:2>) |
| `esc` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:4>) |
| `esc / callback@5` | function | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:5>) |
| `current` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:6>) |
| `readDismissals` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:11>) |
| `readDismissals / callback@15` | function | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:15>) |
| `dismissalId` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:19>) |
| `isDismissed` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:20>) |
| `api` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:38>) |
| `show` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:45>) |
| `show / callback@49` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:49>) |
| `switchView` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:51>) |
| `card` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:58>) |
| `renderSnapshot` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:67>) |
| `renderSnapshot / callback@76` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:76>) |
| `renderSnapshot / callback@99` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:99>) |
| `refresh` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:108>) |
| `setDismissed` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:122>) |
| `setDismissed / callback@123` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:123>) |
| `openConversation` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:135>) |
| `continueHere` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:140>) |
| `continueHere / callback@146` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:146>) |
| `continueHere / callback@148` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:148>) |
| `continueHere / callback@150` | function | [150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:150>) |
| `callback@2 / callback@153` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:153>) |
| `callback@2 / callback@153 / callback@176` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:176>) |
| `renderHistory` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:192>) |
| `renderHistory / callback@196` | function | [196](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:196>) |
| `renderHistory / callback@200` | function | [200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:200>) |
| `callback@2 / callback@210` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:210>) |
| `callback@2 / callback@210 / callback@220` | function | [220](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:220>) |
| `button.onclick` | function | [229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:229>) |
| `button.onclick / callback@237` | function | [237](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:237>) |
| `button.onclick / callback@242` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:242>) |
| `dialog.querySelector("[data-close]").onclick` | function | [247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:247>) |
| `form.onsubmit` | function | [250](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:250>) |
| `callback@2 / callback@266` | function | [266](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:266>) |
| `callback@2 / callback@272` | function | [272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/collaboration.js:272>) |

## public/companion-sidebar.js

浏览器页面、交互与展示；217 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:2>) |
| `escape` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:18>) |
| `escape / callback@19` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:19>) |
| `icon` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:20>) |
| `name` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:21>) |
| `label` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:22>) |
| `save` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:31>) |
| `groupTopics` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:33>) |
| `groupTopics / callback@34` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:34>) |
| `order` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:41>) |
| `order / callback@41` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:41>) |
| `groupTopics / callback@42` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:42>) |
| `groupTopics / callback@42` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:42>) |
| `rerender` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:46>) |
| `refreshProfiles` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:54>) |
| `sectionTitle` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:65>) |
| `render` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:71>) |
| `render / callback@74` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:74>) |
| `render / callback@88` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:88>) |
| `render / callback@103` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:103>) |
| `render / callback@143` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:143>) |
| `render / callback@162` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:162>) |
| `handleAction` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:166>) |
| `welcomeHTML` | function | [190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:190>) |
| `welcomeHTML / callback@192` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:192>) |
| `welcomeHTML / callback@192` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:192>) |
| `welcomeHTML / callback@198` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:198>) |
| `callback@2 / callback@203` | function | [203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/companion-sidebar.js:203>) |

## public/index.html

浏览器页面、交互与展示；10968 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `getTheme` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6>) |
| `syncFrameColor` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:71>) |
| `syncFrameColor / callback@81` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:81>) |
| `setTheme` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:85>) |
| `callback@1493` | function | [1493](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1493>) |
| `_notifyKeyErr` | function | [1499](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1499>) |
| `_notifyKeyErr / callback@1503` | function | [1503](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1503>) |
| `_notifyNetErr` | function | [1505](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1505>) |
| `_notifyNetErr / callback@1509` | function | [1509](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1509>) |
| `_b64ToBytes` | function | [1547](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1547>) |
| `_bytesToB64` | function | [1554](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1554>) |
| `_decrypt` | function | [1564](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1564>) |
| `_encrypt` | function | [1574](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1574>) |
| `_refreshKeyFromLS` | function | [1586](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1586>) |
| `_wrapResp` | function | [1598](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1598>) |
| `window.fetch` | function | [1617](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1617>) |
| `window.fetch / callback@1632` | function | [1632](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1632>) |
| `window.fetch / callback@1632 / callback@1637` | function | [1637](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1637>) |
| `window.fetch / callback@1632 / callback@1638` | function | [1638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1638>) |
| `window.fetch / callback@1644` | function | [1644](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1644>) |
| `window.fetch / callback@1645` | function | [1645](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1645>) |
| `callback@1658` | function | [1658](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1658>) |
| `callback@1659` | function | [1659](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1659>) |
| `saveMemCache` | function | [1664](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1664>) |
| `loadMemCache` | function | [1665](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1665>) |
| `_slimForCache` | function | [1669](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1669>) |
| `_slimForCache / callback@1670` | function | [1670](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1670>) |
| `_slimForCache / callback@1670 / callback@1675` | function | [1675](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1675>) |
| `saveCache` | function | [1682](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1682>) |
| `saveDraft` | function | [1687](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1687>) |
| `loadDraft` | function | [1696](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1696>) |
| `restoreDraft` | function | [1705](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1705>) |
| `restoreScroll` | function | [1716](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1716>) |
| `restoreScroll / callback@1723` | function | [1723](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1723>) |
| `loadCache` | function | [1727](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1727>) |
| `restorePagingFromCache` | function | [1729](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1729>) |
| `cacheFresh` | function | [1730](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1730>) |
| `dropCache` | function | [1731](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1731>) |
| `dropTopicCache` | function | [1732](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1732>) |
| `pruneCache` | function | [1734](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1734>) |
| `initDom` | function | [1735](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1735>) |
| `setBal` | function | [1760](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1760>) |
| `updateBalance` | function | [1765](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1765>) |
| `toggleBannerHidden` | function | [1790](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1790>) |
| `toggleBannerHidden / callback@1792` | function | [1792](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1792>) |
| `normMode` | function | [1800](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1800>) |
| `setBalMode` | function | [1802](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1802>) |
| `setBalMode / callback@1807` | function | [1807](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1807>) |
| `setBalMode / callback@1809` | function | [1809](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1809>) |
| `setBalMode / callback@1809` | function | [1809](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1809>) |
| `applyBalMode` | function | [1811](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1811>) |
| `setWmMode` | function | [1817](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1817>) |
| `applyWmMode` | function | [1823](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1823>) |
| `loadTopbarModes` | function | [1832](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1832>) |
| `updateBalanceBanner` | function | [1843](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1843>) |
| `updateCost` | function | [1871](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1871>) |
| `updateToken` | function | [1880](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1880>) |
| `tokenDisplay.onclick` | function | [1884](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1884>) |
| `showReqModal` | function | [1893](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1893>) |
| `showReqModal / callback@1900` | function | [1900](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1900>) |
| `showReqModal / callback@1901` | function | [1901](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1901>) |
| `showReqModal / callback@1902` | function | [1902](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1902>) |
| `closeReqModal` | function | [1904](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1904>) |
| `copyReqBody` | function | [1909](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1909>) |
| `copyReqBody / callback@1913` | function | [1913](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1913>) |
| `copyReqBody / callback@1913 / callback@1915` | function | [1915](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1915>) |
| `copyReqBody / callback@1916` | function | [1916](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1916>) |
| `setSt` | function | [1920](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1920>) |
| `pad2` | function | [1932](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1932>) |
| `ts` | function | [1933](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1933>) |
| `_legacyCopy` | function | [1936](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1936>) |
| `copyProcThinking` | function | [1945](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1945>) |
| `copyProcThinking / callback@1946` | function | [1946](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1946>) |
| `copyProcThinking / callback@1955` | function | [1955](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1955>) |
| `copyProcThinking / callback@1955` | function | [1955](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1955>) |
| `copyProcThinking / callback@1956` | function | [1956](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1956>) |
| `copyProcThinking / callback@1956` | function | [1956](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1956>) |
| `copyProcThinking / callback@1962` | function | [1962](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1962>) |
| `copyProcThinking / callback@1964` | function | [1964](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1964>) |
| `copyProcThinking / callback@1985` | function | [1985](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1985>) |
| `copyMsg` | function | [1988](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1988>) |
| `done` | function | [1993](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1993>) |
| `done / callback@1993` | function | [1993](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1993>) |
| `copyMsg / callback@1994` | function | [1994](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1994>) |
| `fmt` | function | [1998](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:1998>) |
| `fmt / callback@2003` | function | [2003](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2003>) |
| `fmtThink` | function | [2013](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2013>) |
| `closeSidebar` | function | [2020](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2020>) |
| `openSidebar` | function | [2021](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2021>) |
| `setSidebarOpen` | function | [2022](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2022>) |
| `setSidebarOpen / callback@2023` | function | [2023](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2023>) |
| `setSidebarOpen / callback@2035` | function | [2035](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2035>) |
| `setSidebarOpen / callback@2035 / callback@2035` | function | [2035](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2035>) |
| `toggleSidebar` | function | [2037](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2037>) |
| `syncWorkingDots` | function | [2042](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2042>) |
| `syncWorkingDots / callback@2047` | function | [2047](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2047>) |
| `ssInit` | function | [2063](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2063>) |
| `ssInit / callback@2068` | function | [2068](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2068>) |
| `ssInit / callback@2068 / callback@2073` | function | [2073](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2073>) |
| `ssInit / callback@2075` | function | [2075](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2075>) |
| `ssInit / callback@2080` | function | [2080](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2080>) |
| `ssClear` | function | [2083](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2083>) |
| `ssExit` | function | [2088](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2088>) |
| `ssStatus` | function | [2094](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2094>) |
| `ssRun` | function | [2096](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2096>) |
| `ssHighlight` | function | [2114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2114>) |
| `_renderSearchResults` | function | [2129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2129>) |
| `_renderSearchResults / callback@2150` | function | [2150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2150>) |
| `_renderSearchResults / callback@2154` | function | [2154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2154>) |
| `item.onclick` | function | [2155](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2155>) |
| `ssGoto` | function | [2165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2165>) |
| `ssScrollToMsg` | function | [2171](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2171>) |
| `ssScrollToMsg / callback@2176` | function | [2176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2176>) |
| `ssScrollToMsg / callback@2176 / callback@2176` | function | [2176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2176>) |
| `ssScrollToMsg / callback@2180` | function | [2180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2180>) |
| `ssScrollToMsg / callback@2180 / callback@2180` | function | [2180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2180>) |
| `ssFlashByText` | function | [2186](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2186>) |
| `ssFlashByText / callback@2194` | function | [2194](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2194>) |
| `ssFlashByText / callback@2194 / callback@2194` | function | [2194](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2194>) |
| `renderTopics` | function | [2200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2200>) |
| `createTopicRow` | function | [2213](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2213>) |
| `item.onkeydown` | function | [2225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2225>) |
| `createTopicRow / callback@2226` | function | [2226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2226>) |
| `createTopicRow / callback@2226 / callback@2226` | function | [2226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2226>) |
| `createTopicRow / callback@2246` | function | [2246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2246>) |
| `actions.querySelector('.act-rename').onclick` | function | [2249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2249>) |
| `actions.querySelector('.act-delete').onclick` | function | [2250](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2250>) |
| `closeTopicSwipe` | function | [2258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2258>) |
| `deleteTopicItem` | function | [2266](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2266>) |
| `deleteTopicItem / callback@2267` | function | [2267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2267>) |
| `deleteTopicItem / callback@2272` | function | [2272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2272>) |
| `deleteTopicItem / callback@2275` | function | [2275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2275>) |
| `deleteTopicItem / callback@2284` | function | [2284](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2284>) |
| `deleteTopicItem / callback@2296` | function | [2296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2296>) |
| `deleteTopicItem / callback@2306` | function | [2306](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2306>) |
| `renameTopicItem` | function | [2319](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2319>) |
| `chatNearBottom` | function | [2334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2334>) |
| `updateJumpBtn` | function | [2335](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2335>) |
| `jumpBottom` | function | [2336](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2336>) |
| `lazyThink` | function | [2343](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2343>) |
| `lazyThink / callback@2371` | function | [2371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2371>) |
| `lazyThink / callback@2371` | function | [2371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2371>) |
| `lazyThink / callback@2383` | function | [2383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2383>) |
| `smoothBubbleResize` | function | [2395](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2395>) |
| `_renderSig` | function | [2404](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2404>) |
| `render` | function | [2419](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2419>) |
| `render / callback@2453` | function | [2453](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2453>) |
| `render / callback@2453` | function | [2453](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2453>) |
| `render / callback@2456` | function | [2456](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2456>) |
| `_lmr.onclick` | function | [2470](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2470>) |
| `render / callback@2500` | function | [2500](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2500>) |
| `render / callback@2501` | function | [2501](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2501>) |
| `loadTopics` | function | [2570](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2570>) |
| `newTopic` | function | [2598](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2598>) |
| `newTopic / callback@2615` | function | [2615](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2615>) |
| `sameChatView` | function | [2637](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2637>) |
| `switchTopic` | function | [2638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2638>) |
| `dedupeMsgs` | function | [2749](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2749>) |
| `_loadHintEl` | function | [2755](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2755>) |
| `_loadBegin` | function | [2756](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2756>) |
| `_loadBegin / callback@2769` | function | [2769](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2769>) |
| `_loadEnd` | function | [2776](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2776>) |
| `_loadEnd / callback@2787` | function | [2787](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2787>) |
| `_mapServerMsgs` | function | [2797](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2797>) |
| `_mapServerMsgs / callback@2826` | function | [2826](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2826>) |
| `loadMessages` | function | [2836](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2836>) |
| `loadNewMessages` | function | [2891](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2891>) |
| `_msgChars` | function | [2961](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2961>) |
| `_loadMoreRowHTML` | function | [2963](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2963>) |
| `_syncLoadMoreRow` | function | [2972](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2972>) |
| `loadMoreMessages` | function | [2977](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:2977>) |
| `_maybeAutoFill` | function | [3022](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3022>) |
| `_scheduleAutoFill` | function | [3027](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3027>) |
| `setupScrollLoad` | function | [3029](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3029>) |
| `setupScrollLoad / callback@3032` | function | [3032](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3032>) |
| `setupScrollLoad / callback@3032 / callback@3038` | function | [3038](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3038>) |
| `setupScrollLoad / callback@3049` | function | [3049](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3049>) |
| `setupScrollLoad / callback@3054` | function | [3054](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3054>) |
| `_pullEnd` | function | [3063](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3063>) |
| `_pullEnd / callback@3069` | function | [3069](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3069>) |
| `setupScrollLoad / callback@3078` | function | [3078](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3078>) |
| `mid` | function | [3088](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3088>) |
| `makeLiveProc` | function | [3089](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3089>) |
| `applyWorkingData` | function | [3095](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3095>) |
| `applyWorkingData / callback@3103` | function | [3103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3103>) |
| `renderAskUserCard` | function | [3123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3123>) |
| `renderAskUserCard / callback@3130` | function | [3130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3130>) |
| `renderAskUserCard / callback@3157` | function | [3157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3157>) |
| `renderAskUserCard / callback@3160` | function | [3160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3160>) |
| `submitAskUserAnswer` | function | [3162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3162>) |
| `submitAskUserAnswer / callback@3175` | function | [3175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3175>) |
| `submitAskUserAnswer / callback@3176` | function | [3176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3176>) |
| `submitAskUserAnswer / callback@3179` | function | [3179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3179>) |
| `_splitInterMark` | function | [3189](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3189>) |
| `procSummary` | function | [3193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3193>) |
| `procBodyHTML` | function | [3229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3229>) |
| `syncLiveThinkBody` | function | [3258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3258>) |
| `_isAtBottom` | function | [3287](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3287>) |
| `_scrollToBottom` | function | [3290](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3290>) |
| `_bindProcScroll` | function | [3293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3293>) |
| `handler` | function | [3295](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3295>) |
| `_unbindProcScroll` | function | [3312](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3312>) |
| `updateProcDom` | function | [3321](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3321>) |
| `toggleProc` | function | [3355](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3355>) |
| `_pendingThinkMids` | function | [3403](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3403>) |
| `_ensureProcThinking` | function | [3410](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3410>) |
| `_hydrateOpenProcs` | function | [3434](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3434>) |
| `finalizeLiveProc` | function | [3444](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3444>) |
| `finalizeAllLiveProcs` | function | [3459](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3459>) |
| `cleanupLiveMsgs` | function | [3477](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3477>) |
| `_fixToolStep` | function | [3505](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3505>) |
| `groupProcess` | function | [3514](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3514>) |
| `flush` | function | [3517](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3517>) |
| `isBoundary` | function | [3524](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3524>) |
| `_seenKey` | function | [3558](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3558>) |
| `resendByUid` | function | [3560](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3560>) |
| `tsTopic` | function | [3566](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3566>) |
| `fillEmptySuggestions` | function | [3575](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3575>) |
| `fillEmptySuggestions / callback@3578` | function | [3578](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3578>) |
| `fillEmptySuggestions / callback@3579` | function | [3579](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3579>) |
| `fillEmptySuggestions / callback@3583` | function | [3583](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3583>) |
| `checkAgentActive` | function | [3594](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3594>) |
| `recoverPendingReply` | function | [3603](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3603>) |
| `quitRecovery` | function | [3612](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3612>) |
| `recoverPendingReply / callback@3613` | function | [3613](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3613>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3645>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3645>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3645>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3646>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3646>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3646>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3647>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3647>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3647>) |
| `readFileB64` | function | [3665](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3665>) |
| `readFileB64 / callback@3666` | function | [3666](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3666>) |
| `reader.onload` | function | [3668](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3668>) |
| `reader.onerror` | function | [3669](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3669>) |
| `uploadChatFile` | function | [3674](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3674>) |
| `uploadChatFile / callback@3685` | function | [3685](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3685>) |
| `uploadChatFile / callback@3693` | function | [3693](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3693>) |
| `onFileSelect` | function | [3698](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3698>) |
| `uploadFbFile` | function | [3704](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3704>) |
| `onFbUploadSelect` | function | [3717](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3717>) |
| `dragZoneFor` | function | [3728](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3728>) |
| `updateDropHints` | function | [3736](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3736>) |
| `callback@3741` | function | [3741](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3741>) |
| `callback@3741 / callback@3742` | function | [3742](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3742>) |
| `callback@3748` | function | [3748](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3748>) |
| `callback@3751` | function | [3751](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3751>) |
| `callback@3751 / callback@3761` | function | [3761](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3761>) |
| `callback@3751 / callback@3763` | function | [3763](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3763>) |
| `callback@3769` | function | [3769](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3769>) |
| `callback@3769 / callback@3773` | function | [3773](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3773>) |
| `callback@3769 / callback@3782` | function | [3782](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3782>) |
| `callback@3769 / callback@3790` | function | [3790](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3790>) |
| `callback@3769 / callback@3797` | function | [3797](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3797>) |
| `callback@3769 / callback@3798` | function | [3798](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3798>) |
| `callback@3769 / callback@3804` | function | [3804](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3804>) |
| `callback@3769 / callback@3812` | function | [3812](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3812>) |
| `bMin.onclick` | function | [3818](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3818>) |
| `bClose.onclick` | function | [3820](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3820>) |
| `_syncMaxIcon` | function | [3822](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3822>) |
| `winToggleMax` | function | [3829](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3829>) |
| `uploadFile` | function | [3833](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3833>) |
| `attachVisionHintHtml` | function | [3846](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3846>) |
| `renderAttachPreview` | function | [3866](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3866>) |
| `removeAttach` | function | [3882](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3882>) |
| `resendMsg` | function | [3884](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3884>) |
| `resendMsg / callback@3901` | function | [3901](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3901>) |
| `_doSendInner` | function | [3905](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3905>) |
| `ownsSendView` | function | [3916](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3916>) |
| `_doSendInner / callback@3921` | function | [3921](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3921>) |
| `_doSendInner / callback@3940` | function | [3940](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3940>) |
| `_doSendInner / callback@3963` | function | [3963](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3963>) |
| `_doSendInner / callback@3984` | function | [3984](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:3984>) |
| `_doSendInner / callback@4009` | function | [4009](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4009>) |
| `_doSendInner / callback@4009` | function | [4009](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4009>) |
| `_doSendInner / callback@4009` | function | [4009](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4009>) |
| `_doSendInner / callback@4010` | function | [4010](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4010>) |
| `_doSendInner / callback@4010` | function | [4010](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4010>) |
| `_doSendInner / callback@4010` | function | [4010](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4010>) |
| `_doSendInner / callback@4064` | function | [4064](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4064>) |
| `_doSendInner / callback@4065` | function | [4065](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4065>) |
| `_doSendInner / callback@4073` | function | [4073](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4073>) |
| `_doSendInner / callback@4073` | function | [4073](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4073>) |
| `_doSendInner / callback@4073` | function | [4073](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4073>) |
| `_doSendInner / callback@4074` | function | [4074](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4074>) |
| `_doSendInner / callback@4074` | function | [4074](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4074>) |
| `_doSendInner / callback@4074` | function | [4074](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4074>) |
| `_doSendInner / callback@4075` | function | [4075](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4075>) |
| `_doSendInner / callback@4075` | function | [4075](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4075>) |
| `_doSendInner / callback@4075` | function | [4075](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4075>) |
| `_setBtnStopping` | function | [4190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4190>) |
| `_setBtnSending` | function | [4197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4197>) |
| `toggleSend` | function | [4204](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4204>) |
| `stopThinking` | function | [4212](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4212>) |
| `doSend` | function | [4224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4224>) |
| `window.onKey` | function | [4248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4248>) |
| `callback@4257` | function | [4257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4257>) |
| `callback@4257 / callback@4259` | function | [4259](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4259>) |
| `callback@4257 / callback@4267` | function | [4267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4267>) |
| `callback@4257 / callback@4283` | function | [4283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4283>) |
| `callback@4257 / callback@4297` | function | [4297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4297>) |
| `callback@4257 / callback@4302` | function | [4302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4302>) |
| `sidebarOpen` | function | [4313](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4313>) |
| `callback@4314` | function | [4314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4314>) |
| `callback@4321` | function | [4321](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4321>) |
| `callback@4390` | function | [4390](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4390>) |
| `callback@4390 / callback@4408` | function | [4408](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4408>) |
| `callback@4390 / callback@4417` | function | [4417](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4417>) |
| `callback@4390 / callback@4417 / callback@4421` | function | [4421](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4421>) |
| `callback@4390 / callback@4426` | function | [4426](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4426>) |
| `callback@4452` | function | [4452](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4452>) |
| `_fbSvg` | function | [4475](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4475>) |
| `fileTypeIcon` | function | [4478](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4478>) |
| `syncFbBtn` | function | [4492](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4492>) |
| `updateFbLayout` | function | [4494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4494>) |
| `toggleFileBrowser` | function | [4507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4507>) |
| `openFileBrowser` | function | [4508](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4508>) |
| `closeFileBrowser` | function | [4529](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4529>) |
| `closeFileBrowser / callback@4549` | function | [4549](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4549>) |
| `loadWorkspaceFiles` | function | [4557](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4557>) |
| `loadWorkspaceFiles / callback@4568` | function | [4568](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4568>) |
| `loadWorkspaceFiles / callback@4570` | function | [4570](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4570>) |
| `renderFileBrowser` | function | [4573](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4573>) |
| `renderFileBrowser / callback@4601` | function | [4601](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4601>) |
| `navigateToDir` | function | [4674](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4674>) |
| `navigateToWorkspace` | function | [4679](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4679>) |
| `navigateBack` | function | [4683](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4683>) |
| `toggleFileSelection` | function | [4694](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4694>) |
| `updateFileSelectionUI` | function | [4701](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4701>) |
| `updateFileSelectionUI / callback@4702` | function | [4702](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4702>) |
| `fbFullPath` | function | [4730](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4730>) |
| `clearFileSelection` | function | [4734](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4734>) |
| `deleteMissionFile` | function | [4739](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4739>) |
| `deleteMissionFile / callback@4743` | function | [4743](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4743>) |
| `deleteMissionFile / callback@4744` | function | [4744](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4744>) |
| `deleteMissionFile / callback@4745` | function | [4745](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4745>) |
| `xferFmtB` | function | [4751](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4751>) |
| `xferPctText` | function | [4752](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4752>) |
| `xferAdd` | function | [4759](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4759>) |
| `runXfer` | function | [4765](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4765>) |
| `done` | function | [4771](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4771>) |
| `xferRunUpload` | function | [4778](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4778>) |
| `reader.onerror` | function | [4780](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4780>) |
| `reader.onload` | function | [4781](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4781>) |
| `reader.onload / callback@4787` | function | [4787](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4787>) |
| `xhr.upload.onprogress` | function | [4792](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4792>) |
| `xhr.onload` | function | [4795](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4795>) |
| `xhr.onload / callback@4798` | function | [4798](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4798>) |
| `xhr.onload / callback@4800` | function | [4800](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4800>) |
| `xhr.onerror` | function | [4812](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4812>) |
| `reader.onload / callback@4814` | function | [4814](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4814>) |
| `xferRunDownload` | function | [4818](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4818>) |
| `xferRunDownload / callback@4819` | function | [4819](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4819>) |
| `pump` | function | [4824](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4824>) |
| `pump / callback@4825` | function | [4825](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4825>) |
| `xferRunDownload / callback@4834` | function | [4834](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4834>) |
| `xferRunDownload / callback@4834 / callback@4838` | function | [4838](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4838>) |
| `xferRunDownload / callback@4840` | function | [4840](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4840>) |
| `xferRetry` | function | [4842](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4842>) |
| `xferClearDone` | function | [4846](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4846>) |
| `xferClearDone / callback@4847` | function | [4847](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4847>) |
| `toggleXferPanel` | function | [4850](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4850>) |
| `renderXferBar` | function | [4858](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4858>) |
| `renderXfer` | function | [4864](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4864>) |
| `wpIsWeb` | function | [4908](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4908>) |
| `wpHostOf` | function | [4909](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4909>) |
| `wpOriginOf` | function | [4910](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4910>) |
| `wpPathOf` | function | [4911](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4911>) |
| `wpEl` | function | [4914](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4914>) |
| `wpSetHead` | function | [4917](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4917>) |
| `wpGeom` | function | [4926](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4926>) |
| `wpSaveGeom` | function | [4938](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4938>) |
| `wpClamp` | function | [4939](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4939>) |
| `wpApplyGeom` | function | [4949](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4949>) |
| `wpInitPip` | function | [4957](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4957>) |
| `down` | function | [4962](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4962>) |
| `wpInitPip / callback@4970` | function | [4970](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4970>) |
| `wpInitPip / callback@4974` | function | [4974](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4974>) |
| `wpInitPip / callback@4975` | function | [4975](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4975>) |
| `wpInitPip / callback@4984` | function | [4984](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4984>) |
| `wpInitPip / callback@4990` | function | [4990](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4990>) |
| `wpInitPip / callback@4991` | function | [4991](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4991>) |
| `wpTick` | function | [4999](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:4999>) |
| `wpStopTimers` | function | [5003](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5003>) |
| `wpShowState` | function | [5007](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5007>) |
| `wpLoad` | function | [5049](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5049>) |
| `fr.onload` | function | [5062](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5062>) |
| `wpLoad / callback@5063` | function | [5063](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5063>) |
| `openWebPip` | function | [5070](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5070>) |
| `openWebPip / callback@5086` | function | [5086](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5086>) |
| `openWebPip / callback@5087` | function | [5087](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5087>) |
| `openWebPip / callback@5092` | function | [5092](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5092>) |
| `wpMinimize` | function | [5096](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5096>) |
| `closeWebPip` | function | [5102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5102>) |
| `wpChipClose` | function | [5111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5111>) |
| `wpAct` | function | [5113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5113>) |
| `wpOpenExternal` | function | [5120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5120>) |
| `wpOpenWindow` | function | [5130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5130>) |
| `callback@5138` | function | [5138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5138>) |
| `fvExt` | function | [5161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5161>) |
| `fvKind` | function | [5162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5162>) |
| `fvUrl` | function | [5171](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5171>) |
| `fvFind` | function | [5175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5175>) |
| `openImgLightbox` | function | [5176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5176>) |
| `closeImgLightbox` | function | [5182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5182>) |
| `fvIsOpen` | function | [5183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5183>) |
| `openViewerByIdx` | function | [5184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5184>) |
| `closeViewer` | function | [5193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5193>) |
| `fvPrev` | function | [5199](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5199>) |
| `fvNext` | function | [5200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5200>) |
| `fvDownload` | function | [5201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5201>) |
| `fvRender` | function | [5206](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5206>) |
| `fvRender / callback@5227` | function | [5227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5227>) |
| `fvRender / callback@5227` | function | [5227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5227>) |
| `fvRender / callback@5232` | function | [5232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5232>) |
| `_assetTime` | function | [5246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5246>) |
| `p` | function | [5246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5246>) |
| `toggleAssetView` | function | [5247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5247>) |
| `closeAssetView` | function | [5248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5248>) |
| `openAssetView` | function | [5256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5256>) |
| `openAssetView / callback@5267` | function | [5267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5267>) |
| `openAssetView / callback@5268` | function | [5268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5268>) |
| `openAssetView / callback@5269` | function | [5269](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5269>) |
| `openAssetView / callback@5269 / callback@5272` | function | [5272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5272>) |
| `openAssetView / callback@5269 / callback@5273` | function | [5273](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5273>) |
| `openAssetView / callback@5269 / callback@5274` | function | [5274](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5274>) |
| `renderAssetPanel` | function | [5277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5277>) |
| `renderAssetPanel / callback@5283` | function | [5283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5283>) |
| `renderAssetPanel / callback@5283 / callback@5287` | function | [5287](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5287>) |
| `openAssetViewerIdx` | function | [5304](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5304>) |
| `fbSelectRange` | function | [5317](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5317>) |
| `fbSelectAll` | function | [5326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5326>) |
| `downloadSelectedFiles` | function | [5331](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5331>) |
| `deleteSelectedFiles` | function | [5341](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5341>) |
| `deleteSelectedFiles / callback@5343` | function | [5343](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5343>) |
| `deleteSelectedFiles / callback@5347` | function | [5347](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5347>) |
| `deleteSelectedFiles / callback@5347 / callback@5350` | function | [5350](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5350>) |
| `deleteSelectedFiles / callback@5347 / callback@5351` | function | [5351](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5351>) |
| `deleteSelectedFiles / callback@5347 / callback@5356` | function | [5356](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5356>) |
| `finishBatchDelete` | function | [5358](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5358>) |
| `renameSelectedFile` | function | [5365](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5365>) |
| `renameSelectedFile / callback@5371` | function | [5371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5371>) |
| `renameSelectedFile / callback@5372` | function | [5372](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5372>) |
| `renameSelectedFile / callback@5376` | function | [5376](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5376>) |
| `copySelectedFiles` | function | [5379](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5379>) |
| `copySelectedFiles / callback@5381` | function | [5381](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5381>) |
| `cutSelectedFiles` | function | [5387](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5387>) |
| `cutSelectedFiles / callback@5389` | function | [5389](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5389>) |
| `pasteFiles` | function | [5394](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5394>) |
| `pasteFiles / callback@5401` | function | [5401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5401>) |
| `pasteFiles / callback@5401 / callback@5413` | function | [5413](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5413>) |
| `pasteFiles / callback@5401 / callback@5414` | function | [5414](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5414>) |
| `pasteFiles / callback@5401 / callback@5419` | function | [5419](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5419>) |
| `finishPaste` | function | [5421](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5421>) |
| `uiDialog` | function | [5435](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5435>) |
| `uiDialog / callback@5438` | function | [5438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5438>) |
| `uiDialog / callback@5438 / callback@5445` | function | [5445](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5445>) |
| `addLabel` | function | [5457](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5457>) |
| `cancelVal` | function | [5509](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5509>) |
| `done` | function | [5510](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5510>) |
| `done / callback@5515` | function | [5515](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5515>) |
| `okVal` | function | [5519](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5519>) |
| `onKey` | function | [5523](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5523>) |
| `uiDialog / callback@5438 / callback@5533` | function | [5533](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5533>) |
| `uiDialog / callback@5438 / callback@5535` | function | [5535](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5535>) |
| `uiDialog / callback@5438 / callback@5538` | function | [5538](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5538>) |
| `uiDialog / callback@5438 / callback@5538 / callback@5538` | function | [5538](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5538>) |
| `uiDialog / callback@5438 / callback@5540` | function | [5540](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5540>) |
| `uiPrompt` | function | [5546](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5546>) |
| `uiConfirm` | function | [5547](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5547>) |
| `uiSelect` | function | [5548](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5548>) |
| `fbMenuHide` | function | [5551](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5551>) |
| `fbCopyText` | function | [5557](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5557>) |
| `fallback` | function | [5558](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5558>) |
| `fbRevealFile` | function | [5570](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5570>) |
| `fbRevealFile / callback@5572` | function | [5572](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5572>) |
| `fbRevealFile / callback@5573` | function | [5573](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5573>) |
| `fbRevealFile / callback@5577` | function | [5577](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5577>) |
| `fbShowContextMenu` | function | [5580](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5580>) |
| `action` | function | [5596](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5596>) |
| `action` | function | [5597](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5597>) |
| `action` | function | [5606](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5606>) |
| `action` | function | [5607](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5607>) |
| `action` | function | [5608](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5608>) |
| `action` | function | [5609](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5609>) |
| `fbShowContextMenu / callback@5615` | function | [5615](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5615>) |
| `el.onmouseenter` | function | [5620](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5620>) |
| `el.onmouseleave` | function | [5621](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5621>) |
| `openPathPicker` | function | [5631](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5631>) |
| `openPathPicker / callback@5638` | function | [5638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5638>) |
| `openPathPicker / callback@5638 / callback@5638` | function | [5638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5638>) |
| `closePathPicker` | function | [5658](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5658>) |
| `closePathPicker / callback@5662` | function | [5662](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5662>) |
| `ppCrumbClick` | function | [5664](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5664>) |
| `loadDir` | function | [5666](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5666>) |
| `loadDir / callback@5676` | function | [5676](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5676>) |
| `loadDir / callback@5678` | function | [5678](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5678>) |
| `renderBreadcrumb` | function | [5681](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5681>) |
| `renderBreadcrumb / callback@5687` | function | [5687](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5687>) |
| `renderPathPicker` | function | [5695](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5695>) |
| `renderPathPicker / callback@5699` | function | [5699](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5699>) |
| `setWorkspace` | function | [5731](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5731>) |
| `setWorkspace / callback@5737` | function | [5737](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5737>) |
| `setWorkspace / callback@5738` | function | [5738](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5738>) |
| `setWorkspace / callback@5739` | function | [5739](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5739>) |
| `callback@5744` | function | [5744](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5744>) |
| `fbPC` | function | [5747](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5747>) |
| `callback@5744 / callback@5748` | function | [5748](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5748>) |
| `callback@5744 / callback@5774` | function | [5774](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5774>) |
| `callback@5744 / callback@5784` | function | [5784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5784>) |
| `callback@5744 / callback@5796` | function | [5796](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5796>) |
| `cXY` | function | [5799](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5799>) |
| `callback@5744 / callback@5796 / callback@5800` | function | [5800](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5800>) |
| `callback@5744 / callback@5796 / callback@5807` | function | [5807](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5807>) |
| `lend` | function | [5835](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5835>) |
| `lend / callback@5840` | function | [5840](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5840>) |
| `callback@5744 / callback@5848` | function | [5848](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5848>) |
| `isSidebarOpen` | function | [5858](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5858>) |
| `onStart` | function | [5859](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5859>) |
| `onMove` | function | [5875](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5875>) |
| `onEnd` | function | [5900](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5900>) |
| `onEnd / callback@5907` | function | [5907](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5907>) |
| `onEnd / callback@5909` | function | [5909](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5909>) |
| `onCancel` | function | [5914](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5914>) |
| `onCancel / callback@5919` | function | [5919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5919>) |
| `callback@5932` | function | [5932](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5932>) |
| `callback@5932 / callback@5937` | function | [5937](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5937>) |
| `checkOmpStatus` | function | [5943](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5943>) |
| `loadThemeSettings` | function | [5962](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5962>) |
| `init` | function | [5989](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:5989>) |
| `init / callback@6019` | function | [6019](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6019>) |
| `init / callback@6021` | function | [6021](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6021>) |
| `init / callback@6043` | function | [6043](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6043>) |
| `init / callback@6043` | function | [6043](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6043>) |
| `init / callback@6049` | function | [6049](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6049>) |
| `init / callback@6052` | function | [6052](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6052>) |
| `init / callback@6052` | function | [6052](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6052>) |
| `init / callback@6056` | function | [6056](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6056>) |
| `init / callback@6107` | function | [6107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6107>) |
| `init / callback@6107` | function | [6107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6107>) |
| `init / callback@6115` | function | [6115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6115>) |
| `init / callback@6116` | function | [6116](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6116>) |
| `init / callback@6118` | function | [6118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6118>) |
| `init / callback@6118 / callback@6122` | function | [6122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6122>) |
| `init / callback@6118 / callback@6122` | function | [6122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6122>) |
| `init / callback@6118 / callback@6122 / callback@6127` | function | [6127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6127>) |
| `init / callback@6118 / callback@6122 / callback@6138` | function | [6138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6138>) |
| `init / callback@6118 / callback@6122 / callback@6142` | function | [6142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6142>) |
| `init / callback@6118 / callback@6122 / callback@6144` | function | [6144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6144>) |
| `init / callback@6118 / callback@6147` | function | [6147](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6147>) |
| `tabSync.onmessage` | function | [6153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6153>) |
| `tabSync.onmessage / callback@6157` | function | [6157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6157>) |
| `init / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6166>) |
| `checkTopicWorking` | function | [6170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6170>) |
| `stale` | function | [6183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6183>) |
| `quit` | function | [6184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6184>) |
| `checkTopicWorking / callback@6187` | function | [6187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6187>) |
| `checkTopicWorking / callback@6187 / callback@6209` | function | [6209](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6209>) |
| `checkTopicWorking / callback@6187 / callback@6210` | function | [6210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6210>) |
| `checkTopicWorking / callback@6187 / callback@6218` | function | [6218](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6218>) |
| `callback@6250` | function | [6250](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6250>) |
| `callback@6250 / callback@6253` | function | [6253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6253>) |
| `callback@6250 / callback@6259` | function | [6259](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6259>) |
| `callback@6283` | function | [6283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6283>) |
| `showChangelog` | function | [6315](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6315>) |
| `closeChangelog` | function | [6341](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6341>) |
| `openSettings` | function | [6352](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6352>) |
| `closeSettings` | function | [6362](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6362>) |
| `openSysMemory` | function | [6368](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6368>) |
| `openSysMemory / callback@6433` | function | [6433](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6433>) |
| `closeSysMemory` | function | [6439](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6439>) |
| `_mmThemeVars` | function | [6442](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6442>) |
| `_renderTextTree` | function | [6452](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6452>) |
| `draw` | function | [6461](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6461>) |
| `draw / callback@6466` | function | [6466](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6466>) |
| `fcApplyTheme` | function | [6491](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6491>) |
| `fcApplyLayout` | function | [6497](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6497>) |
| `fcApplyRouter` | function | [6503](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6503>) |
| `fcToggleSettings` | function | [6510](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6510>) |
| `fcToggleEdit` | function | [6518](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6518>) |
| `fcReRender` | function | [6530](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6530>) |
| `fcCollectX6Data` | function | [6547](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6547>) |
| `fcCollectX6Data / callback@6552` | function | [6552](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6552>) |
| `fcCollectX6Data / callback@6564` | function | [6564](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6564>) |
| `fcSave` | function | [6577](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6577>) |
| `_sig` | function | [6587](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6587>) |
| `_sig / callback@6587` | function | [6587](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6587>) |
| `fcSave / callback@6599` | function | [6599](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6599>) |
| `fcShowNodeEditor` | function | [6611](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6611>) |
| `close` | function | [6629](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6629>) |
| `apply` | function | [6630](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6630>) |
| `ta.onkeydown` | function | [6646](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6646>) |
| `fcWrapText` | function | [6653](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6653>) |
| `fcShowContextMenu` | function | [6669](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6669>) |
| `action` | function | [6676](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6676>) |
| `action` | function | [6677](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6677>) |
| `action` | function | [6678](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6678>) |
| `fcShowContextMenu / callback@6686` | function | [6686](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6686>) |
| `el.onmouseenter` | function | [6690](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6690>) |
| `el.onmouseleave` | function | [6691](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6691>) |
| `fcShowBlankMenu` | function | [6702](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6702>) |
| `el.onmouseenter` | function | [6711](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6711>) |
| `el.onmouseleave` | function | [6712](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6712>) |
| `el.onclick` | function | [6713](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6713>) |
| `fcMarkDirty` | function | [6721](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6721>) |
| `fcApplyEdgeStyle` | function | [6726](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6726>) |
| `fcShowEdgeMenu` | function | [6739](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6739>) |
| `action` | function | [6749](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6749>) |
| `action` | function | [6750](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6750>) |
| `action` | function | [6751](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6751>) |
| `fcShowEdgeMenu / callback@6753` | function | [6753](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6753>) |
| `el.onmouseenter` | function | [6757](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6757>) |
| `el.onmouseleave` | function | [6758](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6758>) |
| `fcHideContextMenu` | function | [6767](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6767>) |
| `fcAddNodeAt` | function | [6774](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6774>) |
| `buildFlowChartX6` | function | [6879](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6879>) |
| `buildFlowChartX6 / callback@6894` | function | [6894](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6894>) |
| `wrap` | function | [6900](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6900>) |
| `createEdge` | function | [6945](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6945>) |
| `validateConnection` | function | [6952](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6952>) |
| `buildFlowChartX6 / callback@6972` | function | [6972](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:6972>) |
| `buildFlowChartX6 / callback@7007` | function | [7007](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7007>) |
| `buildFlowChartX6 / callback@7029` | function | [7029](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7029>) |
| `buildFlowChartX6 / callback@7030` | function | [7030](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7030>) |
| `buildFlowChartX6 / callback@7031` | function | [7031](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7031>) |
| `buildFlowChartX6 / callback@7036` | function | [7036](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7036>) |
| `buildFlowChartX6 / callback@7044` | function | [7044](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7044>) |
| `buildFlowChartX6 / callback@7050` | function | [7050](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7050>) |
| `doFit` | function | [7071](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7071>) |
| `onResize` | function | [7091](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7091>) |
| `buildFlowChartX6 / callback@7096` | function | [7096](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7096>) |
| `buildFlowChartX6 / callback@7104` | function | [7104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7104>) |
| `buildFlowChartX6 / callback@7115` | function | [7115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7115>) |
| `buildFlowChartX6 / callback@7124` | function | [7124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7124>) |
| `buildFlowChartX6 / callback@7132` | function | [7132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7132>) |
| `buildFlowChartX6 / callback@7138` | function | [7138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7138>) |
| `buildFlowChartX6 / callback@7138 / callback@7144` | function | [7144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7144>) |
| `buildFlowChartX6 / callback@7138 / callback@7150` | function | [7150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7150>) |
| `buildFlowChartX6 / callback@7160` | function | [7160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7160>) |
| `_fcStopInertia` | function | [7173](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7173>) |
| `_fcStartInertia` | function | [7176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7176>) |
| `step` | function | [7180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7180>) |
| `buildFlowChartX6 / callback@7193` | function | [7193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7193>) |
| `buildFlowChartX6 / callback@7193 / callback@7252` | function | [7252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7252>) |
| `buildFlowChartX6 / callback@7193 / callback@7252 / callback@7253` | function | [7253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7253>) |
| `preventDefault` | function | [7257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7257>) |
| `buildFlowChartX6 / callback@7274` | function | [7274](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7274>) |
| `buildFlowChartX6 / callback@7329` | function | [7329](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7329>) |
| `buildFlowChartSVG` | function | [7363](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7363>) |
| `collect` | function | [7372](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7372>) |
| `wrap` | function | [7385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7385>) |
| `buildFlowChartSVG / callback@7391` | function | [7391](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7391>) |
| `buildFlowChartSVG / callback@7398` | function | [7398](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7398>) |
| `buildFlowChartSVG / callback@7401` | function | [7401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7401>) |
| `buildFlowChartSVG / callback@7402` | function | [7402](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7402>) |
| `buildFlowChartSVG / callback@7403` | function | [7403](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7403>) |
| `buildFlowChartSVG / callback@7403 / callback@7404` | function | [7404](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7404>) |
| `buildFlowChartSVG / callback@7403 / callback@7405` | function | [7405](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7405>) |
| `buildFlowChartSVG / callback@7411` | function | [7411](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7411>) |
| `getDepth` | function | [7423](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7423>) |
| `getDepth / callback@7423` | function | [7423](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7423>) |
| `buildFlowChartSVG / callback@7425` | function | [7425](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7425>) |
| `buildFlowChartSVG / callback@7425 / callback@7427` | function | [7427](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7427>) |
| `buildFlowChartSVG / callback@7433` | function | [7433](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7433>) |
| `esc` | function | [7435](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7435>) |
| `buildFlowChartSVG / callback@7446` | function | [7446](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7446>) |
| `buildFlowChartSVG / callback@7446 / callback@7447` | function | [7447](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7447>) |
| `buildFlowChartSVG / callback@7463` | function | [7463](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7463>) |
| `buildFlowChartSVG / callback@7463 / callback@7464` | function | [7464](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7464>) |
| `buildFlowChartSVG / callback@7475` | function | [7475](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7475>) |
| `buildFlowChartSVG / callback@7475 / callback@7481` | function | [7481](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7481>) |
| `initFlowChartZoom` | function | [7494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7494>) |
| `clamp` | function | [7500](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7500>) |
| `apply` | function | [7501](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7501>) |
| `loop` | function | [7506](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7506>) |
| `momentum` | function | [7515](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7515>) |
| `initFlowChartZoom / callback@7517` | function | [7517](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7517>) |
| `initFlowChartZoom / callback@7528` | function | [7528](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7528>) |
| `initFlowChartZoom / callback@7545` | function | [7545](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7545>) |
| `end` | function | [7569](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7569>) |
| `initFlowChartZoom / callback@7588` | function | [7588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7588>) |
| `initFlowChartZoom / callback@7588 / callback@7593` | function | [7593](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7593>) |
| `openFlowChart` | function | [7598](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7598>) |
| `openFlowChart / callback@7633` | function | [7633](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7633>) |
| `openFlowChart / callback@7636` | function | [7636](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7636>) |
| `openFlowChart / callback@7639` | function | [7639](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7639>) |
| `_buildTreeFromX6` | function | [7711](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7711>) |
| `_buildTreeFromX6 / callback@7715` | function | [7715](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7715>) |
| `_buildTreeFromX6 / callback@7717` | function | [7717](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7717>) |
| `_buildTreeFromX6 / callback@7731` | function | [7731](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7731>) |
| `attachChildren` | function | [7739](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7739>) |
| `attachChildren / callback@7741` | function | [7741](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7741>) |
| `attachChildren / callback@7745` | function | [7745](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7745>) |
| `closeFlowChart` | function | [7755](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7755>) |
| `esc` | function | [7762](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7762>) |
| `escAttr` | function | [7764](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7764>) |
| `viewSkill` | function | [7765](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7765>) |
| `pushSettingsView` | function | [7778](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7778>) |
| `pushSettingsView / callback@7780` | function | [7780](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7780>) |
| `spBackClick` | function | [7797](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7797>) |
| `settingsBack` | function | [7801](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7801>) |
| `settingsBack / callback@7803` | function | [7803](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7803>) |
| `loadSuggestionSettings` | function | [7825](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7825>) |
| `renderSuggestionSettings` | function | [7832](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7832>) |
| `renderSuggestionSettings / callback@7836` | function | [7836](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7836>) |
| `saveSuggestionEnabled` | function | [7847](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7847>) |
| `saveSuggestionFreq` | function | [7850](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7850>) |
| `generateSuggestionsNow` | function | [7853](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7853>) |
| `loadInterfaceSettings` | function | [7863](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7863>) |
| `seg` | function | [7866](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7866>) |
| `seg / callback@7868` | function | [7868](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7868>) |
| `toggleTaskCostVisible` | function | [7884](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7884>) |
| `updateWmDisplay` | function | [7890](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7890>) |
| `updateWmDisplay / callback@7893` | function | [7893](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7893>) |
| `updateWmDisplay / callback@7893` | function | [7893](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7893>) |
| `updateWmDisplay / callback@7910` | function | [7910](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7910>) |
| `getAvatarObjectURL` | function | [7917](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7917>) |
| `callback@7932` | function | [7932](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7932>) |
| `loadAvatarSettings` | function | [7945](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7945>) |
| `onAvatarFileSelect` | function | [7963](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7963>) |
| `reader.onload` | function | [7968](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7968>) |
| `img.onload` | function | [7970](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7970>) |
| `saveAvatar` | function | [7986](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7986>) |
| `saveAvatar / callback@7990` | function | [7990](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7990>) |
| `resetAvatar` | function | [7994](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7994>) |
| `resetAvatar / callback@7998` | function | [7998](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:7998>) |
| `loadCompressConfig` | function | [8004](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8004>) |
| `loadCompressConfig / callback@8008` | function | [8008](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8008>) |
| `loadCompressConfig / callback@8066` | function | [8066](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8066>) |
| `cfgToolsToggleAll` | function | [8098](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8098>) |
| `cfgToolsFilter` | function | [8110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8110>) |
| `cfgToolsUpdateCount` | function | [8121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8121>) |
| `saveCompressConfig` | function | [8129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8129>) |
| `saveCompressConfig / callback@8162` | function | [8162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8162>) |
| `saveCompressConfig / callback@8173` | function | [8173](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8173>) |
| `loadRecycleBin` | function | [8183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8183>) |
| `recycleRestore` | function | [8211](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8211>) |
| `recycleClearAll` | function | [8223](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8223>) |
| `renderSettingsMenu` | function | [8230](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8230>) |
| `toggleDevMode` | function | [8262](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8262>) |
| `toggleDevMode / callback@8266` | function | [8266](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8266>) |
| `applyDevMode` | function | [8268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8268>) |
| `toggleLlmCache` | function | [8276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8276>) |
| `toggleLlmCache / callback@8280` | function | [8280](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8280>) |
| `toggleLlmCache / callback@8280` | function | [8280](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8280>) |
| `refreshLlmCacheStats` | function | [8282](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8282>) |
| `refreshLlmCacheStats / callback@8285` | function | [8285](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8285>) |
| `refreshLlmCacheStats / callback@8285` | function | [8285](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8285>) |
| `refreshLlmCacheStats / callback@8289` | function | [8289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8289>) |
| `clearLlmCache` | function | [8291](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8291>) |
| `clearLlmCache / callback@8293` | function | [8293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8293>) |
| `clearLlmCache / callback@8293` | function | [8293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8293>) |
| `cpProtoLabel` | function | [8318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8318>) |
| `cpMoney` | function | [8324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8324>) |
| `cpBalBadge` | function | [8326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8326>) |
| `cpPaintBal` | function | [8346](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8346>) |
| `cpQueryBalance` | function | [8353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8353>) |
| `cpQueryBalance / callback@8363` | function | [8363](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8363>) |
| `cpFind` | function | [8386](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8386>) |
| `cpSectionHtml` | function | [8391](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8391>) |
| `openCustomProviderForm` | function | [8421](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8421>) |
| `openCustomProviderForm / callback@8434` | function | [8434](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8434>) |
| `cpProtoBtns` | function | [8450](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8450>) |
| `cpProtoSet` | function | [8459](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8459>) |
| `cpApplyPreset` | function | [8461](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8461>) |
| `cpReadForm` | function | [8474](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8474>) |
| `g` | function | [8476](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8476>) |
| `cpClearKey` | function | [8498](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8498>) |
| `cpParseHeaders` | function | [8507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8507>) |
| `cpBalFormHtml` | function | [8528](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8528>) |
| `cpQueryBalanceForm` | function | [8570](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8570>) |
| `cpQueryBalanceForm / callback@8588` | function | [8588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8588>) |
| `cpResultHtml` | function | [8598](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8598>) |
| `cpModelsHtml` | function | [8632](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8632>) |
| `cpModelsHtml / callback@8633` | function | [8633](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8633>) |
| `cpModelChips` | function | [8646](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8646>) |
| `cpToggleModel` | function | [8656](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8656>) |
| `cpSyncModelBox` | function | [8662](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8662>) |
| `cpSyncModelBox / callback@8667` | function | [8667](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8667>) |
| `cpSelectAll` | function | [8672](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8672>) |
| `cpAddManualModel` | function | [8678](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8678>) |
| `renderCustomProviderForm` | function | [8692](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8692>) |
| `cpProbe` | function | [8741](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8741>) |
| `cpProbe / callback@8759` | function | [8759](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8759>) |
| `cpManualPayload` | function | [8784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8784>) |
| `cpSave` | function | [8793](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8793>) |
| `cpSave / callback@8799` | function | [8799](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8799>) |
| `cpSave / callback@8800` | function | [8800](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8800>) |
| `cpSave / callback@8815` | function | [8815](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8815>) |
| `deleteCustomProvider` | function | [8838](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8838>) |
| `deleteCustomProvider / callback@8850` | function | [8850](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8850>) |
| `loadModelConfig` | function | [8860](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8860>) |
| `loadModelConfig / callback@8864` | function | [8864](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8864>) |
| `loadModelConfig / callback@8868` | function | [8868](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8868>) |
| `toggleKeyEdit` | function | [8976](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8976>) |
| `saveKey` | function | [8999](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:8999>) |
| `saveKey / callback@9011` | function | [9011](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9011>) |
| `deleteKey` | function | [9017](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9017>) |
| `deleteKey / callback@9024` | function | [9024](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9024>) |
| `clearAllKeys` | function | [9030](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9030>) |
| `clearAllKeys / callback@9037` | function | [9037](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9037>) |
| `editLocalLlmMmproj` | function | [9053](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9053>) |
| `editLocalLlmMmproj / callback@9065` | function | [9065](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9065>) |
| `fetchLocalLlmStatus` | function | [9079](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9079>) |
| `fetchLocalLlmStatus / callback@9082` | function | [9082](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9082>) |
| `startLocalLlm` | function | [9089](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9089>) |
| `startLocalLlm / callback@9093` | function | [9093](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9093>) |
| `stopLocalLlm` | function | [9098](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9098>) |
| `stopLocalLlm / callback@9101` | function | [9101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9101>) |
| `stopLocalLlm / callback@9101` | function | [9101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9101>) |
| `localLlmProgressOverlay` | function | [9107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9107>) |
| `localLlmProgressOverlay / callback@9123` | function | [9123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9123>) |
| `localLlmProgressOverlay / callback@9123 / callback@9123` | function | [9123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9123>) |
| `waitLocalLlmReady` | function | [9128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9128>) |
| `close` | function | [9132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9132>) |
| `close / callback@9134` | function | [9134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9134>) |
| `document.getElementById('llmProgClose').onclick` | function | [9136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9136>) |
| `waitLocalLlmReady / callback@9154` | function | [9154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9154>) |
| `waitLocalLlmReady / callback@9180` | function | [9180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9180>) |
| `localServiceSectionHtml` | function | [9185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9185>) |
| `refreshLocalServiceStatus` | function | [9228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9228>) |
| `applyLocalVisionStatus` | function | [9256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9256>) |
| `toggleVisionFallback` | function | [9267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9267>) |
| `toggleVisionFallback / callback@9272` | function | [9272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9272>) |
| `renderVisionFallbackRow` | function | [9278](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9278>) |
| `startLocalLlmFromPanel` | function | [9292](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9292>) |
| `editLocalLlmCtx` | function | [9311](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9311>) |
| `editLocalLlmCtx / callback@9320` | function | [9320](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9320>) |
| `editLocalLlmCtx / callback@9320` | function | [9320](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9320>) |
| `editLocalLlmCtx / callback@9326` | function | [9326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9326>) |
| `editLocalLlmCtx / callback@9326` | function | [9326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9326>) |
| `switchModel` | function | [9339](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9339>) |
| `switchModel / callback@9371` | function | [9371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9371>) |
| `configureKey` | function | [9387](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9387>) |
| `configureKey / callback@9395` | function | [9395](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9395>) |
| `loadChangelog` | function | [9407](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9407>) |
| `loadWebConfig` | function | [9432](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9432>) |
| `loadWebConfig / callback@9436` | function | [9436](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9436>) |
| `saveWebConfig` | function | [9467](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9467>) |
| `saveWebConfig / callback@9487` | function | [9487](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9487>) |
| `guardianApi` | function | [9507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9507>) |
| `loadVersions` | function | [9516](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9516>) |
| `renderItem` | function | [9537](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9537>) |
| `loadAiFileHistory` | function | [9571](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9571>) |
| `toggleFhCard` | function | [9604](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9604>) |
| `restoreAiFile` | function | [9641](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9641>) |
| `restoreAiFileIdx` | function | [9654](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9654>) |
| `selectArchive` | function | [9660](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9660>) |
| `restoreArchive` | function | [9669](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9669>) |
| `restoreArchive / callback@9677` | function | [9677](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9677>) |
| `restoreArchive / callback@9677 / callback@9679` | function | [9679](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9679>) |
| `restoreArchive / callback@9677 / callback@9681` | function | [9681](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9681>) |
| `loadSystemInfo` | function | [9692](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9692>) |
| `loadSystemInfo / callback@9697` | function | [9697](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9697>) |
| `loadSystemInfo / callback@9698` | function | [9698](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9698>) |
| `loadSystemInfo / callback@9699` | function | [9699](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9699>) |
| `showDonationModal` | function | [9735](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9735>) |
| `closeDonationModal` | function | [9738](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9738>) |
| `copyWalletAddress` | function | [9743](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9743>) |
| `copyWalletAddress / callback@9748` | function | [9748](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9748>) |
| `copyWalletAddress / callback@9748 / callback@9751` | function | [9751](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9751>) |
| `copyWalletAddress / callback@9752` | function | [9752](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9752>) |
| `fallbackCopy` | function | [9759](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9759>) |
| `fallbackCopy / callback@9767` | function | [9767](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9767>) |
| `submitFreeApiKey` | function | [9769](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9769>) |
| `callback@9778` | function | [9778](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9778>) |
| `saveDebounced` | function | [9784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9784>) |
| `saveDebounced / callback@9786` | function | [9786](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9786>) |
| `callback@9778 / callback@9791` | function | [9791](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9791>) |
| `callback@9778 / callback@9797` | function | [9797](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9797>) |
| `up` | function | [9807](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9807>) |
| `callback@9778 / callback@9816` | function | [9816](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9816>) |
| `callback@9818` | function | [9818](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9818>) |
| `callback@9820` | function | [9820](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9820>) |
| `dismiss` | function | [9821](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9821>) |
| `callback@9834` | function | [9834](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9834>) |
| `callback@9861` | function | [9861](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9861>) |
| `callback@9861 / callback@9862` | function | [9862](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9862>) |
| `callback@9861 / callback@9862` | function | [9862](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9862>) |
| `callback@9861 / callback@9862` | function | [9862](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9862>) |
| `wake` | function | [9866](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9866>) |
| `toggleFragView` | function | [9867](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9867>) |
| `loadFragGraph` | function | [9883](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9883>) |
| `loadFragGraph / callback@9884` | function | [9884](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9884>) |
| `loadFragGraph / callback@9884` | function | [9884](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9884>) |
| `loadFragGraph / callback@9888` | function | [9888](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9888>) |
| `runForceSim` | function | [9890](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9890>) |
| `_fg.stop` | function | [9895](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9895>) |
| `resize` | function | [9898](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9898>) |
| `hash01` | function | [9908](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9908>) |
| `runForceSim / callback@9926` | function | [9926](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9926>) |
| `runForceSim / callback@9927` | function | [9927](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9927>) |
| `_fg.wake` | function | [9931](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9931>) |
| `physics` | function | [9932](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9932>) |
| `viewRange` | function | [9970](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9970>) |
| `resist` | function | [9984](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9984>) |
| `springAxis` | function | [9989](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9989>) |
| `viewPhysics` | function | [9997](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:9997>) |
| `draw` | function | [10019](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10019>) |
| `loop` | function | [10044](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10044>) |
| `fitView` | function | [10060](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10060>) |
| `screenToWorld` | function | [10078](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10078>) |
| `findNode` | function | [10082](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10082>) |
| `panStart` | function | [10090](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10090>) |
| `panMove` | function | [10097](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10097>) |
| `panEnd` | function | [10111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10111>) |
| `canvas.onmousedown` | function | [10118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10118>) |
| `canvas.onmousemove` | function | [10122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10122>) |
| `canvas.onmouseup` | function | [10136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10136>) |
| `canvas.onmouseleave` | function | [10147](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10147>) |
| `canvas.onwheel` | function | [10151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10151>) |
| `runForceSim / callback@10160` | function | [10160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10160>) |
| `runForceSim / callback@10176` | function | [10176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10176>) |
| `tEnd` | function | [10199](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10199>) |
| `showFragPopup` | function | [10226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10226>) |
| `hideFragPopup` | function | [10232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10232>) |
| `lazyLoadFrags` | function | [10239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10239>) |
| `lazyLoadFrags / callback@10247` | function | [10247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10247>) |
| `lazyLoadFrags / callback@10248` | function | [10248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10248>) |
| `lazyLoadFrags / callback@10262` | function | [10262](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10262>) |
| `toggleDebugPanel` | function | [10271](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10271>) |
| `fetchDebugLogs` | function | [10283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10283>) |
| `fetchDebugLogs / callback@10287` | function | [10287](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10287>) |
| `fetchDebugLogs / callback@10288` | function | [10288](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10288>) |
| `fetchDebugLogs / callback@10295` | function | [10295](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10295>) |
| `renderDebugLogs` | function | [10297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10297>) |
| `renderDebugLogs / callback@10318` | function | [10318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10318>) |
| `fmtDebugTime` | function | [10352](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10352>) |
| `saveBodyScrolls` | function | [10357](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10357>) |
| `restoreBodyScrolls` | function | [10365](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10365>) |
| `toggleDebugEntry` | function | [10373](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10373>) |
| `clearDebugLogs` | function | [10381](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10381>) |
| `clearDebugLogs / callback@10385` | function | [10385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10385>) |
| `toggleDebugPause` | function | [10388](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10388>) |
| `applyDebugFilter` | function | [10393](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10393>) |
| `switchDebugTab` | function | [10403](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10403>) |
| `applyRawApiFilter` | function | [10418](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10418>) |
| `fetchRawApiLogs` | function | [10426](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10426>) |
| `tryParse` | function | [10448](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10448>) |
| `renderRawApiLogs` | function | [10450](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10450>) |
| `toggleRawApiEntry` | function | [10527](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10527>) |
| `_fmtMessages` | function | [10538](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10538>) |
| `_fmtResponse` | function | [10552](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10552>) |
| `lazyLoadApiBody` | function | [10574](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10574>) |
| `copyApiBody` | function | [10605](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10605>) |
| `copyApiBody / callback@10611` | function | [10611](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10611>) |
| `copyApiBody / callback@10611 / callback@10614` | function | [10614](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10614>) |
| `copyApiBody / callback@10615` | function | [10615](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10615>) |
| `fetchDebugLogs` | function | [10621](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10621>) |
| `loadDebugInfo` | function | [10626](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10626>) |
| `loadDebugDomain` | function | [10661](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10661>) |
| `fmtBytes` | function | [10692](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10692>) |
| `_pairTok` | function | [10838](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10838>) |
| `_pairAddrCandidates` | function | [10841](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10841>) |
| `done` | function | [10845](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10845>) |
| `x.onreadystatechange` | function | [10853](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10853>) |
| `x.onerror` | function | [10854](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10854>) |
| `_pairKey` | function | [10858](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10858>) |
| `_pairFetchLocalKey` | function | [10870](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10870>) |
| `x.onreadystatechange` | function | [10875](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10875>) |
| `_pairPayload` | function | [10886](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10886>) |
| `_pairHint` | function | [10887](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10887>) |
| `renderMobilePairing` | function | [10893](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10893>) |
| `renderMobilePairing / callback@10895` | function | [10895](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10895>) |
| `renderMobilePairing / callback@10895 / callback@10899` | function | [10899](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10899>) |
| `renderMobilePairing / callback@10895 / callback@10911` | function | [10911](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10911>) |
| `_pairDraw` | function | [10914](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10914>) |
| `_pairCopy` | function | [10921](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10921>) |
| `_pairCopy / callback@10926` | function | [10926](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10926>) |
| `_pairRefresh` | function | [10928](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10928>) |
| `callback@10929` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `b` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `i` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `j` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `k` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `m` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `n` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `r` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `s` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getLength` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `write` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `addData` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `isDark` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getModuleCount` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `make` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `makeImpl` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `setupPositionProbePattern` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getBestMaskPattern` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `createMovieClip` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `setupTimingPattern` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `setupPositionAdjustPattern` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `setupTypeNumber` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `setupTypeInfo` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `mapData` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `b.createData` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `b.createBytes` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getBCHTypeInfo` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getBCHTypeNumber` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getBCHDigit` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getPatternPosition` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getMask` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getErrorCorrectPolynomial` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getLengthInBits` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getLostPoint` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `glog` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `gexp` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `get` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getLength` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `multiply` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `mod` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `j.getRSBlocks` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `j.getRsBlockTable` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `get` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `put` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `getLengthInBits` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `putBit` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `callback@10929 / callback@10929` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a.prototype.draw` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `g` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a.prototype.clear` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `callback@10929 / callback@10929` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `d` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `f` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `CanvasRenderingContext2D.prototype.drawImage` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e.prototype.draw` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e.prototype.makeImage` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e.prototype.isPainted` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e.prototype.clear` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `e.prototype.round` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `callback@10929 / callback@10929` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a.prototype.draw` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `a.prototype.clear` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `QRCode` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `QRCode.prototype.makeCode` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `QRCode.prototype.makeImage` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |
| `QRCode.prototype.clear` | function | [10929](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/index.html:10929>) |

## public/intelligence.css

浏览器页面、交互与展示；13 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.css:1>)。

## public/intelligence.js

浏览器页面、交互与展示；194 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:2>) |
| `escape` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:4>) |
| `escape / callback@4` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:4>) |
| `topic` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:25>) |
| `valid` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:26>) |
| `note` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:27>) |
| `api` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:28>) |
| `shell` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:35>) |
| `shell / callback@37` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:37>) |
| `dialog.querySelector('#ix-close').onclick` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:39>) |
| `shell / callback@40` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:40>) |
| `b.onclick` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:40>) |
| `refresh` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:42>) |
| `action` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:51>) |
| `button.onclick` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:58>) |
| `callback@2 / callback@63` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:63>) |
| `callback@2 / callback@64` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:64>) |
| `render` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:65>) |
| `render / callback@71` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:71>) |
| `render / callback@72` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:72>) |
| `render / callback@72 / callback@72` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:72>) |
| `render / callback@72 / callback@72 / callback@79` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:79>) |
| `render / callback@72 / callback@72 / callback@79` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:79>) |
| `render / callback@72 / callback@72 / callback@80` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:80>) |
| `render / callback@72 / callback@72 / callback@80` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:80>) |
| `render / callback@72 / callback@72 / callback@83` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:83>) |
| `render / callback@72 / callback@72 / callback@83 / callback@83` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:83>) |
| `render / callback@72 / callback@72 / callback@86` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:86>) |
| `render / callback@72 / callback@72 / callback@86` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:86>) |
| `render / callback@72 / callback@72 / callback@87` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:87>) |
| `render / callback@72 / callback@72 / callback@87 / callback@87` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:87>) |
| `render / callback@72 / callback@72 / callback@89` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:89>) |
| `render / callback@72 / callback@72 / callback@90` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:90>) |
| `render / callback@72 / callback@72 / callback@91` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:91>) |
| `render / callback@72 / callback@72 / callback@91` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:91>) |
| `render / callback@72 / callback@72 / callback@92` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:92>) |
| `input` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:96>) |
| `modelFields` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:99>) |
| `renderConfig` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:113>) |
| `presetButton.onclick` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:138>) |
| `form.onsubmit` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:146>) |
| `form.onsubmit / callback@146` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:146>) |
| `renderNotes` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:159>) |
| `renderNotes / callback@160` | function | [160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:160>) |
| `renderNotes / callback@162` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:162>) |
| `renderNotes / callback@166` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:166>) |
| `renderNotes / callback@166 / callback@168` | function | [168](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:168>) |
| `renderNotes / callback@166 / callback@168` | function | [168](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:168>) |
| `box.querySelector('form').onsubmit` | function | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:170>) |
| `box.querySelector('form').onsubmit / callback@170` | function | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:170>) |
| `box.querySelector('form').onsubmit / callback@170 / callback@172` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:172>) |
| `renderNotes / callback@173` | function | [173](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:173>) |
| `renderNotes / callback@173 / callback@174` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:174>) |
| `renderNotes / callback@173 / callback@177` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:177>) |
| `b.onclick` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:177>) |
| `b.onclick / callback@177` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:177>) |
| `el.querySelector('[data-history]').onclick` | function | [181](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:181>) |
| `el.querySelector('[data-history]').onclick / callback@183` | function | [183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:183>) |
| `renderPrompts` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:188>) |
| `renderPrompts / callback@190` | function | [190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:190>) |
| `box.querySelector('#ix-prompt-reset').onclick` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:191>) |
| `box.querySelector('#ix-prompt-reset').onclick / callback@191` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:191>) |
| `renderPrompts / callback@192` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:192>) |
| `b.onclick` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:192>) |
| `b.onclick / callback@192` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/intelligence.js:192>) |

## public/mindmap.js

浏览器页面、交互与展示；3116 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_setMindMapBtn` | function | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:10>) |
| `callback@21` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:21>) |
| `callback@21 / callback@24` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:24>) |
| `callback@37` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:37>) |
| `mmColorName` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:119>) |
| `mmWrap` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:124>) |
| `showMindMapView` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:136>) |
| `showMindMapView / callback@141` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:141>) |
| `mmRefreshFromBackend` | function | [208](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:208>) |
| `_mmApplyDataIncremental` | function | [253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:253>) |
| `_mmApplyDataIncremental / callback@263` | function | [263](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:263>) |
| `_mmApplyDataIncremental / callback@273` | function | [273](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:273>) |
| `_mmApplyDataIncremental / callback@276` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:276>) |
| `_mmApplyDataIncremental / callback@285` | function | [285](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:285>) |
| `_mmApplyDataIncremental / callback@350` | function | [350](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:350>) |
| `_mmApplyDataIncremental / callback@357` | function | [357](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:357>) |
| `_mmApplyDataIncremental / callback@359` | function | [359](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:359>) |
| `_mmApplyDataIncremental / callback@366` | function | [366](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:366>) |
| `_mmApplyDataIncremental / callback@389` | function | [389](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:389>) |
| `_mmApplyDataIncremental / callback@399` | function | [399](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:399>) |
| `_mmApplyDataIncremental / callback@404` | function | [404](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:404>) |
| `_mmApplyDataIncremental / callback@412` | function | [412](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:412>) |
| `_mmFindExistingAncestor` | function | [427](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:427>) |
| `up` | function | [430](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:430>) |
| `_mmAddNodeToGraph` | function | [452](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:452>) |
| `_mmAddEdgeToGraph` | function | [489](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:489>) |
| `_mmSyncEdgeCell` | function | [533](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:533>) |
| `showFileView` | function | [594](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:594>) |
| `showFileView / callback@615` | function | [615](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:615>) |
| `toggleMindMapView` | function | [640](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:640>) |
| `_renderMindMapUI` | function | [649](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:649>) |
| `mmMarkDirty` | function | [698](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:698>) |
| `mmMarkDirty / callback@704` | function | [704](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:704>) |
| `mmFlushDirty` | function | [708](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:708>) |
| `_mmSyncEdgeField` | function | [717](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:717>) |
| `mmCollectData` | function | [732](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:732>) |
| `mmCollectData / callback@738` | function | [738](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:738>) |
| `mmCollectData / callback@760` | function | [760](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:760>) |
| `mmSave` | function | [784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:784>) |
| `mmUndo` | function | [819](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:819>) |
| `mmRedo` | function | [850](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:850>) |
| `mmApplyHistoryButtonState` | function | [881](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:881>) |
| `mmUpdateHistoryButtons` | function | [895](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:895>) |
| `callback@906` | function | [906](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:906>) |
| `mmSetPortsVisible` | function | [919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:919>) |
| `mmSetPortsVisible / callback@922` | function | [922](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:922>) |
| `mmSetPortsVisible / callback@922 / callback@925` | function | [925](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:925>) |
| `mmToggleEdit` | function | [936](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:936>) |
| `mmZoomToFit` | function | [981](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:981>) |
| `mmSaveView` | function | [994](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:994>) |
| `mmSaveViewDebounced` | function | [1006](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1006>) |
| `mmRestoreView` | function | [1011](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1011>) |
| `mmApplyRouter` | function | [1029](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1029>) |
| `mmApplyLayout` | function | [1043](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1043>) |
| `mmReRender` | function | [1058](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1058>) |
| `mmAutoLayout` | function | [1087](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1087>) |
| `_mmLayoutTree` | function | [1103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1103>) |
| `_mmLayoutTree / callback@1107` | function | [1107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1107>) |
| `_mmLayoutTree / callback@1119` | function | [1119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1119>) |
| `_mmLayoutTree / callback@1129` | function | [1129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1129>) |
| `_mmLayoutTree / callback@1131` | function | [1131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1131>) |
| `_mmLayoutTree / callback@1139` | function | [1139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1139>) |
| `_mmLayoutTree / callback@1140` | function | [1140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1140>) |
| `_mmLayoutTree / callback@1140` | function | [1140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1140>) |
| `subtreeSize` | function | [1150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1150>) |
| `subtreeSize / callback@1160` | function | [1160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1160>) |
| `place` | function | [1171](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1171>) |
| `place / callback@1190` | function | [1190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1190>) |
| `place / callback@1196` | function | [1196](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1196>) |
| `_mmLayoutTree / callback@1205` | function | [1205](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1205>) |
| `_mmLayoutTree / callback@1213` | function | [1213](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1213>) |
| `_mmLayoutDagre` | function | [1220](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1220>) |
| `_mmLayoutDagre / callback@1224` | function | [1224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1224>) |
| `_mmLayoutDagre / callback@1235` | function | [1235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1235>) |
| `_mmLayoutDagre / callback@1244` | function | [1244](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1244>) |
| `_mmLayoutDagre / callback@1245` | function | [1245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1245>) |
| `_mmLayoutDagre / callback@1246` | function | [1246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1246>) |
| `_mmLayoutDagre / callback@1248` | function | [1248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1248>) |
| `mmLayoutSubtree` | function | [1257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1257>) |
| `dfs` | function | [1267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1267>) |
| `dfs / callback@1269` | function | [1269](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1269>) |
| `mmLayoutSubtree / callback@1288` | function | [1288](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1288>) |
| `mmLayoutSubtree / callback@1297` | function | [1297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1297>) |
| `mmLayoutSubtree / callback@1297 / callback@1300` | function | [1300](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1300>) |
| `subtreeSize` | function | [1315](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1315>) |
| `subtreeSize / callback@1324` | function | [1324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1324>) |
| `place` | function | [1336](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1336>) |
| `place / callback@1349` | function | [1349](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1349>) |
| `place / callback@1354` | function | [1354](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1354>) |
| `mmLayoutSubtree / callback@1376` | function | [1376](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1376>) |
| `mmToast` | function | [1393](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1393>) |
| `mmToast / callback@1405` | function | [1405](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1405>) |
| `mmAddNodeBtn` | function | [1409](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1409>) |
| `mmAddNodeAt` | function | [1422](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1422>) |
| `mmShowEditor` | function | [1455](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1455>) |
| `mmShowEditor / callback@1477` | function | [1477](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1477>) |
| `mmShowEditor / callback@1481` | function | [1481](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1481>) |
| `mmShowEditor / callback@1506` | function | [1506](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1506>) |
| `sw.onclick` | function | [1507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1507>) |
| `sw.onclick / callback@1509` | function | [1509](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1509>) |
| `close` | function | [1518](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1518>) |
| `apply` | function | [1519](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1519>) |
| `document.getElementById('mmEditorDel').onclick` | function | [1541](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1541>) |
| `ta.onkeydown` | function | [1546](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1546>) |
| `_mmInitRubberband` | function | [1556](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1556>) |
| `_mmInitRubberband / callback@1562` | function | [1562](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1562>) |
| `onMove` | function | [1604](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1604>) |
| `onUp` | function | [1618](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1618>) |
| `onUp / callback@1638` | function | [1638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1638>) |
| `onUp / callback@1652` | function | [1652](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1652>) |
| `_mmInitRightPan` | function | [1671](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1671>) |
| `_mmInitRightPan / callback@1678` | function | [1678](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1678>) |
| `_mmInitRightPan / callback@1686` | function | [1686](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1686>) |
| `mmShowBatchMenu` | function | [1698](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1698>) |
| `action` | function | [1705](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1705>) |
| `action / callback@1708` | function | [1708](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1708>) |
| `mmShowBatchMenu / callback@1713` | function | [1713](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1713>) |
| `action` | function | [1714](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1714>) |
| `action / callback@1716` | function | [1716](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1716>) |
| `mmShowBatchMenu / callback@1720` | function | [1720](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1720>) |
| `action` | function | [1721](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1721>) |
| `action / callback@1723` | function | [1723](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1723>) |
| `action` | function | [1727](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1727>) |
| `action / callback@1730` | function | [1730](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1730>) |
| `action` | function | [1735](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1735>) |
| `mmShowBatchMenu / callback@1745` | function | [1745](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1745>) |
| `el.onmouseenter` | function | [1765](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1765>) |
| `el.onmouseleave` | function | [1766](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1766>) |
| `mmShowMenu` | function | [1779](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1779>) |
| `action` | function | [1787](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1787>) |
| `action` | function | [1788](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1788>) |
| `action` | function | [1789](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1789>) |
| `mmShowMenu / callback@1790` | function | [1790](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1790>) |
| `action` | function | [1791](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1791>) |
| `mmShowMenu / callback@1793` | function | [1793](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1793>) |
| `action` | function | [1794](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1794>) |
| `action` | function | [1796](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1796>) |
| `action` | function | [1798](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1798>) |
| `action` | function | [1799](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1799>) |
| `action` | function | [1800](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1800>) |
| `action` | function | [1802](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1802>) |
| `action` | function | [1803](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1803>) |
| `action` | function | [1809](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1809>) |
| `mmShowMenu / callback@1818` | function | [1818](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1818>) |
| `el.onmouseenter` | function | [1829](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1829>) |
| `el.onmouseleave` | function | [1830](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1830>) |
| `mmShowBlankMenu` | function | [1842](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1842>) |
| `action` | function | [1845](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1845>) |
| `el.onmouseenter` | function | [1858](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1858>) |
| `el.onmouseleave` | function | [1859](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1859>) |
| `el.onclick` | function | [1860](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1860>) |
| `mmHideMenu` | function | [1865](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1865>) |
| `mmShowEdgeMenu` | function | [1871](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1871>) |
| `mmShowEdgeMenu / callback@1888` | function | [1888](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1888>) |
| `action` | function | [1889](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1889>) |
| `action` | function | [1899](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1899>) |
| `mmShowEdgeMenu / callback@1909` | function | [1909](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1909>) |
| `action` | function | [1910](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1910>) |
| `action` | function | [1918](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1918>) |
| `action` | function | [1928](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1928>) |
| `action` | function | [1934](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1934>) |
| `action` | function | [1947](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1947>) |
| `action` | function | [1956](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1956>) |
| `action / callback@1957` | function | [1957](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1957>) |
| `action` | function | [1972](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1972>) |
| `mmShowEdgeMenu / callback@1989` | function | [1989](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:1989>) |
| `el.onmouseenter` | function | [2000](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2000>) |
| `el.onmouseleave` | function | [2001](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2001>) |
| `el.onclick` | function | [2002](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2002>) |
| `mmAskMainChat` | function | [2016](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2016>) |
| `buildMindMapX6` | function | [2042](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2042>) |
| `createEdge` | function | [2088](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2088>) |
| `validateConnection` | function | [2099](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2099>) |
| `buildMindMapX6 / callback@2127` | function | [2127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2127>) |
| `buildMindMapX6 / callback@2161` | function | [2161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2161>) |
| `buildMindMapX6 / callback@2194` | function | [2194](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2194>) |
| `buildMindMapX6 / callback@2199` | function | [2199](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2199>) |
| `buildMindMapX6 / callback@2203` | function | [2203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2203>) |
| `doFit` | function | [2220](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2220>) |
| `buildMindMapX6 / callback@2257` | function | [2257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2257>) |
| `onResize` | function | [2264](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2264>) |
| `syncCanvasSize` | function | [2269](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2269>) |
| `onContainerResize` | function | [2289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2289>) |
| `onContainerResize / callback@2291` | function | [2291](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2291>) |
| `buildMindMapX6 / callback@2303` | function | [2303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2303>) |
| `buildMindMapX6 / callback@2313` | function | [2313](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2313>) |
| `buildMindMapX6 / callback@2319` | function | [2319](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2319>) |
| `buildMindMapX6 / callback@2319 / callback@2326` | function | [2326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2326>) |
| `buildMindMapX6 / callback@2334` | function | [2334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2334>) |
| `buildMindMapX6 / callback@2339` | function | [2339](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2339>) |
| `buildMindMapX6 / callback@2345` | function | [2345](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2345>) |
| `buildMindMapX6 / callback@2355` | function | [2355](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2355>) |
| `buildMindMapX6 / callback@2363` | function | [2363](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2363>) |
| `buildMindMapX6 / callback@2365` | function | [2365](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2365>) |
| `buildMindMapX6 / callback@2366` | function | [2366](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2366>) |
| `buildMindMapX6 / callback@2368` | function | [2368](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2368>) |
| `buildMindMapX6 / callback@2369` | function | [2369](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2369>) |
| `buildMindMapX6 / callback@2373` | function | [2373](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2373>) |
| `buildMindMapX6 / callback@2380` | function | [2380](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2380>) |
| `buildMindMapX6 / callback@2382` | function | [2382](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2382>) |
| `buildMindMapX6 / callback@2383` | function | [2383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2383>) |
| `buildMindMapX6 / callback@2385` | function | [2385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2385>) |
| `_mmStopInertia` | function | [2397](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2397>) |
| `_mmStartInertia` | function | [2398](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2398>) |
| `step` | function | [2401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2401>) |
| `buildMindMapX6 / callback@2411` | function | [2411](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2411>) |
| `buildMindMapX6 / callback@2411 / callback@2455` | function | [2455](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2455>) |
| `buildMindMapX6 / callback@2411 / callback@2455 / callback@2456` | function | [2456](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2456>) |
| `preventDefault` | function | [2460](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2460>) |
| `buildMindMapX6 / callback@2486` | function | [2486](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2486>) |
| `buildMindMapX6 / callback@2539` | function | [2539](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2539>) |
| `callback@2606` | function | [2606](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2606>) |
| `mmIsMobile` | function | [2617](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2617>) |
| `mmRenderMenuSheet` | function | [2628](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2628>) |
| `renderItems` | function | [2639](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2639>) |
| `renderItems / callback@2640` | function | [2640](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2640>) |
| `el.ontouchstart` | function | [2649](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2649>) |
| `el.ontouchend` | function | [2650](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2650>) |
| `el.onclick` | function | [2682](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2682>) |
| `el.onclick` | function | [2690](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2690>) |
| `mmRenderMenuSheet / callback@2704` | function | [2704](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2704>) |
| `mmAddSubmenuItem` | function | [2708](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2708>) |
| `mmAddSubmenuItem / callback@2714` | function | [2714](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2714>) |
| `el.onmouseenter` | function | [2717](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2717>) |
| `el.onmouseleave` | function | [2718](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2718>) |
| `el.onclick` | function | [2719](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2719>) |
| `wrap.onmouseenter` | function | [2748](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2748>) |
| `wrap.onmouseleave` | function | [2758](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2758>) |
| `mmShowSettingsMenu` | function | [2765](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2765>) |
| `mmShowSettingsMenu / callback@2768` | function | [2768](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2768>) |
| `action` | function | [2769](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2769>) |
| `mmShowSettingsMenu / callback@2772` | function | [2772](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2772>) |
| `action` | function | [2773](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2773>) |
| `action` | function | [2777](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2777>) |
| `action` | function | [2778](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2778>) |
| `mmShowSettingsMenu / callback@2795` | function | [2795](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2795>) |
| `el.onmouseenter` | function | [2806](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2806>) |
| `el.onmouseleave` | function | [2807](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2807>) |
| `el.onclick` | function | [2808](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2808>) |
| `mmSelectCell` | function | [2823](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2823>) |
| `mmClearSelection` | function | [2829](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2829>) |
| `mmUpdateMobileBar` | function | [2836](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2836>) |
| `action` | function | [2862](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2862>) |
| `action` | function | [2863](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2863>) |
| `action` | function | [2864](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2864>) |
| `action` | function | [2865](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2865>) |
| `action` | function | [2866](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2866>) |
| `preventDefault` | function | [2867](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2867>) |
| `action` | function | [2870](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2870>) |
| `action` | function | [2873](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2873>) |
| `preventDefault` | function | [2874](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2874>) |
| `action` | function | [2877](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2877>) |
| `action / callback@2878` | function | [2878](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2878>) |
| `action` | function | [2888](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2888>) |
| `mmUpdateMobileBar / callback@2890` | function | [2890](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2890>) |
| `mmUpdateMobileBar / callback@2894` | function | [2894](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2894>) |
| `mmBarAction` | function | [2898](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2898>) |
| `mmCancelConnect` | function | [2904](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2904>) |
| `mmMobileConnectTo` | function | [2910](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2910>) |
| `mmShowLabelEditor` | function | [2933](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2933>) |
| `close` | function | [2956](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2956>) |
| `apply` | function | [2957](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2957>) |
| `input.onkeydown` | function | [2964](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2964>) |
| `mmAddChildNode` | function | [2975](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:2975>) |
| `mmChangeNodeType` | function | [3027](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3027>) |
| `mmChangeNodeColor` | function | [3046](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3046>) |
| `mmToggleCollapse` | function | [3059](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3059>) |
| `mmToggleCollapse / callback@3066` | function | [3066](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3066>) |
| `mmToggleCollapse / callback@3066 / callback@3071` | function | [3071](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3071>) |
| `_mmGetDescendants` | function | [3081](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3081>) |
| `collect` | function | [3086](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3086>) |
| `collect / callback@3088` | function | [3088](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3088>) |
| `mmToast` | function | [3106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3106>) |
| `mmToast / callback@3115` | function | [3115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/mindmap.js:3115>) |

## public/money.js

浏览器页面、交互与展示；20 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/money.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/money.js:2>) |
| `isCny` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/money.js:4>) |
| `amount` | function | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/money.js:7>) |
| `format` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/money.js:13>) |

## public/onboarding.css

浏览器页面、交互与展示；33 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.css:1>)。

## public/onboarding.js

浏览器页面、交互与展示；98 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:2>) |
| `$` | function | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:5>) |
| `steps` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:13>) |
| `seen` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:31>) |
| `close` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:32>) |
| `render` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:37>) |
| `$("#lab-guide-prev").onclick` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:47>) |
| `$("#lab-guide-next").onclick` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:48>) |
| `open` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:53>) |
| `callback@2 / callback@60` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:60>) |
| `callback@2 / callback@61` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:61>) |
| `callback@2 / callback@69` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:69>) |
| `callback@2 / callback@72` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:72>) |
| `window.pushSettingsView` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:86>) |
| `callback@2 / callback@97` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/onboarding.js:97>) |

## public/personal.css

浏览器页面、交互与展示；188 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.css:1>)。

## public/personal.js

浏览器页面、交互与展示；354 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:2>) |
| `$` | function | [4](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:4>) |
| `escape` | function | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:5>) |
| `escape / callback@8` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:8>) |
| `topicId` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:40>) |
| `notice` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:41>) |
| `researchURL` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:44>) |
| `api` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:49>) |
| `ensureTopic` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:72>) |
| `refresh` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:76>) |
| `refresh / callback@96` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:96>) |
| `heading` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:108>) |
| `mount` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:111>) |
| `$("#pa-close").onclick` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:114>) |
| `action` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:117>) |
| `openProject` | function | [129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:129>) |
| `openProject / callback@141` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:141>) |
| `$("#pa-attach").onclick` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:152>) |
| `$("#pa-attach").onclick / callback@153` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:153>) |
| `$("#pa-new-project").onclick` | function | [160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:160>) |
| `$("#pa-new-project").onclick / callback@161` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:161>) |
| `$("#pa-project-form").onsubmit` | function | [167](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:167>) |
| `$("#pa-project-form").onsubmit / callback@169` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:169>) |
| `openMemories` | function | [184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:184>) |
| `scopeKind` | function | [189](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:189>) |
| `scopeLabel` | function | [190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:190>) |
| `openMemories / callback@192` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:192>) |
| `openMemories / callback@200` | function | [200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:200>) |
| `$("#pa-memory-filter").onchange` | function | [207](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:207>) |
| `$("#pa-memory-reset").onclick` | function | [212](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:212>) |
| `$("#pa-memory-list").onclick` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:219>) |
| `$("#pa-memory-list").onclick / callback@227` | function | [227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:227>) |
| `$("#pa-memory-list").onclick / callback@231` | function | [231](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:231>) |
| `$("#pa-memory-list").onclick / callback@243` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:243>) |
| `$("#pa-memory-list").onclick / callback@249` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:249>) |
| `$("#pa-memory-list").onclick / callback@249 / callback@253` | function | [253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:253>) |
| `$("#pa-memory-form").onsubmit` | function | [260](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:260>) |
| `$("#pa-memory-form").onsubmit / callback@262` | function | [262](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:262>) |
| `openContext` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:276>) |
| `openContext / callback@286` | function | [286](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:286>) |
| `openContext / callback@289` | function | [289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:289>) |
| `$("#pa-agent-button").onclick` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:294>) |
| `$("#pa-agent-button").onclick / callback@294` | function | [294](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:294>) |
| `$("#pa-handoff-button").onclick` | function | [295](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:295>) |
| `$("#pa-context-button").onclick` | function | [299](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:299>) |
| `$("#pa-context-button").onclick / callback@299` | function | [299](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:299>) |
| `$("#pa-project-button").onclick` | function | [300](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:300>) |
| `$("#pa-project-button").onclick / callback@301` | function | [301](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:301>) |
| `$("#pa-memory-button").onclick` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:302>) |
| `$("#pa-memory-button").onclick / callback@303` | function | [303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:303>) |
| `$("#pa-research-button").onclick` | function | [304](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:304>) |
| `$("#pa-research-status").onclick` | function | [312](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:312>) |
| `fitSidebar` | function | [318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:318>) |
| `init` | function | [323](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:323>) |
| `callback@2 / callback@332` | function | [332](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:332>) |
| `callback@2 / callback@333` | function | [333](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:333>) |
| `callback@2 / callback@334` | function | [334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:334>) |
| `callback@2 / callback@335` | function | [335](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:335>) |
| `callback@2 / callback@351` | function | [351](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/personal.js:351>) |

## public/research.css

浏览器页面、交互与展示；823 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.css:1>)。

## public/research.html

浏览器页面、交互与展示；247 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.html:1>)。

## public/research.js

浏览器页面、交互与展示；465 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `$` | function | [2](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:2>) |
| `escapeHTML` | function | [3](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:3>) |
| `escapeHTML / callback@6` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:6>) |
| `badge` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:41>) |
| `api` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:44>) |
| `notice` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:59>) |
| `action` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:63>) |
| `selectionCount` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:73>) |
| `refreshSources` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:77>) |
| `refreshSources / callback@78` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:78>) |
| `refreshSources / callback@80` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:80>) |
| `refreshSources / callback@81` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:81>) |
| `refreshSources / callback@83` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:83>) |
| `refreshSources / callback@87` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:87>) |
| `refreshSources / callback@88` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:88>) |
| `refreshSources / callback@93` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:93>) |
| `refreshTasks` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:100>) |
| `refreshTasks / callback@105` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:105>) |
| `loadTask` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:111>) |
| `renderTask` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:130>) |
| `renderTask / callback@165` | function | [165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:165>) |
| `renderTask / callback@170` | function | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:170>) |
| `renderTask / callback@175` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:175>) |
| `renderTask / callback@181` | function | [181](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:181>) |
| `renderTask / callback@186` | function | [186](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:186>) |
| `renderTask / callback@186 / callback@187` | function | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:187>) |
| `renderTask / callback@193` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:193>) |
| `renderTask / callback@216` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:216>) |
| `editSource` | function | [222](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:222>) |
| `inspectMemory` | function | [234](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:234>) |
| `inspectMemory / callback@235` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:235>) |
| `inspectMemory / callback@242` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:242>) |
| `inspectEvidence` | function | [248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:248>) |
| `inspectEvidence / callback@253` | function | [253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:253>) |
| `refreshStatus` | function | [256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:256>) |
| `callback@263` | function | [263](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:263>) |
| `callback@263 / callback@271` | function | [271](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:271>) |
| `callback@263 / callback@273` | function | [273](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:273>) |
| `callback@263 / callback@275` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:275>) |
| `callback@263 / callback@277` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:277>) |
| `callback@263 / callback@282` | function | [282](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:282>) |
| `callback@292` | function | [292](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:292>) |
| `$("#upload-button").onclick` | function | [299](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:299>) |
| `$("#paste-button").onclick` | function | [300](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:300>) |
| `$("#paste-button").onclick / callback@301` | function | [301](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:301>) |
| `$("#file-input").onchange` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:302>) |
| `$("#file-input").onchange / callback@303` | function | [303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:303>) |
| `$("#demo-button").onclick` | function | [319](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:319>) |
| `$("#demo-button").onclick / callback@320` | function | [320](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:320>) |
| `$("#demo-button").onclick / callback@320 / callback@324` | function | [324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:324>) |
| `$("#demo-button").onclick / callback@320 / callback@325` | function | [325](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:325>) |
| `$("#editor-form").onsubmit` | function | [331](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:331>) |
| `$("#editor-form").onsubmit / callback@333` | function | [333](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:333>) |
| `$("#delete-source").onclick` | function | [352](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:352>) |
| `$("#delete-source").onclick / callback@353` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:353>) |
| `$("#run-button").onclick` | function | [361](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:361>) |
| `$("#run-button").onclick / callback@362` | function | [362](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:362>) |
| `$("#refresh-button").onclick` | function | [375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:375>) |
| `$("#refresh-button").onclick / callback@376` | function | [376](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:376>) |
| `$("#cancel-button").onclick` | function | [381](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:381>) |
| `$("#cancel-button").onclick / callback@382` | function | [382](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:382>) |
| `$("#resume-button").onclick` | function | [386](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:386>) |
| `$("#resume-button").onclick / callback@387` | function | [387](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:387>) |
| `$("#export-button").onclick` | function | [391](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:391>) |
| `$("#settings-button").onclick` | function | [404](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:404>) |
| `$("#settings-button").onclick / callback@405` | function | [405](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:405>) |
| `$("#settings-form").onsubmit` | function | [417](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:417>) |
| `$("#settings-form").onsubmit / callback@419` | function | [419](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:419>) |
| `$("#docs-button").onclick` | function | [426](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:426>) |
| `$("#docs-button").onclick / callback@427` | function | [427](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:427>) |
| `init` | function | [434](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:434>) |
| `callback@452` | function | [452](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:452>) |
| `callback@453` | function | [453](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/research.js:453>) |

## public/workspace.css

浏览器页面、交互与展示；136 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public/workspace.css:1>)。

## public_access.py

启动、HTTP、模型和外围基础设施；280 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:1>)。

依赖：`base64`, `contextlib`, `datetime`, `db`, `file_delivery`, `json`, `llm`, `os`, `pathlib`, `project_identity`, `re`, `sqlite3`, `threading`, `tools.task_context`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `enabled` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:24>) |
| `app_info` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:28>) |
| `tool_allowed` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:69>) |
| `contained` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:73>) |
| `workspace` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:78>) |
| `resolve_file` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:88>) |
| `check_tool` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:97>) |
| `reserve_model_call` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:121>) |
| `_error` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:143>) |
| `guard` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:148>) |
| `files` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:201>) |
| `handle_body` | function | [238](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:238>) |

## reminder_worker.py

启动、HTTP、模型和外围基础设施；68 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:1>)。

依赖：`json`, `os`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `init` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:11>) |
| `_load` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:19>) |
| `_save` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:27>) |
| `add_reminder` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:34>) |
| `start_worker` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:46>) |
| `start_worker._loop` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/reminder_worker.py:48>) |

## research/__init__.py

研究工作流、资料、证据与版本；1 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/__init__.py:1>)。

## research/api.py

研究工作流、资料、证据与版本；105 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:1>)。

依赖：`base64`, `io`, `json`, `llm`, `pathlib`, `personal.store`, `pypdf`, `research.engine`, `research.settings`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_one` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:12>) |
| `handle` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:16>) |

## research/context.py

研究工作流、资料、证据与版本；59 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:1>)。

依赖：`json`, `research.model`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ToolHistory` | class | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:7>) |
| `ToolHistory.__init__` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:8>) |
| `ToolHistory.append` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:13>) |
| `ToolHistory.restore` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:20>) |
| `ToolHistory.compact` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:27>) |
| `ToolHistory.prepare` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/context.py:42>) |

## research/engine.py

研究工作流、资料、证据与版本；387 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:1>)。

依赖：`concurrent.futures`, `intelligence.runtime`, `json`, `pathlib`, `re`, `research.context`, `research.evidence`, `research.model`, `research.settings`, `research.store`, `task.dag`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `schema` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:20>) |
| `ResearchEngine` | class | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:46>) |
| `ResearchEngine.__init__` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:47>) |
| `ResearchEngine.dag` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:53>) |
| `ResearchEngine._settings` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:56>) |
| `ResearchEngine._plan` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:65>) |
| `ResearchEngine._resume_nodes` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:96>) |
| `ResearchEngine._node` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:115>) |
| `ResearchEngine.run` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:191>) |
| `ResearchEngine.run.collect` | function | [233](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:233>) |
| `ResearchService` | class | [309](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:309>) |
| `ResearchService.__init__` | function | [310](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:310>) |
| `ResearchService.start` | function | [318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:318>) |
| `ResearchService.resume` | function | [327](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:327>) |
| `ResearchService.resume.execute` | function | [337](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:337>) |
| `ResearchService.cancel` | function | [356](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:356>) |
| `ResearchService.close` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:364>) |
| `close_services` | function | [375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:375>) |
| `get_service` | function | [382](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/engine.py:382>) |

## research/evaluate.py

研究工作流、资料、证据与版本；156 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:1>)。

依赖：`argparse`, `datetime`, `hashlib`, `json`, `pathlib`, `platform`, `re`, `research.context`, `research.engine`, `research.model`, `research.store`, `tempfile`, `time`, `tools.order_memory_core`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fixtures` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:22>) |
| `score` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:38>) |
| `live` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:54>) |
| `offline` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:79>) |
| `main` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evaluate.py:134>) |

## research/evidence.py

研究工作流、资料、证据与版本；86 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evidence.py:1>)。

依赖：`hashlib`, `json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `locate_quote` | function | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evidence.py:7>) |
| `verify_claims` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evidence.py:22>) |
| `render_report` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/evidence.py:72>) |

## research/legacy.py

研究工作流、资料、证据与版本；31 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/legacy.py:1>)。

依赖：`json`, `pathlib`, `research.model`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `task_callback` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/legacy.py:8>) |
| `task_callback.prompt` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/legacy.py:16>) |

## research/model.py

研究工作流、资料、证据与版本；180 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:1>)。

依赖：`dataclasses`, `json`, `llm`, `public_access`, `re`, `threading`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `BudgetExceeded` | class | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:14>) |
| `Cancelled` | class | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:18>) |
| `parse_json` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:22>) |
| `estimate_tokens` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:33>) |
| `Budget` | class | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:39>) |
| `Budget.check` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:50>) |
| `Budget.reserve` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:58>) |
| `Budget.record` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:66>) |
| `Budget.metrics` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:70>) |
| `ModelClient` | class | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:77>) |
| `ModelClient.__init__` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:78>) |
| `ModelClient.complete` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:81>) |
| `ModelClient.json` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/model.py:176>) |

## research/settings.py

研究工作流、资料、证据与版本；47 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/settings.py:1>)。

依赖：`config_files`, `json`, `re`, `server`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `save_settings` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/settings.py:13>) |

## research/store.py

研究工作流、资料、证据与版本；411 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:1>)。

依赖：`collections`, `contextlib`, `hashlib`, `json`, `math`, `memory.file_slicer`, `pathlib`, `re`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `encode` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:16>) |
| `terms` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:20>) |
| `excerpt` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:31>) |
| `Store` | class | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:72>) |
| `Store.__init__` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:73>) |
| `Store.connect` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:80>) |
| `Store.sources` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:94>) |
| `Store.source` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:100>) |
| `Store.upsert_source` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:114>) |
| `Store._invalidate` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:152>) |
| `Store.delete_source` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:166>) |
| `Store.ensure_summaries` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:175>) |
| `Store.memory` | function | [204](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:204>) |
| `Store.read_memory` | function | [211](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:211>) |
| `Store.retrieve` | function | [227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:227>) |
| `Store.create_task` | function | [271](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:271>) |
| `Store.task` | function | [290](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:290>) |
| `Store.tasks` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:302>) |
| `Store.update_task` | function | [307](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:307>) |
| `Store.request_cancel` | function | [317](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:317>) |
| `Store.fail_active_task` | function | [329](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:329>) |
| `Store.finish_task` | function | [334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:334>) |
| `Store._event` | function | [360](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:360>) |
| `Store.event` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:364>) |
| `Store.events` | function | [368](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:368>) |
| `Store.save_output` | function | [373](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:373>) |
| `Store.read_output` | function | [380](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:380>) |
| `Store.track_sources` | function | [387](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:387>) |
| `Store.changed_nodes` | function | [393](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:393>) |
| `Store.save_claims` | function | [399](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:399>) |
| `Store.recover_interrupted` | function | [406](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:406>) |

## restart.bat

启动、HTTP、模型和外围基础设施；8 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/restart.bat:1>)。

## rpc_server.py

启动、HTTP、模型和外围基础设施；19 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rpc_server.py:1>)。

依赖：`os`, `server`, `sys`。

## rules_engine/rule_worker.py

独立规则与自动执行服务；198 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:1>)。

依赖：`argparse`, `json`, `os`, `run_rules`, `state_probe`, `sys`, `threading`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_json` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:43>) |
| `save_json` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:51>) |
| `fetch_msg_count` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:58>) |
| `fire_reminder` | function | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:75>) |
| `check_once` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:88>) |
| `check_rules_for_topic` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:131>) |
| `start_in_thread` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:154>) |
| `start_in_thread._loop` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:162>) |
| `main` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/rule_worker.py:176>) |

## rules_engine/run_rules.py

独立规则与自动执行服务；213 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:1>)。

依赖：`argparse`, `ast`, `json`, `os`, `re`, `state_probe`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_rules` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:24>) |
| `safe_eval` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:29>) |
| `build_env` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:52>) |
| `format_hint` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:148>) |
| `main` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/run_rules.py:157>) |

## rules_engine/state_probe.py

独立规则与自动执行服务；143 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/state_probe.py:1>)。

依赖：`argparse`, `json`, `os`, `sys`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fetch_json` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/state_probe.py:23>) |
| `probe` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/state_probe.py:32>) |
| `summarize` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/state_probe.py:89>) |
| `main` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/rules_engine/state_probe.py:123>) |

## scripts/audit_evidence_semantics.py

开发、验收与文档脚本；102 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_evidence_semantics.py:1>)。

依赖：`argparse`, `hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_evidence_semantics.py:32>) |
| `main.review` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_evidence_semantics.py:81>) |

## scripts/audit_live_writing.py

开发、验收与文档脚本；245 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:1>)。

依赖：`argparse`, `concurrent.futures`, `docx`, `hashlib`, `json`, `os`, `pathlib`, `re`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:57>) |
| `documents` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:61>) |
| `run` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:83>) |
| `run.request` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:89>) |
| `run.execute` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:113>) |
| `main` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/audit_live_writing.py:219>) |

## scripts/check_homework_review.py

开发、验收与文档脚本；90 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_homework_review.py:1>)。

依赖：`argparse`, `hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sqlite3`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PermissiveReviewer` | class | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_homework_review.py:25>) |
| `PermissiveReviewer.json` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_homework_review.py:26>) |
| `main` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_homework_review.py:33>) |

## scripts/check_jev.py

开发、验收与文档脚本；56 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_jev.py:1>)。

依赖：`getpass`, `intelligence.config`, `intelligence.jev`, `json`, `pathlib`, `sys`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `NoRedirect` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_jev.py:15>) |
| `NoRedirect.redirect_request` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_jev.py:16>) |
| `main` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_jev.py:20>) |

## scripts/check_terminal_review.py

开发、验收与文档脚本；49 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_terminal_review.py:1>)。

依赖：`hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/check_terminal_review.py:21>) |

## scripts/eval_campaign_report.py

开发、验收与文档脚本；122 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:1>)。

依赖：`argparse`, `json`, `math`, `pathlib`, `random`, `scripts.eval_feature_matrix`, `scripts.eval_live_matrix`, `statistics`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `percentile` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:16>) |
| `describe` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:21>) |
| `paired` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:44>) |
| `paired.compare` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:52>) |
| `main` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:65>) |
| `main.read` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_campaign_report.py:67>) |

## scripts/eval_feature_matrix.py

开发、验收与文档脚本；295 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:1>)。

依赖：`argparse`, `concurrent.futures`, `datetime`, `docx`, `hashlib`, `intelligence.requirements`, `intelligence.router`, `intelligence.text_requirements`, `intelligence.verification`, `itertools`, `json`, `math`, `os`, `pathlib`, `personal.context`, `personal.store`, `platform`, `research.context`, `research.store`, `shutil`, `statistics`, `sys`, `tempfile`, `time`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:60>) |
| `sha` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:65>) |
| `manifest` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:69>) |
| `wilson` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:84>) |
| `confusion` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:92>) |
| `context_matrix` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:103>) |
| `contract_matrix` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:157>) |
| `memory_matrix` | function | [203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:203>) |
| `memory_matrix.put` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:215>) |
| `memory_matrix.write` | function | [236](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:236>) |
| `freshness_matrix` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:249>) |
| `main` | function | [268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:268>) |
| `main.emit` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_feature_matrix.py:276>) |

## scripts/eval_live_matrix.py

开发、验收与文档脚本；274 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:1>)。

依赖：`argparse`, `concurrent.futures`, `contextlib`, `docx`, `intelligence.config`, `json`, `os`, `pathlib`, `random`, `re`, `research.engine`, `research.evaluate`, `research.model`, `research.store`, `scripts.eval_feature_matrix`, `scripts.smoke_live_delivery`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `research_cases` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:50>) |
| `LiveMeter` | class | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:67>) |
| `LiveMeter.__init__` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:68>) |
| `LiveMeter.can_start` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:69>) |
| `LiveMeter.charge` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:70>) |
| `safe_config` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:73>) |
| `isolated_app` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:84>) |
| `isolated_app.request` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:96>) |
| `three_observable_items` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:119>) |
| `judge_chat` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:136>) |
| `usage_accounting` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:161>) |
| `run_chat` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:175>) |
| `RecordingModel` | class | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:197>) |
| `RecordingModel.__init__` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:198>) |
| `RecordingModel.complete` | function | [199](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:199>) |
| `run_research` | function | [212](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:212>) |
| `main` | function | [230](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_live_matrix.py:230>) |

## scripts/eval_regression_round.py

开发、验收与文档脚本；45 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_regression_round.py:1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `scripts.eval_feature_matrix`, `shutil`, `subprocess`, `sys`, `tempfile`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/eval_regression_round.py:17>) |

## scripts/optimize_intelligence.py

开发、验收与文档脚本；38 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/optimize_intelligence.py:1>)。

依赖：`argparse`, `intelligence.optimizer`, `json`, `pathlib`, `personal.store`, `sys`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/optimize_intelligence.py:12>) |

## scripts/replay_task_completion.py

开发、验收与文档脚本；44 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/replay_task_completion.py:1>)。

依赖：`argparse`, `json`, `pathlib`, `sys`, `task.dag`, `task.executor`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/replay_task_completion.py:14>) |

## scripts/rescore_eval_chat.py

开发、验收与文档脚本；45 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/rescore_eval_chat.py:1>)。

依赖：`argparse`, `copy`, `json`, `pathlib`, `scripts.eval_feature_matrix`, `scripts.eval_live_matrix`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/rescore_eval_chat.py:14>) |

## scripts/smoke_agents.py

开发、验收与文档脚本；247 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:45>) |
| `run.request` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:54>) |
| `run.state` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:60>) |
| `run.checked` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:63>) |
| `run.chat` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:68>) |
| `run.choose` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:113>) |
| `main` | function | [233](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_agents.py:233>) |

## scripts/smoke_browser.py

开发、验收与文档脚本；85 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_browser.py:1>)。

依赖：`argparse`, `json`, `pathlib`, `playwright.sync_api`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_browser.py:12>) |

## scripts/smoke_chat_delivery.py

开发、验收与文档脚本；256 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:1>)。

依赖：`argparse`, `concurrent.futures`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:43>) |
| `run.checked` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:53>) |
| `run.request` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:58>) |
| `run.rows` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:68>) |
| `run.calls` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:73>) |
| `run.assert_visible` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:110>) |
| `run.lose_completed_response` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:157>) |
| `main` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_chat_delivery.py:239>) |

## scripts/smoke_collaboration.py

开发、验收与文档脚本；393 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:1>)。

依赖：`argparse`, `asyncio`, `json`, `os`, `pathlib`, `playwright.async_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:112>) |
| `run.checked` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:118>) |
| `run.sync_request` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:122>) |
| `run.request` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:133>) |
| `run.until` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:135>) |
| `run.chat` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:142>) |
| `run.new` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:144>) |
| `run.collaboration` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:146>) |
| `run.rows` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:148>) |
| `run.offer` | function | [150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:150>) |
| `run.view` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:198>) |
| `run.gate` | function | [254](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:254>) |
| `run.switch_to` | function | [268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:268>) |
| `run.release_gate` | function | [271](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:271>) |
| `main` | function | [377](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_collaboration.py:377>) |

## scripts/smoke_companion_ui.py

开发、验收与文档脚本；301 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_companion_ui.py:1>)。

依赖：`json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_companion_ui.py:47>) |
| `run.request` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_companion_ui.py:55>) |
| `run.checked` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_companion_ui.py:61>) |
| `main` | function | [289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_companion_ui.py:289>) |

## scripts/smoke_delivery_guards.py

开发、验收与文档脚本；214 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:1>)。

依赖：`contextlib`, `io`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:112>) |
| `run.request` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:118>) |
| `run.checked` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:121>) |
| `run.chat` | function | [125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:125>) |
| `main` | function | [205](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_delivery_guards.py:205>) |

## scripts/smoke_execution_contract.py

开发、验收与文档脚本；249 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:1>)。

依赖：`argparse`, `collections`, `contextlib`, `csv`, `json`, `os`, `pathlib`, `re`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `verify_students` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:74>) |
| `verify_students.numbers` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:84>) |
| `verify_students.contains` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:86>) |
| `main` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:99>) |
| `main.save` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:109>) |
| `main.check` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:111>) |
| `main.request` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:135>) |
| `main.start` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:140>) |
| `main.stop` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:153>) |
| `main.chat` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_execution_contract.py:161>) |

## scripts/smoke_intelligence.py

开发、验收与文档脚本；261 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:1>)。

依赖：`concurrent.futures`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:87>) |
| `run.request` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:93>) |
| `run.checked` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:96>) |
| `run.state` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:100>) |
| `run.chat` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:101>) |
| `main` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_intelligence.py:252>) |

## scripts/smoke_live_delivery.py

开发、验收与文档脚本；112 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_delivery.py:1>)。

依赖：`argparse`, `concurrent.futures`, `intelligence.config`, `json`, `os`, `pathlib`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_delivery.py:39>) |
| `main.request` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_delivery.py:61>) |

## scripts/smoke_live_routing.py

开发、验收与文档脚本；144 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_routing.py:1>)。

依赖：`argparse`, `concurrent.futures`, `docx`, `intelligence.config`, `json`, `os`, `pathlib`, `re`, `scripts.smoke_live_delivery`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_routing.py:24>) |
| `main` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_routing.py:28>) |
| `main.request` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_live_routing.py:58>) |

## scripts/smoke_personal.py

开发、验收与文档脚本；255 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:24>) |
| `run.request` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:31>) |
| `run.checked` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:37>) |
| `run.chat` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:43>) |
| `run.wait_task` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:51>) |
| `main` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_personal.py:235>) |

## scripts/smoke_public_live.py

开发、验收与文档脚本；77 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_public_live.py:1>)。

依赖：`argparse`, `json`, `pathlib`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_public_live.py:10>) |
| `main.request` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_public_live.py:18>) |
| `main.checked` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_public_live.py:24>) |
| `main.chat` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_public_live.py:32>) |

## scripts/smoke_runtime_boundaries.py

开发、验收与文档脚本；292 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:1>)。

依赖：`argparse`, `concurrent.futures`, `http.client`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:68>) |
| `run.request` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:73>) |
| `run.check` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:82>) |
| `run.malformed` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:110>) |
| `run.framing` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:118>) |
| `run.settings` | function | [125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:125>) |
| `run.concurrent_settings` | function | [132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:132>) |
| `run.navigation` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:141>) |
| `run.navigation.route_messages` | function | [150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:150>) |
| `run.research_ui` | function | [178](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:178>) |
| `run.switch_after_settings` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:243>) |
| `run.delete_key` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:249>) |
| `main` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_runtime_boundaries.py:276>) |

## scripts/smoke_shared.py

开发、验收与文档脚本；142 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_shared.py:1>)。

依赖：`argparse`, `base64`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `inspect` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_shared.py:33>) |
| `inspect.checked` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_shared.py:35>) |
| `main` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_shared.py:109>) |

## scripts/smoke_task_quality.py

开发、验收与文档脚本；222 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_task_quality.py:1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_task_quality.py:78>) |
| `main.request` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_task_quality.py:101>) |
| `main.late_reply` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_task_quality.py:126>) |

## scripts/smoke_thinking_copy.py

开发、验收与文档脚本；112 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_thinking_copy.py:1>)。

依赖：`json`, `pathlib`, `playwright.sync_api`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `api` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_thinking_copy.py:20>) |

## scripts/smoke_tool_capabilities.py

开发、验收与文档脚本；189 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_tool_capabilities.py:1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_tool_capabilities.py:96>) |
| `main.save` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_tool_capabilities.py:104>) |
| `main.checked` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_tool_capabilities.py:106>) |
| `main.request` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_tool_capabilities.py:126>) |

## scripts/smoke_turn_completion.py

开发、验收与文档脚本；239 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:1>)。

依赖：`contextlib`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:99>) |
| `run.checked` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:107>) |
| `run.request` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:112>) |
| `run.until` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:119>) |
| `run.delegate` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:128>) |
| `run.delegate.state` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:134>) |
| `main` | function | [225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_turn_completion.py:225>) |

## scripts/smoke_update.py

开发、验收与文档脚本；73 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_update.py:1>)。

依赖：`json`, `pathlib`, `playwright.sync_api`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/smoke_update.py:11>) |

## scripts/stop_local.ps1

开发、验收与文档脚本；46 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/stop_local.ps1:1>)。

## scripts/vendor_frontend.py

开发、验收与文档脚本；60 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/vendor_frontend.py:1>)。

依赖：`base64`, `hashlib`, `io`, `json`, `pathlib`, `tarfile`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fetch` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/vendor_frontend.py:25>) |
| `main` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/scripts/vendor_frontend.py:30>) |

## server.py

启动、HTTP、模型和外围基础设施；7025 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1>)。

依赖：`api_logger`, `argparse`, `attention_metrics`, `base64`, `collections`, `config`, `config_files`, `context_focus`, `copy`, `custom_providers`, `datetime`, `db`, `file_delivery`, `glob`, `hashlib`, `http.server`, `image_gen`, `importlib`, `intelligence.api`, `intelligence.delivery_feedback`, `intelligence.runtime`, `ipaddress`, `itertools`, `json`, `llm`, `llm_cache`, `local_llm`, `loop_detector`, `math`, `mcp_client`, `memory.cmn_retriever`, `memory.cmn_viz`, `memory.embedder`, `memory.entity_store`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.msg_vectors`, `memory.reflection`, `memory.reflection_loop`, `memory.relation_store`, `memory.summary_tree`, `os`, `personal.api`, `personal.budget`, `personal.chat_requests`, `personal.context`, `personal.delegation`, `personal.memory_decisions`, `personal.policy`, `personal.response_guard`, `personal.store`, `personal.turn_outcome`, `platform`, `public_access`, `queue`, `random`, `re`, `reminder_worker`, `research.api`, `rule_worker`, `shutil`, `signal`, `skills_scanner`, `socket`, `sqlite3`, `ssl`, `string`, `subprocess`, `sys`, `task.attention_focus`, `task.dag`, `task.executor`, `task.reflection`, `task.thought_chain`, `task.work_memory`, `threading`, `time`, `tools`, `tools.ask_user`, `tools.audit_guard`, `tools.bash`, `tools.capabilities`, `tools.check_python`, `tools.code_ast`, `tools.delegation_tools`, `tools.discover`, `tools.document_tools`, `tools.domain_book_tools`, `tools.edit_tool`, `tools.execution`, `tools.file_search`, `tools.file_tools`, `tools.focus_tools`, `tools.image_gen_tool`, `tools.important_matters`, `tools.intelligence_tools`, `tools.memory_tools`, `tools.meta_tools`, `tools.mindmap_tools`, `tools.mission_overlay`, `tools.order_memory_tools`, `tools.personal_tools`, `tools.perspective`, `tools.registry`, `tools.research_tools`, `tools.rules_engine_tools`, `tools.spawn_agent`, `tools.task_context`, `tools.task_tools`, `tools.task_v4_tools`, `tools.template_engine`, `tools.tool_router`, `tools.web_fetch`, `tools.web_search`, `traceback`, `urllib.error`, `urllib.parse`, `urllib.request`, `uuid`, `webbrowser`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_matters` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:91>) |
| `_get_matter_items` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:104>) |
| `_set_matters` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:117>) |
| `_init_all_memory_stores` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:127>) |
| `_get_memory_store` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:174>) |
| `_select_stories` | function | [178](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:178>) |
| `_append_intermediate` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:215>) |
| `_resolve_workspace` | function | [228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:228>) |
| `_effective_limit` | function | [261](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:261>) |
| `_model_context_window` | function | [279](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:279>) |
| `_effective_token_limit` | function | [309](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:309>) |
| `_wm_min_token_limit` | function | [327](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:327>) |
| `_runtime_switch` | function | [340](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:340>) |
| `_load_compress_config` | function | [354](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:354>) |
| `_refresh_compress_config` | function | [386](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:386>) |
| `_get_enabled_tool_names` | function | [397](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:397>) |
| `_get_scene_tools` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:416>) |
| `_get_dynamic_tool_names` | function | [456](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:456>) |
| `_record_tool_usage` | function | [492](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:492>) |
| `_estimate_task_complexity` | function | [507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:507>) |
| `_get_enabled_tool_defs` | function | [530](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:530>) |
| `_refresh_tools_enabled` | function | [576](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:576>) |
| `_is_流水账` | function | [588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:588>) |
| `_llm_summarize` | function | [613](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:613>) |
| `_suggestion_cfg` | function | [654](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:654>) |
| `_suggestion_pool` | function | [667](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:667>) |
| `_suggestion_template` | function | [674](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:674>) |
| `_suggestion_context` | function | [694](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:694>) |
| `generate_suggestions_now` | function | [722](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:722>) |
| `_suggestion_refresh_loop` | function | [767](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:767>) |
| `_auto_compress` | function | [784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:784>) |
| `_store_compressed_original` | function | [837](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:837>) |
| `_load_compressed_originals` | function | [863](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:863>) |
| `get_compressed_original` | function | [902](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:902>) |
| `_attach_compressed_originals` | function | [922](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:922>) |
| `_build_clipboard_recovery` | function | [952](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:952>) |
| `_estimate_tokens` | function | [1008](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1008>) |
| `_estimate_tokens._count_text` | function | [1013](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1013>) |
| `_image_size_from_bytes` | function | [1054](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1054>) |
| `_tokens_from_size` | function | [1106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1106>) |
| `_image_tokens_from_path` | function | [1120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1120>) |
| `_image_tokens_from_data_url` | function | [1130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1130>) |
| `_estimate_tools_tokens` | function | [1144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1144>) |
| `_lookup_first_user_msg` | function | [1162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1162>) |
| `_strip_orphaned_tool_messages` | function | [1178](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1178>) |
| `_apply_context_wall` | function | [1206](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1206>) |
| `_trim_context_to_budget` | function | [1241](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1241>) |
| `_compress_context` | function | [1303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1303>) |
| `_is_hanging_announcement` | function | [1354](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1354>) |
| `_inject_context_hints` | function | [1359](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1359>) |
| `TopicManager` | class | [1468](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1468>) |
| `TopicManager.__init__` | function | [1469](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1469>) |
| `TopicManager.list_topics` | function | [1472](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1472>) |
| `TopicManager.create_topic` | function | [1475](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1475>) |
| `TopicManager.delete_topic` | function | [1485](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1485>) |
| `TopicManager.rename_topic` | function | [1488](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1488>) |
| `TopicManager.get_topic` | function | [1491](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1491>) |
| `TopicManager.get_or_create` | function | [1494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1494>) |
| `_bootstrap_data` | function | [1502](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1502>) |
| `get_model_config` | function | [1572](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1572>) |
| `_save_model_config` | function | [1582](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1582>) |
| `_persist_model_config_locked` | function | [1588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1588>) |
| `_fetch_provider_models` | function | [1631](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1631>) |
| `_get_provider_key` | function | [1676](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1676>) |
| `_custom_provider` | function | [1692](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1692>) |
| `_vision_capable` | function | [1702](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1702>) |
| `_vision_fallback_config` | function | [1729](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1729>) |
| `_model_vision_flag` | function | [1761](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1761>) |
| `_vision_fallback_enabled` | function | [1774](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1774>) |
| `_prepare_vision_request` | function | [1788](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1788>) |
| `_build_model_list` | function | [1828](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1828>) |
| `_build_model_list._row` | function | [1970](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1970>) |
| `get_ips` | function | [1996](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:1996>) |
| `_drain_injections` | function | [2043](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2043>) |
| `set_working` | function | [2054](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2054>) |
| `_purge_expired_locked` | function | [2073](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2073>) |
| `finish_working` | function | [2081](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2081>) |
| `get_working_all` | function | [2100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2100>) |
| `get_working` | function | [2106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2106>) |
| `clear_working` | function | [2115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2115>) |
| `_is_peak_hour` | function | [2156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2156>) |
| `_cost_cny` | function | [2161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2161>) |
| `_accumulate_cost` | function | [2184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2184>) |
| `_balance_now` | function | [2213](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2213>) |
| `_query_balance` | function | [2243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2243>) |
| `_invalidate_balance` | function | [2296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2296>) |
| `_pip_host_is_internal` | function | [2322](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2322>) |
| `_pip_safe_url` | function | [2333](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2333>) |
| `_PipRedirectHandler` | class | [2362](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2362>) |
| `_PipRedirectHandler.redirect_request` | function | [2365](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2365>) |
| `_pip_frame_policy` | function | [2375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2375>) |
| `_pip_proxy_build` | function | [2416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2416>) |
| `RequestBodyError` | class | [2471](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2471>) |
| `RequestBodyError.__init__` | function | [2472](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2472>) |
| `Handler` | class | [2477](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2477>) |
| `Handler.log_message` | function | [2482](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2482>) |
| `Handler._json` | function | [2494](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2494>) |
| `Handler._read_body` | function | [2511](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2511>) |
| `Handler._read_json_body` | function | [2541](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2541>) |
| `Handler._parse_query` | function | [2552](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2552>) |
| `Handler._sse_send` | function | [2556](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2556>) |
| `Handler._check_auth` | function | [2563](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2563>) |
| `Handler.do_GET` | function | [2567](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2567>) |
| `Handler.do_GET.cat_of` | function | [3378](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3378>) |
| `Handler._serve_static` | function | [3636](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3636>) |
| `Handler.do_POST` | function | [3687](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3687>) |
| `Handler.do_POST._in_dir` | function | [4410](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4410>) |
| `Handler.do_DELETE` | function | [5023](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5023>) |
| `Handler._handle_chat` | function | [5083](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5083>) |
| `Handler._chat_json` | function | [5152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5152>) |
| `Handler._run_chat` | function | [5164](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5164>) |
| `Handler._run_chat._story_et_key` | function | [5528](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5528>) |
| `Handler._run_chat._score` | function | [5574](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5574>) |
| `Handler._run_chat._block_group_key` | function | [5759](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5759>) |
| `Handler._run_chat._compose_system` | function | [5766](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5766>) |
| `Handler._run_chat._flush_stream_output` | function | [6408](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6408>) |
| `Handler._run_chat._on_tool_output` | function | [6435](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6435>) |
| `create_server` | function | [6703](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6703>) |
| `create_server.create_child` | function | [6723](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6723>) |
| `create_server.run_child` | function | [6732](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6732>) |
| `create_server.cancel_child` | function | [6741](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6741>) |
| `main` | function | [6755](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6755>) |
| `main._system_status` | function | [6855](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6855>) |
| `main._reflect` | function | [6867](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6867>) |
| `main._write_draft` | function | [6887](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6887>) |
| `main._update_task_brief` | function | [6919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6919>) |
| `main._hot_reload` | function | [6945](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6945>) |

## setup.bat

启动、HTTP、模型和外围基础设施；14 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/setup.bat:1>)。

## skills_scanner.py

启动、HTTP、模型和外围基础设施；155 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:1>)。

依赖：`os`, `re`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_parse_frontmatter` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:39>) |
| `scan_skills` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:60>) |
| `build_skill_index` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:106>) |
| `list_templates` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:118>) |
| `create_skill_from_template` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/skills_scanner.py:138>) |

## start.bat

启动、HTTP、模型和外围基础设施；10 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/start.bat:1>)。

## state_manager.py

启动、HTTP、模型和外围基础设施；106 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:1>)。

依赖：`json`, `os`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_data_dir` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:21>) |
| `load_guardian_state` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:28>) |
| `save_guardian_state` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:40>) |
| `load_server_state` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:50>) |
| `save_server_state` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:62>) |
| `log_progress` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:72>) |
| `read_progress` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/state_manager.py:87>) |

## stop.bat

启动、HTTP、模型和外围基础设施；3 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/stop.bat:1>)。

## sync/__init__.py

独立设备同步服务；23 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/__init__.py:1>)。

## sync/sync_client.py

独立设备同步服务；283 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:1>)。

依赖：`argparse`, `hashlib`, `json`, `os`, `sqlite3`, `sync.sync_protocol`, `sys`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SyncClient` | class | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:38>) |
| `SyncClient.__init__` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:41>) |
| `SyncClient._api_post` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:50>) |
| `SyncClient._api_get` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:68>) |
| `SyncClient._open_db` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:85>) |
| `SyncClient.sync_all` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:91>) |
| `SyncClient._resolve_local_conflicts` | function | [165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:165>) |
| `SyncClient._apply_remote_rows` | function | [200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:200>) |
| `SyncClient._upsert_local` | function | [209](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:209>) |
| `SyncClient._server_available` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:216>) |
| `SyncClient.sync_loop` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:221>) |
| `SyncClient.run_once` | function | [241](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:241>) |
| `main` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_client.py:252>) |

## sync/sync_protocol.py

独立设备同步服务；166 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:1>)。

依赖：`hashlib`, `json`, `sqlite3`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `row_hash` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:33>) |
| `compute_hash_tree` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:45>) |
| `compute_hash_tree_batch` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:60>) |
| `diff_trees` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:70>) |
| `resolve_conflicts` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:96>) |
| `_upsert_row` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:133>) |
| `fetch_rows` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:142>) |
| `fetch_all_rows_since` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_protocol.py:159>) |

## sync/sync_server.py

独立设备同步服务；444 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:1>)。

依赖：`argparse`, `flask`, `hashlib`, `http.server`, `json`, `os`, `sqlite3`, `sync.sync_protocol`, `sys`, `time`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SyncMasterDB` | class | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:53>) |
| `SyncMasterDB.__init__` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:56>) |
| `SyncMasterDB._ensure_schema` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:63>) |
| `SyncMasterDB.register_device` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:85>) |
| `SyncMasterDB.update_hash_tree` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:94>) |
| `SyncMasterDB.get_remote_hash_tree` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:110>) |
| `SyncMasterDB.list_devices` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:118>) |
| `SyncMasterDB.store_canonical_rows` | function | [125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:125>) |
| `SyncMasterDB._upsert` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:133>) |
| `SyncMasterDB.get_canonical_rows` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:140>) |
| `SyncMasterDB.get_changes_since` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:153>) |
| `SyncMasterDB._columns` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:166>) |
| `SyncMasterDB.close` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:174>) |
| `create_app` | function | [180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:180>) |
| `create_app.health` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:185>) |
| `create_app.handle_hash_tree` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:193>) |
| `create_app.handle_push` | function | [229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:229>) |
| `create_app.handle_pull` | function | [272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:272>) |
| `create_app.list_devices_api` | function | [297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:297>) |
| `SyncHTTPHandler` | class | [305](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:305>) |
| `SyncHTTPHandler._json` | function | [308](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:308>) |
| `SyncHTTPHandler._read_body` | function | [315](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:315>) |
| `SyncHTTPHandler.do_OPTIONS` | function | [322](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:322>) |
| `SyncHTTPHandler.do_GET` | function | [329](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:329>) |
| `SyncHTTPHandler.do_POST` | function | [349](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:349>) |
| `main` | function | [416](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:416>) |

## task/__init__.py

通用 DAG、执行器与任务工作记忆；10 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/__init__.py:1>)。

## task/attention_focus.py

通用 DAG、执行器与任务工作记忆；268 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:1>)。

依赖：`json`, `memory.entity_store`, `memory.relation_store`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AttentionFocus` | class | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:22>) |
| `AttentionFocus.__init__` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:30>) |
| `AttentionFocus.is_empty` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:40>) |
| `AttentionFocus.set_blocks` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:43>) |
| `AttentionFocus.get_block_text` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:47>) |
| `AttentionFocus.get_all_blocks_text` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:60>) |
| `AttentionFocus.clear` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:81>) |
| `slide_out` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:90>) |
| `slide_in` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/attention_focus.py:143>) |

## task/dag.py

通用 DAG、执行器与任务工作记忆；1222 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:1>)。

依赖：`executor`, `hashlib`, `json`, `os`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:25>) |
| `NodeStatus` | class | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:31>) |
| `_make_hash` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:51>) |
| `DAG` | class | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:109>) |
| `DAG.__init__` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:112>) |
| `DAG._ensure_schema` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:118>) |
| `DAG._conn` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:159>) |
| `DAG.create_task` | function | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:170>) |
| `DAG._get_task` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:185>) |
| `DAG.get_task` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:198>) |
| `DAG.set_topic_id` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:201>) |
| `DAG.get_task_by_topic` | function | [217](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:217>) |
| `DAG.save_to_file` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:243>) |
| `DAG.load_from_file` | function | [264](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:264>) |
| `DAG._mark_structural_change` | function | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:314>) |
| `DAG.complete_task` | function | [324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:324>) |
| `DAG.update_task_status` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:364>) |
| `DAG._save_snapshot` | function | [387](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:387>) |
| `DAG._save_snapshot._build_tree` | function | [407](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:407>) |
| `DAG.set_root_node` | function | [438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:438>) |
| `DAG.create_node` | function | [449](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:449>) |
| `DAG.get_node` | function | [470](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:470>) |
| `DAG.get_nodes` | function | [478](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:478>) |
| `DAG.get_children` | function | [496](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:496>) |
| `DAG.get_parent` | function | [507](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:507>) |
| `DAG.get_sibling_status` | function | [513](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:513>) |
| `DAG.get_root` | function | [521](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:521>) |
| `DAG.get_runnable_nodes` | function | [532](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:532>) |
| `DAG.get_blocked_nodes` | function | [558](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:558>) |
| `DAG.get_parent_summary` | function | [569](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:569>) |
| `DAG.set_status` | function | [585](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:585>) |
| `DAG.update_context` | function | [623](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:623>) |
| `DAG.get_tree` | function | [644](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:644>) |
| `DAG.get_tree._build` | function | [655](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:655>) |
| `DAG.insert_node` | function | [670](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:670>) |
| `DAG.remove_node` | function | [699](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:699>) |
| `DAG.update_dependencies` | function | [756](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:756>) |
| `DAG.get_execution_trace` | function | [778](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:778>) |
| `DAG.has_failed_nodes` | function | [797](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:797>) |
| `DAG.get_failed_nodes` | function | [802](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:802>) |
| `DAG.create_edge` | function | [808](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:808>) |
| `DAG.get_edges` | function | [824](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:824>) |
| `DAG.remove_edge` | function | [836](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:836>) |
| `DAG.clear_edges` | function | [846](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:846>) |
| `DAG.clear_all` | function | [856](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:856>) |
| `DAG.archive_all` | function | [877](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:877>) |
| `DAG.get_x6_json` | function | [919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:919>) |
| `DAG.save_x6_json` | function | [1006](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:1006>) |
| `DAG._derive_edges_from_legacy` | function | [1184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:1184>) |

## task/executor.py

通用 DAG、执行器与任务工作记忆；614 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:1>)。

依赖：`attention_focus`, `dag`, `json`, `planner`, `re`, `reflection`, `threading`, `time`, `traceback`, `work_memory`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TaskExecutor` | class | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:31>) |
| `TaskExecutor.__init__` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:41>) |
| `TaskExecutor.init_task` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:53>) |
| `TaskExecutor.validate_edges` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:124>) |
| `TaskExecutor._auto_fix_edges` | function | [191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:191>) |
| `TaskExecutor.get_next_node` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:221>) |
| `TaskExecutor.slide_to_node` | function | [232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:232>) |
| `TaskExecutor.record_issues` | function | [251](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:251>) |
| `TaskExecutor.check_roundtrip` | function | [270](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:270>) |
| `TaskExecutor._check_uncertain_timeout` | function | [296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:296>) |
| `TaskExecutor.finish_task` | function | [305](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:305>) |
| `TaskExecutor.fail_task` | function | [309](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:309>) |
| `TaskExecutor.get_task_context_for_model` | function | [313](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:313>) |
| `TaskExecutor.parse_model_output` | function | [327](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:327>) |
| `TaskExecutor.extract_sub_tasks` | function | [394](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:394>) |
| `TaskExecutor.no_runnable_nodes` | function | [419](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:419>) |
| `TaskExecutor.is_complete` | function | [424](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:424>) |
| `TaskExecutor.set_memory_store` | function | [432](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:432>) |
| `TaskExecutor.run` | function | [438](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/executor.py:438>) |

## task/planner.py

通用 DAG、执行器与任务工作记忆；334 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:1>)。

依赖：`executor`, `json`, `re`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `structured_plan` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:46>) |
| `coarse_plan` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:76>) |
| `coarse_plan_with_feedback` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:94>) |
| `_format_error_report` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:151>) |
| `_parse_plan` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:159>) |
| `_derive_edges_from_dependencies` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:195>) |
| `_fallback_plan` | function | [209](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:209>) |
| `dynamic_split` | function | [224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:224>) |
| `template_load` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:249>) |
| `_template_tree_to_plan` | function | [311](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:311>) |
| `_template_tree_to_plan._walk` | function | [317](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/planner.py:317>) |

## task/prompts.py

通用 DAG、执行器与任务工作记忆；73 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/prompts.py:1>)。

## task/reflection.py

通用 DAG、执行器与任务工作记忆；701 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:1>)。

依赖：`datetime`, `db`, `difflib`, `json`, `memory.entity_store`, `memory.extractor`, `memory.reflection`, `memory.relation_store`, `memory.summary_tree`, `os`, `re`, `skills_scanner`, `sys`, `time`, `tools.important_matters`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `reflect_and_sediment` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:83>) |
| `_task_already_deep_reflected` | function | [286](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:286>) |
| `_extract_entity_ids_from_text` | function | [311](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:311>) |
| `_extract_entities_and_relations` | function | [332](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:332>) |
| `_build_narrative` | function | [390](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:390>) |
| `_build_daily_summary` | function | [427](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:427>) |
| `_gather_entity_ids` | function | [452](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:452>) |
| `_get_solved_entries` | function | [474](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:474>) |
| `_worth_remembering` | function | [489](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:489>) |
| `_task_brief_for_lessons` | function | [498](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:498>) |
| `_call_llm` | function | [512](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:512>) |
| `_extract_section` | function | [526](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:526>) |
| `_sediment_matter` | function | [538](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:538>) |
| `_sediment_skill` | function | [578](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:578>) |
| `_sediment_behavior_lessons` | function | [675](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/reflection.py:675>) |

## task/thought_chain.py

通用 DAG、执行器与任务工作记忆；154 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:1>)。

依赖：`dataclasses`, `json`, `os`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ThoughtStep` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:15>) |
| `ThoughtStep.to_line` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:26>) |
| `ThoughtStep.from_line` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:30>) |
| `ThoughtChain` | class | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:37>) |
| `ThoughtChain.__init__` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:40>) |
| `ThoughtChain._ensure_dir` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:47>) |
| `ThoughtChain.file_path` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:51>) |
| `ThoughtChain._sync_next_id` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:57>) |
| `ThoughtChain.append` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:73>) |
| `ThoughtChain.get_recent` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:94>) |
| `ThoughtChain.get_history` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:99>) |
| `ThoughtChain.get_all` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:105>) |
| `ThoughtChain._read_all` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:108>) |
| `ThoughtChain.format_hot_layer` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:123>) |
| `ThoughtChain.format_warm_layer` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:135>) |
| `ThoughtChain.last_step` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:146>) |
| `ThoughtChain.step_count` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/thought_chain.py:151>) |

## task/work_memory.py

通用 DAG、执行器与任务工作记忆；381 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:1>)。

依赖：`json`, `memory.fragment_store`, `os`, `sqlite3`, `sys`, `threading`, `time`, `tools.registry`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:26>) |
| `WorkMemory` | class | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:53>) |
| `WorkMemory.__init__` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:56>) |
| `WorkMemory._ensure_schema` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:62>) |
| `WorkMemory._conn` | function | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:75>) |
| `WorkMemory.add_entry` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:86>) |
| `WorkMemory.resolve_entry` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:107>) |
| `WorkMemory.escalate_entry` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:123>) |
| `WorkMemory.close_entry` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:138>) |
| `WorkMemory.get_open_entries` | function | [153](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:153>) |
| `WorkMemory.count_questions` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:172>) |
| `WorkMemory.has_blocker` | function | [184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:184>) |
| `WorkMemory.get_questions` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:195>) |
| `WorkMemory.get_blockers` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:198>) |
| `WorkMemory.get_solved_blockers` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:201>) |
| `WorkMemory.get_uncertains` | function | [218](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:218>) |
| `WorkMemory.get_node_entries` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:221>) |
| `WorkMemory.save_roundtrip_result` | function | [226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:226>) |
| `WorkMemory.get_last_roundtrip_result` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:242>) |
| `WorkMemory.clear` | function | [256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:256>) |
| `roundtrip_solve` | function | [269](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:269>) |

## tests/chat_identity.test.js

离线回归测试；165 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `processGrouping` | function | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:7>) |
| `callback@17` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:17>) |
| `callback@17 / callback@26` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:26>) |
| `callback@31` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:31>) |
| `callback@31 / callback@41` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:41>) |
| `callback@45` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:45>) |
| `callback@52` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:52>) |
| `callback@62` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:62>) |
| `callback@70` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:70>) |
| `callback@82` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:82>) |
| `callback@90` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:90>) |
| `callback@99` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:99>) |
| `callback@99 / callback@100` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:100>) |
| `callback@99 / callback@102` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:102>) |
| `callback@105` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:105>) |
| `callback@113` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:113>) |
| `callback@113 / callback@126` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:126>) |
| `callback@113 / callback@126` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:126>) |
| `callback@113 / callback@126` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:126>) |
| `callback@113 / callback@128` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:128>) |
| `callback@113 / callback@129` | function | [129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:129>) |
| `callback@132` | function | [132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:132>) |
| `callback@132 / callback@140` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:140>) |
| `callback@132 / callback@140` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:140>) |
| `callback@132 / callback@140` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:140>) |
| `callback@143` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:143>) |
| `callback@143 / callback@149` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:149>) |
| `callback@143 / callback@151` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:151>) |
| `callback@143 / callback@151` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:151>) |
| `callback@154` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:154>) |
| `callback@154 / callback@159` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:159>) |
| `callback@154 / callback@161` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/chat_identity.test.js:161>) |

## tests/money.test.js

离线回归测试；22 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/money.test.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@5` | function | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/money.test.js:5>) |
| `callback@11` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/money.test.js:11>) |
| `callback@18` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/money.test.js:18>) |

## tests/test_agents.py

离线回归测试；264 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:1>)。

依赖：`concurrent.futures`, `json`, `pathlib`, `personal.api`, `personal.context`, `personal.policy`, `personal.store`, `research.store`, `tempfile`, `tools.important_matters`, `tools.memory_tools`, `tools.meta_tools`, `tools.personal_tools`, `tools.task_context`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AgentTests` | class | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:19>) |
| `AgentTests.setUp` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:20>) |
| `AgentTests.memory` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:29>) |
| `AgentTests.edit` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:32>) |
| `AgentTests.test_old_conversations_and_public_memory_remain_compatible` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:37>) |
| `AgentTests.test_private_memory_is_persistent_and_inaccessible_to_other_roles` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:47>) |
| `AgentTests.test_main_default_name_migration_preserves_ownership_and_is_idempotent` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:59>) |
| `AgentTests.test_main_name_migration_keeps_user_customization` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:72>) |
| `AgentTests.test_main_name_migration_does_not_overwrite_an_existing_name` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:77>) |
| `AgentTests.test_scope_priority_is_not_recency_and_context_is_explainable` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:84>) |
| `AgentTests.test_role_revision_is_pinned_while_memory_refreshes_each_tool_turn` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:101>) |
| `AgentTests.test_same_keys_in_two_roles_update_independently` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:113>) |
| `AgentTests.test_same_keys_in_two_roles_update_independently.write` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:114>) |
| `AgentTests.test_concurrent_role_edit_rejects_stale_writer` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:124>) |
| `AgentTests.test_concurrent_role_edit_rejects_stale_writer.update` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:126>) |
| `AgentTests.test_custom_profile_validation_and_normalized_duplicate_name` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:136>) |
| `AgentTests.test_archiving_preserves_existing_chat_and_memory_but_blocks_new_chat` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:144>) |
| `AgentTests.test_handoff_copies_only_explicit_brief_and_optional_project` | function | [158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:158>) |
| `AgentTests.test_handoff_validation_does_not_leave_partial_binding` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:175>) |
| `AgentTests.test_legacy_recall_never_injects_foreign_or_unowned_conversations` | function | [182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:182>) |
| `AgentTests.test_model_role_memory_is_private_and_still_requires_user_evidence` | function | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:187>) |
| `AgentTests.test_roles_api_before_first_conversation_and_origin_validation` | function | [202](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:202>) |
| `AgentTests.test_interaction_tone_does_not_leak_between_roles` | function | [212](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:212>) |
| `AgentTests.test_folded_tools_cannot_bypass_role_memory_guard` | function | [227](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:227>) |
| `AgentTests.test_crystal_browse_is_filtered_even_when_called_directly` | function | [234](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:234>) |
| `AgentTests.test_invalid_role_rejected_before_creating_topic_and_failed_bind_rolls_back` | function | [248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_agents.py:248>) |

## tests/test_chat_requests.py

离线回归测试；84 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:1>)。

依赖：`concurrent.futures`, `contextlib`, `pathlib`, `personal.chat_requests`, `sqlite3`, `tempfile`, `unittest`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ChatRequestTests` | class | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:11>) |
| `ChatRequestTests.setUp` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:12>) |
| `ChatRequestTests.test_equal_messages_are_new_turns_with_different_ids` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:21>) |
| `ChatRequestTests.test_same_id_replays_its_own_reply_not_a_later_turn` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:28>) |
| `ChatRequestTests.test_running_request_has_explicit_processing_state` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:36>) |
| `ChatRequestTests.test_same_id_with_changed_text_or_attachment_is_rejected` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:43>) |
| `ChatRequestTests.test_concurrent_retries_claim_exactly_one_execution` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:49>) |
| `ChatRequestTests.test_request_ids_are_scoped_to_topic` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:55>) |
| `ChatRequestTests.test_restart_marks_incomplete_requests_but_preserves_completed_reply` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:59>) |
| `ChatRequestTests.test_legacy_clients_get_new_ids_and_invalid_ids_are_rejected` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:70>) |
| `ChatRequestTests.test_deleting_topic_removes_delivery_records` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:76>) |

## tests/test_collaboration.py

离线回归测试；371 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:1>)。

依赖：`concurrent.futures`, `db`, `json`, `pathlib`, `personal.agents`, `personal.chat_requests`, `personal.delegation`, `personal.memory_decisions`, `personal.store`, `research.store`, `sqlite3`, `tempfile`, `threading`, `time`, `tools.personal_tools`, `tools.task_context`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `CollaborationTests` | class | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:23>) |
| `CollaborationTests.setUp` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:24>) |
| `CollaborationTests.cleanup` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:44>) |
| `CollaborationTests.create_child` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:50>) |
| `CollaborationTests.run_child` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:57>) |
| `CollaborationTests.offer` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:64>) |
| `CollaborationTests.complete` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:67>) |
| `CollaborationTests.evidence` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:74>) |
| `CollaborationTests.save` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:84>) |
| `CollaborationTests.test_name_auto_shares_and_later_confirmation_uses_original_user_row` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:88>) |
| `CollaborationTests.test_explicit_private_request_overrides_model_public_guess` | function | [95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:95>) |
| `CollaborationTests.test_role_and_project_auto_scope_are_distinct` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:101>) |
| `CollaborationTests.test_assistant_tool_other_topic_and_synthetic_rows_cannot_be_evidence` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:110>) |
| `CollaborationTests.test_future_unconsumed_user_messages_do_not_enter_evidence_snapshot` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:123>) |
| `CollaborationTests.test_uncertain_scope_is_durable_and_not_saved_until_user_selects` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:128>) |
| `CollaborationTests.test_sensitive_info_requires_choice_even_if_model_predicts_profile` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:144>) |
| `CollaborationTests.test_skip_never_saves_and_concurrent_scope_choices_only_write_once` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:148>) |
| `CollaborationTests.test_skip_never_saves_and_concurrent_scope_choices_only_write_once.select` | function | [151](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:151>) |
| `CollaborationTests.test_scope_card_rejects_stale_memory_revision` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:162>) |
| `CollaborationTests.test_offer_is_nonblocking_and_repeat_offer_is_idempotent` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:169>) |
| `CollaborationTests.test_two_concurrent_confirmations_start_one_child_without_switching_parent` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:176>) |
| `CollaborationTests.test_main_busy_defers_delivery_and_idle_delivers_once_only_to_origin` | function | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:187>) |
| `CollaborationTests.test_restart_replays_undelivered_result_but_not_execution_or_notification` | function | [205](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:205>) |
| `CollaborationTests.test_restart_marks_active_interrupted_and_preserves_queued_work` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:215>) |
| `CollaborationTests.test_recovery_adopts_completed_request_before_job_commit` | function | [226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:226>) |
| `CollaborationTests.test_cancel_queued_never_starts_and_cancel_running_wins_finish_race` | function | [240](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:240>) |
| `CollaborationTests.test_deleted_origin_never_retargets_completion_to_active_topic` | function | [256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:256>) |
| `CollaborationTests.test_cancellation_during_child_creation_prevents_first_model_call` | function | [265](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:265>) |
| `CollaborationTests.test_cancellation_during_child_creation_prevents_first_model_call.cancel_before_return` | function | [268](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:268>) |
| `CollaborationTests.test_outbox_failure_rolls_back_message_and_delivery_marker_together` | function | [279](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:279>) |
| `CollaborationTests.test_budget_exhaustion_is_partial_not_success` | function | [293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:293>) |
| `CollaborationTests.test_long_child_report_retains_download_links_in_parent_delivery` | function | [303](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:303>) |
| `CollaborationTests.test_long_child_report_retains_download_links_in_parent_delivery.run` | function | [304](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:304>) |
| `CollaborationTests.test_nickname_schema_migration_preserves_custom_profile_and_adds_history` | function | [323](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:323>) |
| `CollaborationTests.test_only_main_can_offer_and_child_or_foreign_topic_cannot_confirm` | function | [334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:334>) |
| `CollaborationTests.test_worker_bound_and_failure_are_persisted` | function | [345](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:345>) |
| `CollaborationTests.test_nickname_edit_preserves_role_identity_memory_and_history` | function | [360](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_collaboration.py:360>) |

## tests/test_context_focus.py

离线回归测试；151 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:1>)。

依赖：`ast`, `context_focus`, `contextlib`, `io`, `pathlib`, `tools.focus_tools`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FocusSelectionTests` | class | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:13>) |
| `FocusSelectionTests.setUp` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:14>) |
| `FocusSelectionTests.test_default_keeps_all_blocks_without_mutating_input` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:23>) |
| `FocusSelectionTests.test_focused_context_keeps_task_plan_and_tools` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:31>) |
| `FocusSelectionTests.test_pressure_never_reintroduces_removed_blocks` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:36>) |
| `FocusSelectionTests.test_pressure_at_level_13_reduces_selected_blocks` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:49>) |
| `FocusSelectionTests.test_strictest_threshold_does_not_restore_full_context` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:54>) |
| `FocusSelectionTests.test_explicit_and_custom_choices_are_not_automatically_changed` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:57>) |
| `FocusSelectionTests.test_custom_selection_overrides_the_default_full_context` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:61>) |
| `FocusToolTests` | class | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:66>) |
| `FocusToolTests.setUp` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:67>) |
| `FocusToolTests.test_manual_focus_does_not_import_the_server` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:73>) |
| `FocusToolTests.test_no_topic_does_not_write_state` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:82>) |
| `ServerPressureTests` | class | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:90>) |
| `ServerPressureTests.setUpClass` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:92>) |
| `ServerPressureTests.run_pressure` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:108>) |
| `ServerPressureTests.test_recomposition_preserves_rule_reminders` | function | [132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:132>) |
| `ServerPressureTests.test_larger_recomposition_is_rejected` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:138>) |
| `ServerPressureTests.test_explicit_focus_is_preserved_by_server` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_context_focus.py:144>) |

## tests/test_currency.py

离线回归测试；43 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:1>)。

依赖：`copy`, `custom_providers`, `intelligence.config`, `intelligence.router`, `io`, `json`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RenminbiTests` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:12>) |
| `RenminbiTests.balance` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:13>) |
| `RenminbiTests.test_provider_prefers_actual_cny_and_exposes_expected_balance_field` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:18>) |
| `RenminbiTests.test_foreign_balance_keeps_units_and_absent_balance_is_not_zero` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:25>) |
| `RenminbiTests.test_legacy_foreign_prices_cannot_become_cny_costs` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_currency.py:30>) |

## tests/test_delivery_contracts.py

离线回归测试；187 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:1>)。

依赖：`concurrent.futures`, `intelligence.contracts`, `intelligence.runtime`, `intelligence.verification`, `io`, `json`, `openpyxl`, `pathlib`, `personal.budget`, `personal.response_guard`, `queue`, `tempfile`, `threading`, `tools.bash`, `unittest`, `unittest.mock`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DeliveryContracts` | class | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:20>) |
| `DeliveryContracts.setUp` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:21>) |
| `DeliveryContracts.docx` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:29>) |
| `DeliveryContracts.legacy` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:36>) |
| `DeliveryContracts.test_wrong_file_type_rejected_before_lock_and_valid_registration_still_works` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:40>) |
| `DeliveryContracts.test_real_docx_text_counts_and_failed_content` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:46>) |
| `DeliveryContracts.test_ignored_rejected_contract_cannot_silently_become_basic_success` | function | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:56>) |
| `DeliveryContracts.test_legacy_invalid_checklist_is_correctable_without_weakening_effective_rules` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:67>) |
| `DeliveryContracts.test_valid_requirements_cannot_be_rewritten_even_with_correction_reason` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:87>) |
| `DeliveryContracts.test_concurrent_identical_corrections_are_idempotent` | function | [95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:95>) |
| `DeliveryContracts.test_resource_limits_and_entity_xml_are_unverified_not_repairable_files` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:102>) |
| `DeliveryContracts.test_formula_range_unknown_does_not_claim_success_or_trigger_repair` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:111>) |
| `DeliveryContracts.test_auxiliary_unverified_is_labeled_separately_from_file_failure` | function | [120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:120>) |
| `DeliveryContracts.test_malformed_ranges_empty_requirements_and_path_escape_rejected` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:127>) |
| `CompletionAndDecoding` | class | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:135>) |
| `CompletionAndDecoding.test_real_delivered_answer_and_optional_offer_do_not_force_tools` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:136>) |
| `CompletionAndDecoding.test_dsml_is_never_visible_across_any_chunk_boundary` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:144>) |
| `CompletionAndDecoding.test_normal_code_html_math_preserved_and_partial_markup_quarantined` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:154>) |
| `CompletionAndDecoding.test_utf8_and_windows_output_are_decoded_before_streaming` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:162>) |
| `CompletionAndDecoding.test_actual_hidden_cmd_chinese_filename` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_contracts.py:174>) |

## tests/test_delivery_debug.py

离线回归测试；188 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:1>)。

依赖：`intelligence.contracts`, `intelligence.text_requirements`, `intelligence.verification`, `io`, `json`, `llm`, `pathlib`, `personal.response_guard`, `tempfile`, `tools.edit_tool`, `tools.registry`, `unittest`, `unittest.mock`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RequirementGroundingTests` | class | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:17>) |
| `RequirementGroundingTests.test_actual_ambiguous_request_cannot_invent_hard_tolerance_or_paragraphs` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:18>) |
| `RequirementGroundingTests.test_explicit_limits_are_derived_not_weakened_by_model` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:34>) |
| `RequirementGroundingTests.test_goals_have_no_made_up_range_but_exact_and_range_requests_do` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:43>) |
| `RequirementGroundingTests.test_old_inferred_limits_can_be_corrected_but_explicit_ones_cannot` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:50>) |
| `ExactEditingTests` | class | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:58>) |
| `ExactEditingTests.test_sentence_edit_preserves_entire_surrounding_paragraph` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:59>) |
| `ExactEditingTests.test_exact_match_wins_over_similar_longer_line` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:65>) |
| `ExactEditingTests.test_partial_batch_never_writes_and_whitespace_only_matching_works` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:71>) |
| `WireAndFinalizationTests` | class | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:78>) |
| `WireAndFinalizationTests.test_thinking_mode_switch_preserves_tool_history_without_fabricating_reasoning` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:79>) |
| `WireAndFinalizationTests.test_malformed_json_never_executes_partial_arguments_or_defaults` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:94>) |
| `WireAndFinalizationTests.test_bad_wire_arguments_keep_usage_and_tool_pair_with_explicit_error` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:108>) |
| `WireAndFinalizationTests.test_finalization_is_grounded_snapshot_not_unfinished_tool_history` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:122>) |
| `WireAndFinalizationTests.test_reasoning_and_explicit_no_tools_wire` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:128>) |
| `WireAndFinalizationTests.test_tool_call_finish_reason_and_trailing_usage_are_preserved` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:140>) |
| `WireAndFinalizationTests.test_text_finish_waits_for_trailing_usage_and_emits_done_once` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:156>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage` | function | [169](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:169>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail` | class | [170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:170>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail.__iter__` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:172>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail.close` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_delivery_debug.py:175>) |

## tests/test_document_tools.py

离线回归测试；79 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:1>)。

依赖：`docx`, `intelligence.verification`, `pathlib`, `tempfile`, `tools.document_tools`, `tools.file_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DocumentToolTests` | class | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:11>) |
| `DocumentToolTests.test_retitle_preserves_body_tables_styles_and_original_when_saving_as` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:12>) |
| `DocumentToolTests.setUp` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:27>) |
| `DocumentToolTests.test_quotes_multiline_and_code_text_stay_exact_data` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:34>) |
| `DocumentToolTests.test_failed_replace_keeps_previous_document_and_cleans_staging_file` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:49>) |
| `DocumentToolTests.test_invalid_input_and_paths_never_write` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:58>) |
| `DocumentToolTests.test_revision_replaces_the_actual_word_and_uses_no_script` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_document_tools.py:70>) |

## tests/test_evaluation_bounds.py

离线回归测试；41 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:1>)。

依赖：`docx`, `intelligence.requirements`, `intelligence.text_requirements`, `intelligence.verification`, `json`, `pathlib`, `tempfile`, `unittest`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ExplicitBoundaryRegression` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:12>) |
| `ExplicitBoundaryRegression.test_named_and_prohibitive_bounds_keep_their_direction` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:13>) |
| `ExplicitBoundaryRegression.test_distant_or_approximate_bound_is_not_an_exact_limit` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:23>) |
| `ExplicitBoundaryRegression.test_real_word_is_rejected_when_named_limit_is_exceeded` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:27>) |
| `ExplicitBoundaryRegression.test_cancelled_conditions_differ_from_prohibitive_bounds` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_evaluation_bounds.py:35>) |

## tests/test_execution_contract.py

离线回归测试；274 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `loop_detector`, `mcp_client`, `pathlib`, `tempfile`, `threading`, `tools`, `tools.meta_tools`, `tools.progress`, `tools.task_context`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ExecutionContractTests` | class | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:19>) |
| `ExecutionContractTests.setUp` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:20>) |
| `ExecutionContractTests.turn` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:32>) |
| `ExecutionContractTests.install` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:36>) |
| `ExecutionContractTests.forms` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:44>) |
| `ExecutionContractTests.test_disabled_tool_cannot_execute_directly` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:50>) |
| `ExecutionContractTests.test_all_call_forms_share_policy_and_one_result_envelope` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:58>) |
| `ExecutionContractTests.test_gateway_cannot_bypass_fetch_policy_with_flat_or_json_args` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:73>) |
| `ExecutionContractTests.test_failed_execution_and_bookkeeping_do_not_reset_discovery` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:83>) |
| `ExecutionContractTests.test_planning_phase_is_enforced_at_execution_and_survives_new_turn` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:94>) |
| `ExecutionContractTests.test_quoted_or_negated_confirmation_does_not_release_planning` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:111>) |
| `ExecutionContractTests.test_actual_gateway_sources_are_observed_once_with_the_right_url` | function | [120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:120>) |
| `ExecutionContractTests.test_failed_tool_cannot_keep_running_or_clear_stop_with_a_later_success` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:134>) |
| `ExecutionContractTests.test_new_read_results_allow_long_research_but_identical_reads_are_bounded` | function | [146](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:146>) |
| `ExecutionContractTests.test_real_different_writes_are_progress_but_repeated_checkpoints_are_not` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:156>) |
| `ExecutionContractTests.test_memory_reads_allowed_while_planning_but_writes_and_extensions_are_not` | function | [165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:165>) |
| `ExecutionContractTests.test_mcp_tools_use_the_same_capability_snapshot_and_preserve_error_flag` | function | [179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:179>) |
| `ExecutionContractTests.test_two_topics_have_independent_planning_gates_and_cancel_is_explicit` | function | [195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:195>) |
| `ExecutionContractTests.test_visibility_and_execution_use_the_same_frozen_enabled_snapshot` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:201>) |
| `ExecutionContractTests.test_latest_requirements_survive_planning_revisions_and_confirmation` | function | [208](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:208>) |
| `ExecutionContractTests.test_repair_then_retry_is_not_mistaken_for_an_identical_failure_loop` | function | [220](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:220>) |
| `ExecutionContractTests.test_archive_pagination_is_progress_but_cannot_reset_discovery` | function | [228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:228>) |
| `ExecutionContractTests.test_multiaction_reads_do_not_reset_failed_execution_or_count_changed_arguments` | function | [244](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:244>) |
| `ExecutionContractTests.test_legacy_loop_warnings_do_not_leak_into_the_next_request` | function | [263](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_execution_contract.py:263>) |

## tests/test_file_delivery.py

离线回归测试；30 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_file_delivery.py:1>)。

依赖：`file_delivery`, `unittest`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FileDeliveryTests` | class | [7](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_file_delivery.py:7>) |
| `FileDeliveryTests.test_chinese_excel_download_has_real_name_and_type` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_file_delivery.py:8>) |
| `FileDeliveryTests.test_preview_media_stays_inline_but_html_is_downloaded` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_file_delivery.py:16>) |
| `FileDeliveryTests.test_header_never_contains_raw_control_characters` | function | [21](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_file_delivery.py:21>) |

## tests/test_intelligence.py

离线回归测试；373 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:1>)。

依赖：`copy`, `intelligence`, `intelligence.api`, `intelligence.experience`, `intelligence.jev`, `intelligence.optimizer`, `intelligence.router`, `intelligence.runtime`, `intelligence.store`, `intelligence.verification`, `io`, `json`, `llm`, `llm_cache`, `openpyxl`, `pathlib`, `personal.budget`, `research.model`, `tempfile`, `threading`, `time`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `IntelligenceCase` | class | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:25>) |
| `IntelligenceCase.setUp` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:26>) |
| `IntelligenceCase.turn` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:34>) |
| `ConfigurationTests` | class | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:38>) |
| `ConfigurationTests.test_default_does_not_require_or_disclose_keys` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:39>) |
| `ConfigurationTests.test_revisions_and_invalid_values_do_not_overwrite` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:51>) |
| `RouterTests` | class | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:63>) |
| `RouterTests.setUp` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:64>) |
| `RouterTests.route` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:73>) |
| `RouterTests.test_simple_escalation_and_original_config_immutability` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:77>) |
| `RouterTests.test_finalization_uses_fast_slot_after_complex_work_or_tool_failure` | function | [84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:84>) |
| `RouterTests.test_shadow_missing_model_and_context_keep_original` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:89>) |
| `RouterTests.test_tool_images_json_and_incomplete_pairs_gate_switch` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:97>) |
| `RouterTests.test_credentials_never_cross_endpoints` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:106>) |
| `RouterTests.test_cache_namespaces_provider_protocol_and_thinking` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:115>) |
| `RouterTests.test_failed_optional_models_fall_back_without_changing_budget` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:123>) |
| `RouterTests.test_missing_usage_or_prices_are_unknown_not_free` | function | [132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:132>) |
| `JevTests` | class | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:141>) |
| `JevTests.response` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:142>) |
| `JevTests.response.answer` | function | [143](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:143>) |
| `JevTests.test_wire_contract_and_shared_budget` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:149>) |
| `JevTests.test_wire_contract_and_shared_budget.transport` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:152>) |
| `JevTests.test_malformed_low_confidence_timeout_and_cancel` | function | [164](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:164>) |
| `JevTests.test_secret_requests_skip_new_provider` | function | [182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:182>) |
| `JevTests.test_jev_leaves_last_generation_call_available` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:188>) |
| `VerificationTests` | class | [197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:197>) |
| `VerificationTests.workbook` | function | [198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:198>) |
| `VerificationTests.test_workbook_checks_and_formula_limit_are_honest` | function | [205](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:205>) |
| `VerificationTests.test_modified_file_revalidated_and_missing_extension_detected` | function | [215](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:215>) |
| `VerificationTests.test_csv_json_missing_files_and_path_boundaries` | function | [225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:225>) |
| `VerificationTests.test_contract_cannot_drop_requirements_after_failure` | function | [233](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:233>) |
| `VerificationTests.test_auxiliary_source_does_not_disqualify_checked_deliverable` | function | [245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:245>) |
| `VerificationTests.test_cancel_and_budget_never_allow_repair` | function | [251](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:251>) |
| `VerificationTests.test_optional_store_failure_preserves_answer_without_claiming_verification` | function | [257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:257>) |
| `ExperienceTests` | class | [272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:272>) |
| `ExperienceTests.propose` | function | [273](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:273>) |
| `ExperienceTests.test_candidates_not_in_context_and_other_roles_cannot_see` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:276>) |
| `ExperienceTests.test_version_conflict_expiration_links_and_replacement_cycle` | function | [284](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:284>) |
| `ExperienceTests.test_cross_scope_links_and_unverified_learning_rejected` | function | [296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:296>) |
| `ExperienceTests.test_prompt_activation_is_scoped_and_pinned_per_turn` | function | [301](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:301>) |
| `ApiAndResearchTests` | class | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:314>) |
| `ApiAndResearchTests.test_management_origin_and_topic_isolation` | function | [315](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:315>) |
| `ApiAndResearchTests.test_research_uses_same_router_and_counts_retries` | function | [327](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:327>) |
| `OptimizerTests` | class | [342](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:342>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection` | function | [343](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:343>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture` | class | [348](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:348>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture.complete` | function | [349](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:349>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture.json` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:353>) |
| `OptimizerTests.test_duplicate_split_groups_rejected` | function | [364](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_intelligence.py:364>) |

## tests/test_legacy_repairs.py

离线回归测试；149 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:1>)。

依赖：`context_focus`, `custom_providers`, `memory.file_crystal_store`, `memory.file_slicer`, `pathlib`, `sqlite3`, `task.executor`, `tempfile`, `tools.focus_tools`, `tools.order_memory_core`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FocusLifetimeTests` | class | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:17>) |
| `FocusLifetimeTests.setUp` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:18>) |
| `FocusLifetimeTests.configure` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:24>) |
| `FocusLifetimeTests.test_countdown_survives_separate_request_reads` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:29>) |
| `FocusLifetimeTests.test_new_setting_is_not_consumed_by_previous_call` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:41>) |
| `CrystalInvalidationTests` | class | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:49>) |
| `CrystalInvalidationTests.setUp` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:50>) |
| `CrystalInvalidationTests.states` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:64>) |
| `CrystalInvalidationTests.test_changed_leaf_invalidates_all_ancestors` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:71>) |
| `CrystalInvalidationTests.test_append_invalidates_summaries_but_keeps_original_leaf` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:76>) |
| `CrystalInvalidationTests.test_file_deletion_invalidates_old_tree` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:81>) |
| `OrderMemoryTests` | class | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:89>) |
| `OrderMemoryTests.setUp` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:90>) |
| `OrderMemoryTests.test_unknown_is_not_arbitrarily_ordered` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:96>) |
| `OrderMemoryTests.test_normalization_and_persistence` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:101>) |
| `OrderMemoryTests.test_repetition_reduces_updates_but_not_event_writes` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:107>) |
| `OrderMemoryTests.test_cycle_is_recorded_without_overwriting_weights` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:113>) |
| `OrderMemoryTests.test_contexts_allow_opposite_preferences` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:121>) |
| `LegacyExecutionTests` | class | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:130>) |
| `LegacyExecutionTests.test_missing_model_cannot_mark_nodes_done` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:131>) |
| `LegacyExecutionTests.test_provider_update_preserves_models_and_redacts_key` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_legacy_repairs.py:138>) |

## tests/test_model_routing.py

离线回归测试；184 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:1>)。

依赖：`copy`, `intelligence`, `intelligence.router`, `io`, `json`, `llm`, `personal.budget`, `research.model`, `tests.test_intelligence`, `threading`, `unittest.mock`, `urllib.error`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ModelRoutingTests` | class | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:17>) |
| `ModelRoutingTests.setUp` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:18>) |
| `ModelRoutingTests.route` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:30>) |
| `ModelRoutingTests.turn_with_routes` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:34>) |
| `ModelRoutingTests.test_legacy_config_load_and_secret_round_trip` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:38>) |
| `ModelRoutingTests.test_low_cost_key_and_latency_are_independent_of_main` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:52>) |
| `ModelRoutingTests.test_missing_credentials_fall_back_before_network` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:59>) |
| `ModelRoutingTests.test_capability_and_context_fallback_preserve_messages` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:68>) |
| `ModelRoutingTests.test_sensitive_context_and_authoritative_stages_avoid_economy` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:80>) |
| `ModelRoutingTests.test_request_escalates_without_repeating_failed_tier` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:89>) |
| `ModelRoutingTests.test_tool_failure_after_economy_failure_escalates_to_strong` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:100>) |
| `ModelRoutingTests.test_document_writer_uses_ordinary_tier_even_with_simple_prediction` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:107>) |
| `ModelRoutingTests.test_jev_is_skipped_when_rules_are_clear_but_used_for_uncertainty` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:113>) |
| `ModelRoutingTests.test_price_estimate_does_not_apply_short_input_price_to_large_input` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:124>) |
| `ModelRoutingTests.test_qwen_stream_body_has_provider_specific_options_and_preserves_tool_pairs` | function | [129](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:129>) |
| `ModelRoutingTests.test_optional_connection_timeout_has_no_same_model_retry` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:148>) |
| `ModelRoutingTests.test_http_json_and_timeout_failures_change_provider_without_key_leak` | function | [155](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:155>) |
| `ModelRoutingTests.test_summary_can_recover_from_two_failed_tiers` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_model_routing.py:176>) |

## tests/test_personal.py

离线回归测试；223 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:1>)。

依赖：`json`, `pathlib`, `personal.api`, `personal.budget`, `personal.context`, `personal.store`, `research.store`, `tempfile`, `tools.personal_tools`, `tools.research_tools`, `tools.task_context`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PersonalTests` | class | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:18>) |
| `PersonalTests.setUp` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:19>) |
| `PersonalTests.memory` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:25>) |
| `PersonalTests.project` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:28>) |
| `PersonalTests.test_global_memory_survives_reopen_and_new_conversation` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:31>) |
| `PersonalTests.test_project_scope_and_checkpoint_follow_explicit_attachment` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:36>) |
| `PersonalTests.test_correction_forgetting_and_audit` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:47>) |
| `PersonalTests.test_foreign_project_memory_cannot_be_changed_or_read` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:59>) |
| `PersonalTests.test_project_stale_revision_rejected` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:67>) |
| `PersonalTests.test_project_override_and_context_refresh_do_not_accumulate` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:74>) |
| `PersonalTests.test_bounded_context_advertises_omitted_memories` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:90>) |
| `PersonalTests.test_chat_archives_round_trip_and_cannot_cross_topics` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:98>) |
| `PersonalTests.test_research_staleness_and_project_link_are_visible` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:114>) |
| `PersonalTests.test_tool_memory_requires_user_quote_and_explicit_topic` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:127>) |
| `PersonalTests.test_project_create_will_not_overwrite_existing_project` | function | [140](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:140>) |
| `PersonalTests.test_research_tool_binds_request_topic_and_selected_sources` | function | [148](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:148>) |
| `PersonalTests.test_personal_api_validation_and_explicit_ui_edit` | function | [162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:162>) |
| `PersonalTests.test_budget_counts_failed_calls_and_refuses_reset_by_continuation` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:175>) |
| `PersonalTests.test_budget_enforces_time_and_output_allowance` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:185>) |
| `PersonalTests.test_budget_settles_actual_usage_without_refunding_a_failed_attempt` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:192>) |
| `PersonalTests.test_budget_unknown_usage_remains_charged_and_high_actual_is_settled` | function | [201](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:201>) |
| `PersonalTests.test_budget_uses_last_call_to_finalize_without_raising_limits` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_personal.py:210>) |

## tests/test_phase_transition.py

离线回归测试；129 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `pathlib`, `personal.context`, `personal.response_guard`, `tempfile`, `threading`, `tools`, `tools.discover`, `tools.execution`, `tools.file_tools`, `tools.meta_tools`, `tools.task_context`, `tools.task_v4_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PhaseTransitionTests` | class | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:26>) |
| `PhaseTransitionTests.setUp` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:27>) |
| `PhaseTransitionTests.turn` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:39>) |
| `PhaseTransitionTests.test_confirmation_accepts_objects_and_normal_imperatives` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:43>) |
| `PhaseTransitionTests.test_questions_quotes_conditions_and_negation_do_not_authorize` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:52>) |
| `PhaseTransitionTests.test_persisted_plan_accepts_original_user_confirmation_and_opens_tools` | function | [67](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:67>) |
| `PhaseTransitionTests.test_discovery_reports_existing_tools_restricted_by_phase` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:77>) |
| `PhaseTransitionTests.test_inventory_uses_request_authorization_and_actual_schema_visibility` | function | [95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:95>) |
| `PhaseTransitionTests.test_tool_inventory_is_not_split_into_archive_pages` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:108>) |
| `PhaseTransitionTests.test_finalization_preserves_actual_stop_code_and_known_restriction` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_phase_transition.py:115>) |

## tests/test_public_access.py

离线回归测试；126 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:1>)。

依赖：`concurrent.futures`, `db`, `io`, `json`, `os`, `pathlib`, `public_access`, `tempfile`, `tools.meta_tools`, `tools.registry`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PublicAccessTests` | class | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:15>) |
| `PublicAccessTests.setUp` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:16>) |
| `PublicAccessTests.test_admin_apis_closed_for_all_methods` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:30>) |
| `PublicAccessTests.test_origin_and_body_length` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:40>) |
| `PublicAccessTests.test_friends_can_follow_external_links_but_cross_site_api_is_rejected` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:51>) |
| `PublicAccessTests.test_workspace_boundary_traversal_prefix_and_symlink` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:60>) |
| `PublicAccessTests.test_upload_download_and_escape_do_not_touch_secret` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:72>) |
| `PublicAccessTests.test_attachment_paths_and_arbitrary_json_rejected` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:91>) |
| `PublicAccessTests.test_tool_guard_applies_even_without_role_context_and_to_nested_calls` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:97>) |
| `PublicAccessTests.test_daily_allowance_atomic_persistent_and_shared` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:105>) |
| `PublicAccessTests.test_daily_allowance_atomic_persistent_and_shared.reserve` | function | [106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:106>) |
| `PublicAccessTests.test_local_edition_not_restricted` | function | [117](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_public_access.py:117>) |

## tests/test_research.py

离线回归测试；330 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:1>)。

依赖：`json`, `pathlib`, `research.context`, `research.engine`, `research.evidence`, `research.model`, `research.store`, `task.dag`, `tempfile`, `threading`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FixtureModel` | class | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:16>) |
| `FixtureModel.__init__` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:18>) |
| `FixtureModel.charge` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:22>) |
| `FixtureModel.json` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:26>) |
| `FixtureModel.complete` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:33>) |
| `StoreFixture` | class | [56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:56>) |
| `StoreFixture.setUp` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:57>) |
| `StoreFixture.task` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:65>) |
| `StoreFixture.engine` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:68>) |
| `SourceTests` | class | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:73>) |
| `SourceTests.test_identical_content_does_not_invalidate` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:74>) |
| `SourceTests.test_update_invalidates_tree_and_preserves_snapshot` | function | [80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:80>) |
| `SourceTests.test_deleted_source_cannot_be_read_as_current` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:92>) |
| `SourceTests.test_summary_baseline_can_cite_visible_extracts` | function | [101](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:101>) |
| `SourceTests.test_tool_outputs_are_scoped_to_task_and_survive_reopen` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:107>) |
| `SourceTests.test_finish_cannot_clear_a_concurrent_source_update` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:114>) |
| `SourceTests.test_failed_resume_keeps_old_report_stale` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:121>) |
| `SourceTests.test_recovery_requires_explicit_resume` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:128>) |
| `EvidenceTests` | class | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:135>) |
| `EvidenceTests.test_whitespace_normalization_maps_to_exact_original` | function | [136](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:136>) |
| `EvidenceTests.test_fabricated_quote_cannot_be_upgraded_by_model` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:141>) |
| `EvidenceTests.test_unselected_source_is_rejected` | function | [150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:150>) |
| `EvidenceTests.test_stale_evidence_is_rejected` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:157>) |
| `EngineTests` | class | [165](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:165>) |
| `EngineTests.test_interrupted_partial_plan_is_rebuilt` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:166>) |
| `EngineTests.test_invalid_evidence_triggers_bounded_rework` | function | [175](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:175>) |
| `EngineTests.test_invalid_evidence_triggers_bounded_rework.complete` | function | [179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:179>) |
| `EngineTests.test_real_dag_tool_loop_review_and_checkpoint` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:193>) |
| `EngineTests.test_failure_is_not_fake_completion_and_can_resume` | function | [207](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:207>) |
| `EngineTests.test_cancellation_does_not_commit_a_node` | function | [214](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:214>) |
| `EngineTests.test_budget_stops_without_fake_answer` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:221>) |
| `EngineTests.test_source_change_resets_only_affected_branch` | function | [228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:228>) |
| `EngineTests.test_initial_context_dependencies_are_tracked_even_without_citation` | function | [246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:246>) |
| `ContextTests` | class | [253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:253>) |
| `ContextTests.messages` | function | [254](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:254>) |
| `ContextTests.assert_protocol` | function | [263](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:263>) |
| `ContextTests.test_offload_can_restore_exact_result_after_restart` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:277>) |
| `ContextTests.test_summary_preserves_task_and_complete_tool_pairs` | function | [288](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:288>) |
| `BudgetTests` | class | [299](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:299>) |
| `BudgetTests.test_cancel_and_call_limit` | function | [300](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:300>) |
| `BudgetTests.test_token_reservation_leaves_room_for_response` | function | [309](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:309>) |
| `DagTests` | class | [316](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:316>) |
| `DagTests.test_missing_and_cross_task_dependencies_are_blocked` | function | [317](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research.py:317>) |

## tests/test_research_api.py

离线回归测试；215 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:1>)。

依赖：`concurrent.futures`, `io`, `json`, `pathlib`, `research.api`, `research.engine`, `research.model`, `research.store`, `sys`, `tempfile`, `threading`, `types`, `unittest`, `unittest.mock`, `urllib.error`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ApiTests` | class | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:18>) |
| `ApiTests.setUp` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:19>) |
| `ApiTests.invoke` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:33>) |
| `ApiTests.test_cross_origin_mutation_rejected` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:38>) |
| `ApiTests.test_import_memory_source_and_output_roundtrip` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:43>) |
| `ApiTests.test_configuration_status_does_not_disclose_secret` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:53>) |
| `ApiTests.test_invalid_budget_does_not_partially_save_model` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:62>) |
| `ApiTests.test_settings_validate_save_and_reload_without_echoing_key` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:71>) |
| `ApiTests.test_write_failure_rolls_back_config_and_preserves_cache` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:88>) |
| `ApiTests.test_write_failure_rolls_back_config_and_preserves_cache.fail_settings` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:96>) |
| `QueueTests` | class | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:108>) |
| `QueueTests.test_failure_before_engine_loop_has_terminal_status` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:109>) |
| `QueueTests.test_cancelled_queue_does_not_start_model_work` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:122>) |
| `QueueTests.test_cancel_during_completion_cannot_revert_terminal_state` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:144>) |
| `QueueTests.test_cancel_during_completion_cannot_revert_terminal_state.complete` | function | [152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:152>) |
| `QueueTests.test_duplicate_resume_and_queue_limit` | function | [168](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:168>) |
| `ModelTransportTests` | class | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:187>) |
| `ModelTransportTests.setUp` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:188>) |
| `ModelTransportTests.test_transient_retry_consumes_shared_budget` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:193>) |
| `ModelTransportTests.test_authentication_error_is_not_retried_or_echoed` | function | [203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_research_api.py:203>) |

## tests/test_review_protocol.py

离线回归测试；89 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:1>)。

依赖：`docx`, `hashlib`, `intelligence.evidence_review`, `intelligence.review_client`, `json`, `pathlib`, `scripts.eval_live_matrix`, `tempfile`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ReviewProtocolTests` | class | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:14>) |
| `ReviewProtocolTests.setUp` | function | [15](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:15>) |
| `ReviewProtocolTests.answer` | function | [20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:20>) |
| `ReviewProtocolTests.test_protocol_error_repairs_critic_without_mutating_document` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:25>) |
| `ReviewProtocolTests.test_protocol_error_repairs_critic_without_mutating_document.answer` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:27>) |
| `ReviewProtocolTests.test_repeated_bad_verdict_is_bounded_and_never_content_failure` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:35>) |
| `ReviewProtocolTests.test_protocol_retry_deferral_does_not_spend_a_provider_attempt` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:42>) |
| `ReviewProtocolTests.test_protocol_retry_deferral_does_not_spend_a_provider_attempt.answer` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:44>) |
| `ReviewProtocolTests.test_inline_numbering_is_accepted_by_independent_evaluator` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:55>) |
| `ReviewProtocolTests.test_common_numbering_layouts_and_counterexamples` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:62>) |
| `ReviewProtocolTests.test_evaluation_keeps_unknown_usage_out_of_measured_totals` | function | [79](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_review_protocol.py:79>) |

## tests/test_shell_contract.py

离线回归测试；60 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:1>)。

依赖：`json`, `os`, `pathlib`, `sys`, `tempfile`, `tools`, `tools.bash`, `tools.check_python`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ShellContractTests` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:12>) |
| `ShellContractTests.test_python_tool_uses_app_environment_for_office_files` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:13>) |
| `ShellContractTests.test_shell_python_uses_app_environment` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:32>) |
| `ShellContractTests.test_null_redirection_does_not_count_as_writing_a_device` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:37>) |
| `ShellContractTests.test_multiline_python_is_rejected_before_a_process_can_falsely_succeed` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:43>) |
| `ShellContractTests.test_single_line_command_still_returns_output` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_shell_contract.py:53>) |

## tests/test_source_workflow.py

离线回归测试；262 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:1>)。

依赖：`concurrent.futures`, `copy`, `http.server`, `intelligence.document_edit`, `intelligence.evidence_review`, `intelligence.runtime`, `intelligence.source_ledger`, `json`, `os`, `pathlib`, `personal.context`, `research.store`, `tempfile`, `tests.test_task_quality`, `threading`, `time`, `tools`, `tools.registry`, `tools.research_tools`, `unittest`, `unittest.mock`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SourceWorkflowTests` | class | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:17>) |
| `SourceWorkflowTests.test_newly_located_evidence_invalidates_review_but_repeated_reads_reuse_it` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:18>) |
| `SourceWorkflowTests.test_newly_located_evidence_invalidates_review_but_repeated_reads_reuse_it.answer` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:30>) |
| `SourceWorkflowTests.test_review_reuses_english_evidence_focused_by_chinese_writer` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:49>) |
| `SourceWorkflowTests.test_source_version_lookup_outage_never_turns_stale_cached_success_into_pass` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:58>) |
| `SourceWorkflowTests.test_title_only_edits_compare_actual_body_and_do_not_ask_critic_to_guess` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:71>) |
| `SourceWorkflowTests.test_title_edit_uses_the_named_original_instead_of_a_newer_unrelated_file` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:87>) |
| `SourceWorkflowTests.test_source_tools_are_in_the_real_always_on_and_discovery_manifests` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:103>) |
| `SourceWorkflowTests.test_targeted_evidence_read_is_bound_to_current_turn` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:112>) |
| `SourceWorkflowTests.test_redirect_provenance_and_text_beyond_old_8000_limit_survive` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:126>) |
| `SourceWorkflowTests.test_redirect_to_search_is_not_an_article` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:138>) |
| `SourceWorkflowTests.test_source_library_original_is_readable_but_summary_and_stale_are_not` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:144>) |
| `SourceWorkflowTests.test_archived_article_preserves_relevant_excerpt_and_full_restore` | function | [164](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:164>) |
| `SourceWorkflowTests.test_search_failures_are_shared_by_concurrent_callers` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:174>) |
| `SourceWorkflowTests.test_search_failures_are_shared_by_concurrent_callers.work` | function | [177](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:177>) |
| `SourceWorkflowTests.test_different_queries_do_not_repeat_known_challenge_until_cooldown_expires` | function | [190](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:190>) |
| `SourceWorkflowTests.test_optional_api_failure_falls_back_and_configuration_scopes_cache` | function | [203](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:203>) |
| `SourceWorkflowTests.test_generic_navigation_links_cannot_be_parsed_as_search_results` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:216>) |
| `SourceWorkflowTests.test_search_uses_remaining_deadline_for_last_provider` | function | [223](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:223>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials` | function | [231](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:231>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler` | class | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:235>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.log_message` | function | [236](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:236>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.respond` | function | [237](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:237>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.do_GET` | function | [240](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:240>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.do_POST` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_source_workflow.py:243>) |

## tests/test_task_completion.py

离线回归测试；87 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:1>)。

依赖：`json`, `pathlib`, `task.dag`, `task.executor`, `tempfile`, `tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TaskCompletionTests` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:12>) |
| `TaskCompletionTests.setUp` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:13>) |
| `TaskCompletionTests.set_leaf_done` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:22>) |
| `TaskCompletionTests.test_finish_aggregates_root_and_snapshot_and_is_idempotent` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:27>) |
| `TaskCompletionTests.test_pending_or_failed_leaf_cannot_mark_task_finished` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:36>) |
| `TaskCompletionTests.test_snapshot_failure_rolls_back_all_state_changes` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:47>) |
| `TaskCompletionTests.test_legacy_done_task_with_pending_root_is_reconciled_without_reflection` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:55>) |
| `TaskCompletionTests.test_repeated_finish_refreshes_legacy_file_without_repeating_reflection` | function | [62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_completion.py:62>) |

## tests/test_task_quality.py

离线回归测试；505 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:1>)。

依赖：`copy`, `intelligence.config`, `intelligence.contracts`, `intelligence.delivery_feedback`, `intelligence.evidence_review`, `intelligence.requirements`, `intelligence.review_client`, `intelligence.runtime`, `intelligence.search_quality`, `json`, `llm`, `pathlib`, `personal.budget`, `personal.context`, `tempfile`, `threading`, `tools.intelligence_tools`, `tools.registry`, `tools.web_search`, `unittest`, `unittest.mock`, `xml.sax.saxutils`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `docx` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:19>) |
| `review_answer` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:25>) |
| `TaskQualityTests` | class | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:33>) |
| `TaskQualityTests.setUp` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:34>) |
| `TaskQualityTests.turn` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:39>) |
| `TaskQualityTests.test_explicit_requirements_checked_even_without_declare` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:42>) |
| `TaskQualityTests.test_upper_bound_does_not_invent_minimum_and_checks_title` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:51>) |
| `TaskQualityTests.test_missing_requested_word_file_never_passes_as_markdown_or_empty` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:59>) |
| `TaskQualityTests.test_consumed_user_change_updates_bounds_without_model_weakening` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:71>) |
| `TaskQualityTests.test_ambiguous_and_multiple_documents_never_get_arbitrary_bounds` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:83>) |
| `TaskQualityTests.test_homework_wording_activates_requirements_and_document_action` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:92>) |
| `TaskQualityTests.test_actual_document_cannot_bypass_review_when_intent_classifier_misses` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:109>) |
| `TaskQualityTests.test_actual_document_binds_explicit_constraints_after_intent_miss` | function | [123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:123>) |
| `TaskQualityTests.test_no_progress_blocks_more_network_searches_without_counting_as_provider_failure` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:131>) |
| `TaskQualityTests.test_only_verified_document_skips_more_reasoning` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:144>) |
| `TaskQualityTests.test_writing_cannot_evade_search_stop_by_fetching_index_or_repeating_failed_urls` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:156>) |
| `TaskQualityTests.test_exhausted_semantic_reviews_do_not_request_an_unverifiable_extra_rewrite` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:172>) |
| `TaskQualityTests.test_unsourced_draft_is_retained_but_cannot_be_declared_a_completed_report` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:185>) |
| `TaskQualityTests.test_document_tool_scope_keeps_writing_and_discovery_without_changing_other_chats` | function | [196](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:196>) |
| `TaskQualityTests.test_repeated_urls_are_not_new_progress` | function | [208](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:208>) |
| `TaskQualityTests.test_irrelevant_encyclopedia_falls_back_to_next_engine` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:216>) |
| `TaskQualityTests.test_sogou_preserves_article_links_after_other_engines_return_irrelevant_rows` | function | [226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:226>) |
| `TaskQualityTests.test_quality_decision_is_bounded_and_uses_current_result` | function | [238](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:238>) |
| `TaskQualityTests.test_budget_calibration_preserves_reserve_and_last_call` | function | [248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:248>) |
| `TaskQualityTests.test_reviewer_reserves_the_actual_generation_input` | function | [258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:258>) |
| `TaskQualityTests.test_last_review_needs_only_delivery_reserve_after_repair` | function | [270](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:270>) |
| `TaskQualityTests.test_last_review_needs_only_delivery_reserve_after_repair.stream` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:275>) |
| `TaskQualityTests.test_deterministic_title_failure_keeps_review_for_repaired_document` | function | [282](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:282>) |
| `TaskQualityTests.test_contract_error_points_to_evidence_and_preserves_real_quote` | function | [297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:297>) |
| `TaskQualityTests.test_archived_delivery_keeps_factual_errors_and_restores_exact_report` | function | [312](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:312>) |
| `TaskQualityTests.test_delivery_schema_matches_title_and_gives_nested_argument_example` | function | [329](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:329>) |
| `EvidenceTests` | class | [340](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:340>) |
| `EvidenceTests.setUp` | function | [341](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:341>) |
| `EvidenceTests.client` | function | [348](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:348>) |
| `EvidenceTests.test_wrong_metric_scope_cannot_pass_just_because_verdict_says_supported` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:353>) |
| `EvidenceTests.test_missing_scope_check_and_truthy_string_are_not_success` | function | [360](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:360>) |
| `EvidenceTests.test_exact_source_reference_and_file_changes_invalidate_review` | function | [366](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:366>) |
| `EvidenceTests.test_source_updates_invalidate_cached_review_but_identical_refetch_does_not` | function | [375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:375>) |
| `EvidenceTests.test_all_statements_and_task_coverage_are_required` | function | [383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:383>) |
| `EvidenceTests.test_all_statements_and_task_coverage_are_required.answer` | function | [388](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:388>) |
| `EvidenceTests.test_deferred_review_never_counts_as_provider_call` | function | [397](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:397>) |
| `EvidenceTests.test_advice_does_not_complete_empirical_tasks_across_subjects` | function | [406](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:406>) |
| `EvidenceTests.test_task_partial_is_independent_of_correct_facts` | function | [421](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:421>) |
| `EvidenceTests.test_task_partial_is_independent_of_correct_facts.answer` | function | [423](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:423>) |
| `EvidenceTests.test_negative_judgments_survive_unknown_descriptive_labels` | function | [434](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:434>) |
| `EvidenceTests.test_negative_judgments_survive_unknown_descriptive_labels.answer` | function | [436](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:436>) |
| `EvidenceTests.test_protocol_failure_reason_survives_readonly_and_exhausted_checks` | function | [444](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:444>) |
| `EvidenceTests.test_explicit_advice_and_hypothesis_can_pass_without_sources` | function | [451](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:451>) |
| `EvidenceTests.test_fact_kind_cannot_be_laundered_as_analysis` | function | [459](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:459>) |
| `EvidenceTests.test_search_pages_and_challenges_never_become_evidence` | function | [465](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:465>) |
| `EvidenceTests.test_verbatim_excerpts_retrieve_late_data_with_bounded_context` | function | [474](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:474>) |
| `EvidenceTests.test_markdown_single_line_breaks_do_not_exhaust_paragraph_limit` | function | [489](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:489>) |
| `EvidenceTests.test_malformed_office_file_cannot_crash_review` | function | [498](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_task_quality.py:498>) |

## tests/test_tool_capabilities.py

离线回归测试；170 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `pathlib`, `personal.context`, `task.attention_focus`, `task.dag`, `task.executor`, `task.planner`, `task.work_memory`, `tempfile`, `threading`, `tools`, `tools.meta_tools`, `tools.task_context`, `tools.task_v4_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ToolCapabilitiesTests` | class | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:29>) |
| `ToolCapabilitiesTests.setUp` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:30>) |
| `ToolCapabilitiesTests.turn` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:39>) |
| `ToolCapabilitiesTests.test_engineering_report_keeps_task_tools_and_plan_does_not_require_future_files` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:42>) |
| `ToolCapabilitiesTests.test_explicit_tool_survives_compact_document_profile` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:52>) |
| `ToolCapabilitiesTests.test_plan_confirmation_reactivates_artifact_checks` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:61>) |
| `ToolCapabilitiesTests.test_manifest_matches_filtered_tools_and_finalization_clears_it` | function | [75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:75>) |
| `ToolCapabilitiesTests.test_named_discovery_and_gateway_reach_hidden_resident_tool` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:83>) |
| `ToolCapabilitiesTests.test_disabled_tool_cannot_be_discovered_or_executed_through_gateway` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:93>) |
| `ToolCapabilitiesTests.test_discovery_is_bounded_but_successful_actions_reset_the_phase` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:102>) |
| `ToolCapabilitiesTests.test_schema_is_not_archived_into_partial_json_pages` | function | [122](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:122>) |
| `ToolCapabilitiesTests.test_invalid_discovery_arguments_cannot_escape_loop_guard` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:128>) |
| `ToolCapabilitiesTests.test_group_index_is_small_and_thread_context_is_cleared` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:134>) |
| `ToolCapabilitiesTests.test_graph_matches_parallel_dependencies_in_rendering_and_scheduler` | function | [144](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:144>) |
| `ToolCapabilitiesTests.test_invalid_graph_is_rejected_before_creating_task` | function | [158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_tool_capabilities.py:158>) |

## tests/test_turn_outcome.py

离线回归测试；56 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_turn_outcome.py:1>)。

依赖：`pathlib`, `personal.turn_outcome`, `tempfile`, `unittest`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TurnOutcomeTests` | class | [9](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_turn_outcome.py:9>) |
| `TurnOutcomeTests.test_created_and_modified_files_survive_a_budget_stop_with_child_links` | function | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_turn_outcome.py:10>) |
| `TurnOutcomeTests.test_failure_reports_no_file_and_keeps_error_across_bookkeeping` | function | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_turn_outcome.py:29>) |
| `TurnOutcomeTests.test_symlink_targets_and_internal_cache_files_are_not_delivered` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_turn_outcome.py:40>) |

## tests/test_web_sources.py

离线回归测试；44 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_web_sources.py:1>)。

依赖：`intelligence.search_quality`, `intelligence.web_sources`, `tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WebSourceTests` | class | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_web_sources.py:10>) |
| `WebSourceTests.test_challenge_page_stops_backend_retries_and_search_has_explicit_diagnostic` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_web_sources.py:11>) |
| `WebSourceTests.test_backends_share_one_time_allowance` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_web_sources.py:26>) |
| `WebSourceTests.test_same_page_under_new_urls_is_not_new_fetch_progress` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_web_sources.py:35>) |

## tests/test_workspace_evidence.py

离线回归测试；86 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:1>)。

依赖：`intelligence.runtime`, `json`, `pathlib`, `tempfile`, `threading`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WorkspaceEvidenceTests` | class | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:12>) |
| `WorkspaceEvidenceTests.setUp` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:13>) |
| `WorkspaceEvidenceTests.answer` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:28>) |
| `WorkspaceEvidenceTests.test_companion_data_and_execution_evidence_reach_reviewer` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:38>) |
| `WorkspaceEvidenceTests.test_changed_or_missing_input_invalidates_review_and_old_execution` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:49>) |
| `WorkspaceEvidenceTests.test_local_samples_cannot_certify_external_world_facts` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:65>) |
| `WorkspaceEvidenceTests.test_report_and_unlisted_or_outside_files_cannot_become_supporting_sources` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_workspace_evidence.py:76>) |

## tools/__init__.py

模型可调用工具及路由；3 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/__init__.py:1>)。

依赖：`registry`。

## tools/ask_user.py

模型可调用工具及路由；172 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:1>)。

依赖：`registry`, `server`, `task_context`, `threading`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_next_seq` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:30>) |
| `_pending_for` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:37>) |
| `get_pending_question` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:44>) |
| `submit_answer` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:64>) |
| `ask_user` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:104>) |

## tools/audit_guard.py

模型可调用工具及路由；77 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/audit_guard.py:1>)。

依赖：`json`, `pathlib`, `re`, `tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `audit_check` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/audit_guard.py:48>) |

## tools/bash.py

模型可调用工具及路由；394 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:1>)。

依赖：`collections`, `ctypes`, `file_tools`, `functools`, `os`, `queue`, `re`, `registry`, `signal`, `subprocess`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:23>) |
| `set_allow_outside` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:28>) |
| `_get_allow_outside` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:34>) |
| `set_runtime_context` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:40>) |
| `_emit` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:53>) |
| `_check_danger` | function | [97](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:97>) |
| `_windows_codepages` | function | [112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:112>) |
| `_decode_output` | function | [120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:120>) |
| `_stream_reader_pipe` | function | [133](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:133>) |
| `_stream_consumer_thread` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:154>) |
| `bash` | function | [210](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:210>) |
| `bash._kill_tree` | function | [259](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:259>) |

## tools/capabilities.py

模型可调用工具及路由；155 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:1>)。

依赖：`intelligence.runtime`, `personal.policy`, `progress`, `public_access`, `re`, `threading`, `tools.execution`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `tool_name` | function | [12](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:12>) |
| `Capabilities` | class | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:16>) |
| `Capabilities.__init__` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:17>) |
| `Capabilities.lookup` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:27>) |
| `Capabilities.executed` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:38>) |
| `begin` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:54>) |
| `current` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:66>) |
| `clear` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:70>) |
| `authorized_definition` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:74>) |
| `lookup_definition` | function | [87](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:87>) |
| `definition` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:100>) |
| `inventory` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:104>) |
| `filter_tools` | function | [128](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:128>) |
| `sync_manifest` | function | [134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/capabilities.py:134>) |

## tools/check_python.py

模型可调用工具及路由；188 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:1>)。

依赖：`file_tools`, `os`, `re`, `registry`, `shutil`, `subprocess`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_parse_traceback` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:16>) |
| `check_python` | function | [70](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:70>) |
| `run_python` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:135>) |

## tools/code_ast.py

模型可调用工具及路由；299 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:1>)。

依赖：`ast`, `os`, `re`, `tools.file_tools`, `tools.registry`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_lang` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:69>) |
| `_parse_python_ast` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:74>) |
| `_parse_regex` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:114>) |
| `code_ast_parse` | function | [158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:158>) |
| `code_find_defs` | function | [224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:224>) |
| `code_get_symbol` | function | [265](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:265>) |

## tools/crystal_session.py

模型可调用工具及路由；85 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:1>)。

依赖：`threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_session` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:23>) |
| `get_session` | function | [45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:45>) |
| `get_current_slice_id` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:68>) |
| `get_current_path` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:73>) |
| `clear_session` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/crystal_session.py:78>) |

## tools/delegation_tools.py

模型可调用工具及路由；26 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/delegation_tools.py:1>)。

依赖：`personal.delegation`, `tools.personal_tools`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `delegate_task` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/delegation_tools.py:14>) |

## tools/discover.py

模型可调用工具及路由；13 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/discover.py:1>)。

依赖：`capabilities`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `list_tools` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/discover.py:11>) |

## tools/document_tools.py

模型可调用工具及路由；114 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/document_tools.py:1>)。

依赖：`docx`, `docx.enum.text`, `docx.oxml.ns`, `docx.shared`, `hashlib`, `intelligence.verification`, `os`, `pathlib`, `re`, `tempfile`, `tools.file_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `retitle_document` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/document_tools.py:17>) |
| `write_document` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/document_tools.py:63>) |

## tools/domain_book_tools.py

模型可调用工具及路由；495 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:1>)。

依赖：`db`, `json`, `memory.knowledge_pages`, `os`, `registry`, `sys`, `task_context`, `time`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_refs` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:30>) |
| `_load_book` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:38>) |
| `_save_book` | function | [54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:54>) |
| `_active_tid` | function | [92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:92>) |
| `_get_overlay` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:100>) |
| `_set_overlay` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:115>) |
| `resolve_active_pages` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:126>) |
| `get_active_pages_info` | function | [139](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:139>) |
| `book_list_pages` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:159>) |
| `_fmt_knowledge_refs` | function | [185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:185>) |
| `book_read_page` | function | [213](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:213>) |
| `book_turn_to` | function | [233](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:233>) |
| `book_search` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:276>) |
| `book_create_page` | function | [318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:318>) |
| `book_edit_page` | function | [359](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:359>) |
| `book_delete_page` | function | [392](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:392>) |
| `book_link_knowledge` | function | [443](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:443>) |
| `book_unlink_knowledge` | function | [485](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:485>) |

## tools/edit_tool.py

模型可调用工具及路由；586 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:1>)。

依赖：`difflib`, `file_tools`, `os`, `patch`, `re`, `registry`, `threading`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `EditOp` | class | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:22>) |
| `EditOp.__init__` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:27>) |
| `EditResult` | class | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:48>) |
| `EditResult.__init__` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:53>) |
| `_normalize_line` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:66>) |
| `_normalize_for_fuzzy` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:71>) |
| `_strip_comments` | function | [78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:78>) |
| `_compute_similarity` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:91>) |
| `_generate_diff` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:96>) |
| `EditEngine` | class | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:108>) |
| `EditEngine.__init__` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:115>) |
| `EditEngine._read_lines` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:121>) |
| `EditEngine.apply` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:131>) |
| `EditEngine._apply_one` | function | [172](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:172>) |
| `EditEngine._apply_lines` | function | [184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:184>) |
| `EditEngine._apply_regex` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:239>) |
| `EditEngine._apply_fuzzy` | function | [252](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:252>) |
| `EditEngine._apply_patch` | function | [256](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:256>) |
| `EditEngine._find_and_replace` | function | [267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:267>) |
| `EditEngine._fuzzy_search` | function | [293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:293>) |
| `EditEngine._whitespace_agnostic_search` | function | [330](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:330>) |
| `EditEngine._range_search` | function | [346](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:346>) |
| `EditEngine._full_content_search` | function | [361](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:361>) |
| `EditEngine._do_replace` | function | [385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:385>) |
| `EditEngine._apply_unified_diff` | function | [396](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:396>) |
| `EditEngine.write_result` | function | [408](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:408>) |
| `edit_file` | function | [480](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:480>) |
| `edit_preview` | function | [544](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:544>) |

## tools/execution.py

模型可调用工具及路由；89 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:1>)。

依赖：`json`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `InvocationError` | class | [5](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:5>) |
| `InvocationError.__init__` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:6>) |
| `InvocationError.result` | function | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:10>) |
| `resolve_call` | function | [14](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:14>) |
| `result_value` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:43>) |
| `result_failed` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:47>) |
| `planning_block` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:77>) |
| `planning_allowed` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/execution.py:83>) |

## tools/file_search.py

模型可调用工具及路由；116 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_search.py:1>)。

依赖：`file_search`, `file_search.adapters`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_engine` | function | [19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_search.py:19>) |
| `file_search` | function | [74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_search.py:74>) |

## tools/file_tools.py

模型可调用工具及路由；682 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:1>)。

依赖：`db`, `glob`, `hashlib`, `json`, `memory.file_crystal_store`, `os`, `public_access`, `re`, `registry`, `sqlite3`, `sys`, `task_context`, `threading`, `time`, `tools.crystal_session`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:13>) |
| `set_allow_outside` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:18>) |
| `_get_allow_outside` | function | [24](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:24>) |
| `_is_within_dir` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:28>) |
| `_safe_path` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:34>) |
| `_record_file_edit` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:50>) |
| `_boundary_error` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:93>) |
| `_check_boundary` | function | [116](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:116>) |
| `read_file` | function | [174](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:174>) |
| `_try_memory_view` | function | [224](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:224>) |
| `_format_memory_view` | function | [266](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:266>) |
| `_read_slice` | function | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:314>) |
| `_async_build_slices` | function | [338](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:338>) |
| `_async_build_slices._build` | function | [342](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:342>) |
| `_try_set_session_for_path` | function | [353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:353>) |
| `write_file` | function | [402](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:402>) |
| `_collect_scan_files` | function | [475](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:475>) |
| `grep` | function | [524](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:524>) |
| `file_history` | function | [606](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:606>) |
| `file_restore` | function | [652](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:652>) |

## tools/focus_tools.py

模型可调用工具及路由；92 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/focus_tools.py:1>)。

依赖：`context_focus`, `db`, `json`, `registry`, `task_context`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_focus_level` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/focus_tools.py:53>) |

## tools/image_gen_tool.py

模型可调用工具及路由；49 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/image_gen_tool.py:1>)。

依赖：`image_gen`, `os`, `registry`, `sys`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/image_gen_tool.py:11>) |
| `generate_image` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/image_gen_tool.py:40>) |

## tools/important_matters.py

模型可调用工具及路由；177 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:1>)。

依赖：`db`, `json`, `personal.store`, `time`, `tools.mission_overlay`, `tools.registry`, `tools.task_context`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_matters` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:26>) |
| `set_matters` | function | [31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:31>) |
| `_tone_key` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:36>) |
| `get_tone` | function | [46](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:46>) |
| `set_tone` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:59>) |
| `important_matters_add` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:86>) |
| `important_matters_update` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:104>) |
| `important_matters_remove` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:121>) |
| `important_matters_list` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:130>) |
| `interaction_tone_update` | function | [167](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:167>) |

## tools/intelligence_tools.py

模型可调用工具及路由；65 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:1>)。

依赖：`intelligence.contracts`, `intelligence.delivery_feedback`, `intelligence.runtime`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `turn` | function | [6](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:6>) |
| `delivery_check` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:36>) |
| `experience_note` | function | [61](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:61>) |

## tools/matters_event_store.py

模型可调用工具及路由；228 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:1>)。

依赖：`db`, `json`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_now` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:30>) |
| `_next_seq` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:34>) |
| `_load_snapshot` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:39>) |
| `_save_snapshot` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:47>) |
| `_load_events` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:51>) |
| `_save_events` | function | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:60>) |
| `append_event` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:64>) |
| `get_parent_seq` | function | [86](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:86>) |
| `_replay` | function | [109](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:109>) |
| `_migrate_legacy_if_needed` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:149>) |
| `project` | function | [186](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:186>) |
| `history_of` | function | [213](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/matters_event_store.py:213>) |

## tools/memory_tools.py

模型可调用工具及路由；1804 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1>)。

依赖：`datetime`, `db`, `json`, `memory.cmn_retriever`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.msg_vectors`, `memory.reflection_loop`, `os`, `personal.policy`, `re`, `registry`, `server`, `skills_scanner`, `sys`, `task_context`, `time`, `tools.crystal_session`, `traceback`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_memory` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:13>) |
| `remember` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:55>) |
| `remember_knowledge` | function | [119](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:119>) |
| `edit_memory` | function | [189](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:189>) |
| `forget` | function | [221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:221>) |
| `reinforce` | function | [246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:246>) |
| `trace_memory` | function | [275](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:275>) |
| `build_self_narrative` | function | [333](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:333>) |
| `recall_by_topic` | function | [371](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:371>) |
| `expand_compressed` | function | [425](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:425>) |
| `_expand_by_anchor` | function | [459](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:459>) |
| `_expand_by_node` | function | [479](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:479>) |
| `fold_message` | function | [545](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:545>) |
| `_ensure_ct_table` | function | [654](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:654>) |
| `_get_compressions_in_range` | function | [676](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:676>) |
| `_detect_range_conflict` | function | [690](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:690>) |
| `_count_items_in_range` | function | [736](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:736>) |
| `_create_compression_node` | function | [792](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:792>) |
| `_update_child_parents` | function | [817](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:817>) |
| `_build_tree_nav_text` | function | [830](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:830>) |
| `_get_topic_tree_summary` | function | [867](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:867>) |
| `compress_context` | function | [922](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:922>) |
| `compress_context._fmt_ts` | function | [1102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1102>) |
| `_fold_range_msgs` | function | [1232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1232>) |
| `_generate_compress_summary` | function | [1301](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1301>) |
| `_fallback_summary` | function | [1386](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1386>) |
| `list_skill_templates` | function | [1412](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1412>) |
| `create_skill` | function | [1462](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1462>) |
| `reflection_loop` | function | [1503](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1503>) |
| `check_memory_gaps` | function | [1568](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1568>) |
| `crystal_recall` | function | [1608](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1608>) |
| `_format_message_hit` | function | [1753](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1753>) |
| `_format_crystal_mark` | function | [1777](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1777>) |
| `_format_crystal_text` | function | [1796](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1796>) |

## tools/meta_tools.py

模型可调用工具及路由；110 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/meta_tools.py:1>)。

依赖：`capabilities`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `discover_tools` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/meta_tools.py:33>) |
| `execute_advanced_tool` | function | [108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/meta_tools.py:108>) |

## tools/mindmap_tools.py

模型可调用工具及路由；985 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:1>)。

依赖：`datetime`, `db`, `json`, `os`, `registry`, `sys`, `task.dag`, `task_context`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_mm_history_db` | function | [38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:38>) |
| `_mm_history_ensure_schema` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:43>) |
| `_mm_compute_diff` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:68>) |
| `_mm_history_get_current_seq` | function | [100](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:100>) |
| `_mm_history_set_current_seq` | function | [111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:111>) |
| `_mm_history_record` | function | [121](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:121>) |
| `_mm_history_get_snapshot` | function | [156](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:156>) |
| `_mm_history_list` | function | [171](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:171>) |
| `_mm_history_goto` | function | [200](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:200>) |
| `_save_mindmap_raw` | function | [246](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:246>) |
| `_get_active_topic_id` | function | [258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:258>) |
| `_mm_path` | function | [267](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:267>) |
| `_load_mindmap` | function | [272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:272>) |
| `_save_mindmap` | function | [298](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:298>) |
| `_new_id` | function | [309](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:309>) |
| `_node_summary` | function | [313](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:313>) |
| `_find_free_slot` | function | [328](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:328>) |
| `get_mindmap` | function | [375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:375>) |
| `add_mindmap_node` | function | [461](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:461>) |
| `update_mindmap_node` | function | [555](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:555>) |
| `add_mindmap_edge` | function | [606](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:606>) |
| `remove_mindmap_node` | function | [660](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:660>) |
| `remove_mindmap_edge` | function | [710](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:710>) |
| `update_mindmap_edge` | function | [776](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:776>) |
| `link_mindmap_to_dag` | function | [842](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:842>) |
| `mindmap_history` | function | [899](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:899>) |
| `mindmap_undo` | function | [930](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:930>) |
| `mindmap_redo` | function | [966](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:966>) |

## tools/mission_overlay.py

模型可调用工具及路由；534 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:1>)。

依赖：`db`, `json`, `memory.fragment_store`, `memory.relation_store`, `os`, `sys`, `threading`, `time`, `tools`, `tools.task_context`, `traceback`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_now` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:36>) |
| `_norm_content` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:40>) |
| `_new_id` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:44>) |
| `read_matters_raw` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:50>) |
| `_reconcile` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:68>) |
| `write_matters_raw` | function | [102](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:102>) |
| `read_task_raw` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:107>) |
| `write_task_raw` | function | [126](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:126>) |
| `get_active_tid` | function | [131](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:131>) |
| `set_suspended` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:141>) |
| `is_suspended` | function | [149](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:149>) |
| `combined_entries` | function | [160](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:160>) |
| `get_matters` | function | [183](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:183>) |
| `get_global_contents` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:188>) |
| `set_matters` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:193>) |
| `_record_lineage` | function | [219](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:219>) |
| `add_pending` | function | [249](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:249>) |
| `get_pending` | function | [289](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:289>) |
| `_save_pending` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:302>) |
| `clear_pending` | function | [310](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:310>) |
| `merge_pending_on_finish` | function | [318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:318>) |
| `merge_pending_on_finish._fmt_reason` | function | [328](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:328>) |
| `merge_orphans_on_startup` | function | [374](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:374>) |
| `add_matter` | function | [406](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:406>) |
| `_resolve_target` | function | [446](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:446>) |
| `update_matter` | function | [462](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:462>) |
| `remove_matter` | function | [506](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mission_overlay.py:506>) |

## tools/order_memory_core.py

模型可调用工具及路由；222 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:1>)。

依赖：`contextlib`, `hashlib`, `json`, `numpy`, `os`, `sqlite3`, `threading`, `time`, `unicodedata`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `canonical_id` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:43>) |
| `item_vector` | function | [50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:50>) |
| `OrderMemory` | class | [60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:60>) |
| `OrderMemory.__init__` | function | [63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:63>) |
| `OrderMemory._conn` | function | [82](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:82>) |
| `OrderMemory._init_db` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:93>) |
| `OrderMemory._load` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:103>) |
| `OrderMemory.save` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:113>) |
| `OrderMemory.predict_ok` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:124>) |
| `OrderMemory.observe` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:130>) |
| `OrderMemory._observe` | function | [137](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:137>) |
| `OrderMemory.rank` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:161>) |
| `OrderMemory.compare` | function | [164](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:164>) |
| `OrderMemory._graph` | function | [184](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:184>) |
| `OrderMemory._reachable` | function | [193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:193>) |
| `OrderMemory.weight_norm` | function | [204](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:204>) |
| `OrderMemory.event_stats` | function | [207](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:207>) |
| `get_om` | function | [214](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:214>) |

## tools/order_memory_tools.py

模型可调用工具及路由；99 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:1>)。

依赖：`os`, `sys`, `tools.order_memory_core`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `om_observe` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:41>) |
| `om_compare` | function | [68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:68>) |
| `om_stats` | function | [88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:88>) |

## tools/personal_tools.py

模型可调用工具及路由；74 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:1>)。

依赖：`personal.context`, `personal.memory_decisions`, `personal.store`, `tools.registry`, `tools.task_context`, `unicodedata`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `require_topic` | function | [8](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:8>) |
| `personal_memory` | function | [23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:23>) |
| `project_state` | function | [53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:53>) |
| `restore_tool_result` | function | [73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:73>) |

## tools/perspective.py

模型可调用工具及路由；150 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:1>)。

依赖：`db`, `os`, `sys`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_perspective` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:96>) |
| `set_perspective_mode` | function | [107](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:107>) |
| `vocab` | function | [118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:118>) |
| `set_perspective_tool` | function | [124](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:124>) |
| `get_perspective_tool` | function | [147](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:147>) |

## tools/progress.py

模型可调用工具及路由；69 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:1>)。

依赖：`execution`, `hashlib`, `json`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `stable` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:17>) |
| `digest` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:25>) |
| `Progress` | class | [29](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:29>) |
| `Progress.__init__` | function | [30](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:30>) |
| `Progress.observe` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/progress.py:36>) |

## tools/registry.py

模型可调用工具及路由；432 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:1>)。

依赖：`capabilities`, `execution`, `intelligence.runtime`, `json`, `mcp_client`, `personal.policy`, `public_access`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `register_tool` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:13>) |
| `register_tool.decorator` | function | [22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:22>) |
| `get_tool_defs` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:39>) |
| `get_always_on_tool_defs` | function | [235](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:235>) |
| `get_folded_tool_names` | function | [245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:245>) |
| `get_tool_def_by_name` | function | [253](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:253>) |
| `get_folded_group_defs` | function | [260](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:260>) |
| `_arg_mismatch_hint` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:277>) |
| `execute_tool` | function | [302](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:302>) |
| `_checked_execute` | function | [326](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:326>) |
| `execute_tool_loop` | function | [383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/registry.py:383>) |

## tools/research_tools.py

模型可调用工具及路由；75 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:1>)。

依赖：`intelligence.runtime`, `personal.store`, `research.engine`, `tools.personal_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `search_sources` | function | [10](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:10>) |
| `read_source_evidence` | function | [18](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:18>) |
| `read_evidence` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:26>) |
| `research_task` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:52>) |

## tools/rules_engine_tools.py

模型可调用工具及路由；176 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:1>)。

依赖：`ast`, `json`, `os`, `sys`, `threading`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_load` | function | [25](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:25>) |
| `_save` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:33>) |
| `_validate_condition` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:41>) |
| `rule_list` | function | [57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:57>) |
| `rule_add` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:91>) |
| `rule_update` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:127>) |
| `rule_delete` | function | [166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:166>) |

## tools/search_providers.py

模型可调用工具及路由；71 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/search_providers.py:1>)。

依赖：`hashlib`, `json`, `os`, `pathlib`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `configuration` | function | [11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/search_providers.py:11>) |
| `identity` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/search_providers.py:33>) |
| `search` | function | [37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/search_providers.py:37>) |

## tools/spawn_agent.py

模型可调用工具及路由；228 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:1>)。

依赖：`db`, `json`, `os`, `re`, `registry`, `sys`, `time`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_is_bash_read_only` | function | [47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:47>) |
| `_check_path_in_workspace` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:59>) |
| `_extract_path_from_args` | function | [71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:71>) |
| `spawn_agent` | function | [114](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:114>) |

## tools/task_context.py

模型可调用工具及路由；106 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:1>)。

依赖：`db`, `loop_detector`, `threading`, `tools.capabilities`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_current_topic` | function | [32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:32>) |
| `get_current_topic` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:39>) |
| `clear_current_topic` | function | [58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:58>) |
| `set_current_user_text` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:72>) |
| `get_current_user_text` | function | [77](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:77>) |
| `set_request_id` | function | [81](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:81>) |
| `get_request_id` | function | [85](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:85>) |
| `set_memory_sources` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:89>) |
| `get_memory_sources` | function | [94](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:94>) |
| `clear_if_matches` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:98>) |
| `has_explicit_context` | function | [104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_context.py:104>) |

## tools/task_tools.py

模型可调用工具及路由；657 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:1>)。

依赖：`db`, `file_tools`, `memory.fragment_store`, `os`, `personal.store`, `registry`, `shutil`, `sys`, `task_context`, `time`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `current_topic` | function | [16](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:16>) |
| `name_task` | function | [43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:43>) |
| `list_topics` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:69>) |
| `rename_topic` | function | [127](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:127>) |
| `read_history_before` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:154>) |
| `get_workspace` | function | [192](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:192>) |
| `read_topic_messages` | function | [242](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:242>) |
| `get_first_message` | function | [327](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:327>) |
| `get_topic_tree` | function | [359](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:359>) |
| `get_topic_tree.render_node` | function | [390](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:390>) |
| `continue_task` | function | [414](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:414>) |
| `find_empty_tasks` | function | [437](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:437>) |
| `delete_task` | function | [539](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:539>) |

## tools/task_v4_tools.py

模型可调用工具及路由；1062 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:1>)。

依赖：`json`, `memory.fragment_store`, `os`, `registry`, `research.legacy`, `sys`, `task.attention_focus`, `task.dag`, `task.executor`, `task.planner`, `task.reflection`, `task.thought_chain`, `task.work_memory`, `task_context`, `time`, `tools.mission_overlay`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_memory_store` | function | [26](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:26>) |
| `_get_active_topic_id` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:34>) |
| `_save_dag_if_bound` | function | [42](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:42>) |
| `create_task` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:72>) |
| `get_task_dag` | function | [176](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:176>) |
| `start_node` | function | [234](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:234>) |
| `complete_node` | function | [292](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:292>) |
| `finish_task` | function | [383](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:383>) |
| `ask_question` | function | [458](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:458>) |
| `report_blocker` | function | [496](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:496>) |
| `dynamic_split` | function | [534](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:534>) |
| `insert_dag_node` | function | [588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:588>) |
| `remove_dag_node` | function | [622](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:622>) |
| `update_node_deps` | function | [656](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:656>) |
| `get_execution_trace` | function | [684](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:684>) |
| `rework_subtree` | function | [716](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:716>) |
| `save_task_template` | function | [764](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:764>) |
| `load_task_template` | function | [812](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:812>) |
| `load_task_template._rebuild` | function | [857](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:857>) |
| `run_task` | function | [904](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:904>) |
| `append_thought_step` | function | [998](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:998>) |
| `get_thought_chain` | function | [1039](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:1039>) |

## tools/template_engine.py

模型可调用工具及路由；317 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:1>)。

依赖：`datetime`, `json`, `os`, `re`, `tools.file_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_discover_file_templates` | function | [89](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:89>) |
| `_get_all_templates` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:103>) |
| `_render_template` | function | [110](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:110>) |
| `_render_template._render_for` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:115>) |
| `_render_template._replace_var` | function | [159](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:159>) |
| `list_templates` | function | [179](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:179>) |
| `create_from_template` | function | [232](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:232>) |
| `preview_template` | function | [296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:296>) |

## tools/tool_router.py

模型可调用工具及路由；181 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:1>)。

依赖：`importlib`, `json`, `memory.embedder`, `memory.vec_index`, `os`, `sys`, `threading`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_candidate_tools` | function | [40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:40>) |
| `build_index` | function | [52](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:52>) |
| `_tools_get` | function | [96](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:96>) |
| `retrieve` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:105>) |
| `invalidate` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:142>) |
| `index_stats` | function | [150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/tool_router.py:150>) |

## tools/web_fetch.py

模型可调用工具及路由；141 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:1>)。

依赖：`html`, `httpx`, `intelligence.web_sources`, `re`, `registry`, `requests`, `scrapling.fetchers`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_try_urllib` | function | [17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:17>) |
| `_try_requests` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:39>) |
| `_try_httpx` | function | [51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:51>) |
| `_try_scrapling` | function | [64](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:64>) |
| `_html_to_text` | function | [83](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:83>) |
| `web_fetch` | function | [105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:105>) |

## tools/web_search.py

模型可调用工具及路由；347 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:1>)。

依赖：`base64`, `concurrent.futures`, `copy`, `intelligence.search_quality`, `intelligence.web_sources`, `json`, `re`, `registry`, `threading`, `time`, `urllib.parse`, `urllib.request`, `xml.etree.ElementTree`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_fetch` | function | [27](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:27>) |
| `_clean_text` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:41>) |
| `_is_bing_cdn` | function | [44](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:44>) |
| `_destination` | function | [49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:49>) |
| `_extract_bing` | function | [65](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:65>) |
| `_extract_ddg` | function | [91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:91>) |
| `_extract_ddg_lite` | function | [103](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:103>) |
| `_extract_generic` | function | [115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:115>) |
| `_url_bing` | function | [132](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:132>) |
| `_url_ddg` | function | [135](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:135>) |
| `_url_ddg_lite` | function | [138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:138>) |
| `_extract_rss` | function | [142](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:142>) |
| `_extract_sogou` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:154>) |
| `_search_one` | function | [189](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:189>) |
| `_cooldown` | function | [216](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:216>) |
| `_cache_key` | function | [226](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:226>) |
| `_cache_get` | function | [229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:229>) |
| `_cache_put` | function | [239](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:239>) |
| `_run_single_flight` | function | [245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:245>) |
| `_snap_results` | function | [277](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:277>) |
| `web_search` | function | [296](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:296>) |
| `web_search._run` | function | [314](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:314>) |

## version_manager.py

启动、HTTP、模型和外围基础设施；235 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:1>)。

依赖：`hashlib`, `json`, `os`, `shutil`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_versions_dir` | function | [35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:35>) |
| `_hash_file` | function | [41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:41>) |
| `_load_manifest` | function | [55](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:55>) |
| `_save_manifest` | function | [66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:66>) |
| `compute_state_hash` | function | [76](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:76>) |
| `has_changes` | function | [90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:90>) |
| `archive` | function | [98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:98>) |
| `list_archives` | function | [154](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:154>) |
| `rollback` | function | [188](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:188>) |
| `get_current_info` | function | [225](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/version_manager.py:225>) |

## web_search.py

启动、HTTP、模型和外围基础设施；153 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:1>)。

依赖：`datetime`, `html`, `httpx`, `re`, `sys`, `urllib.parse`, `xml.etree.ElementTree`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_clean` | function | [28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:28>) |
| `_parse_bing_rss` | function | [34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:34>) |
| `_parse_sogou` | function | [59](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:59>) |
| `search` | function | [99](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:99>) |
| `search_text` | function | [130](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/web_search.py:130>) |

## x6_graph_view.js

启动、HTTP、模型和外围基础设施；539 行；[打开文件](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@1` | function | [1](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:1>) |
| `callback@13` | function | [13](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:13>) |
| `callback@33` | function | [33](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:33>) |
| `callback@36` | function | [36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:36>) |
| `callback@39` | function | [39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:39>) |
| `callback@48` | function | [48](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:48>) |
| `callback@69` | function | [69](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:69>) |
| `callback@72` | function | [72](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:72>) |
| `callback@93` | function | [93](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:93>) |
| `callback@113` | function | [113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:113>) |
| `callback@120` | function | [120](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:120>) |
| `callback@141` | function | [141](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:141>) |
| `callback@157` | function | [157](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:157>) |
| `callback@161` | function | [161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:161>) |
| `callback@187` | function | [187](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:187>) |
| `callback@218` | function | [218](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:218>) |
| `callback@243` | function | [243](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:243>) |
| `callback@260` | function | [260](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:260>) |
| `callback@276` | function | [276](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:276>) |
| `callback@297` | function | [297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:297>) |
| `callback@318` | function | [318](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:318>) |
| `callback@339` | function | [339](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:339>) |
| `callback@354` | function | [354](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:354>) |
| `callback@369` | function | [369](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:369>) |
| `callback@369 / callback@370` | function | [370](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:370>) |
| `callback@374` | function | [374](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:374>) |
| `callback@374 / callback@375` | function | [375](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:375>) |
| `callback@379` | function | [379](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:379>) |
| `callback@379 / callback@385` | function | [385](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:385>) |
| `callback@389` | function | [389](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:389>) |
| `callback@401` | function | [401](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:401>) |
| `callback@407` | function | [407](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:407>) |
| `this.restore` | function | [411](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:411>) |
| `callback@417` | function | [417](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:417>) |
| `snapshoot` | function | [477](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:477>) |
| `snapshoot / callback@479` | function | [479](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:479>) |
| `snapshoot / callback@480` | function | [480](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:480>) |
| `snapshoot / callback@480 / callback@493` | function | [493](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:493>) |
| `callback@498` | function | [498](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/x6_graph_view.js:498>) |
