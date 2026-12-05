# 全量源码与符号索引

本文由 `scripts/build_code_atlas.py` 从当前工作区静态提取。链接定位当前源文件；生成日期不表示这些功能均已运行验收。


[返回导读](README.md) · [可搜索源码地图](atlas.html)

## api_logger.py

启动、HTTP、模型和外围基础设施；190 行；[打开文件](<../../api_logger.py#L1>)。

依赖：`json`, `os`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [17](<../../api_logger.py#L17>) |
| `set_enabled` | function | [33](<../../api_logger.py#L33>) |
| `ApiLogger` | class | [39](<../../api_logger.py#L39>) |
| `ApiLogger.__init__` | function | [42](<../../api_logger.py#L42>) |
| `ApiLogger._conn` | function | [49](<../../api_logger.py#L49>) |
| `ApiLogger._ensure_schema` | function | [57](<../../api_logger.py#L57>) |
| `ApiLogger.save_request` | function | [82](<../../api_logger.py#L82>) |
| `ApiLogger.save_response` | function | [103](<../../api_logger.py#L103>) |
| `ApiLogger.fetch_logs` | function | [124](<../../api_logger.py#L124>) |
| `ApiLogger.count_logs` | function | [154](<../../api_logger.py#L154>) |
| `get_logger` | function | [174](<../../api_logger.py#L174>) |
| `save_raw_request` | function | [181](<../../api_logger.py#L181>) |
| `save_raw_response` | function | [186](<../../api_logger.py#L186>) |

## app.py

启动、HTTP、模型和外围基础设施；53 行；[打开文件](<../../app.py#L1>)。

依赖：`json`, `os`, `pathlib`, `research.engine`, `server`, `shutil`, `sys`, `threading`, `urllib.request`, `webbrowser`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<../../app.py#L12>) |

## attention_metrics.py

启动、HTTP、模型和外围基础设施；315 行；[打开文件](<../../attention_metrics.py#L1>)。

依赖：`json`, `math`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_live_usage` | function | [34](<../../attention_metrics.py#L34>) |
| `invalidate_cache` | function | [41](<../../attention_metrics.py#L41>) |
| `_est_tokens` | function | [54](<../../attention_metrics.py#L54>) |
| `_get_token_limit` | function | [68](<../../attention_metrics.py#L68>) |
| `m1_from_peak` | function | [82](<../../attention_metrics.py#L82>) |
| `m1_work_memory_pct` | function | [95](<../../attention_metrics.py#L95>) |
| `m2_context_growth` | function | [128](<../../attention_metrics.py#L128>) |
| `m3_memory_stock` | function | [157](<../../attention_metrics.py#L157>) |
| `m4_task_discipline` | function | [172](<../../attention_metrics.py#L172>) |
| `m5_book_usage` | function | [235](<../../attention_metrics.py#L235>) |
| `composite` | function | [252](<../../attention_metrics.py#L252>) |
| `compute_all` | function | [295](<../../attention_metrics.py#L295>) |

## config.py

启动、HTTP、模型和外围基础设施；64 行；[打开文件](<../../config.py#L1>)。

依赖：`os`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_env` | function | [12](<../../config.py#L12>) |

## config_files.py

启动、HTTP、模型和外围基础设施；49 行；[打开文件](<../../config_files.py#L1>)。

依赖：`json`, `os`, `pathlib`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_stage` | function | [12](<../../config_files.py#L12>) |
| `save_json_files` | function | [26](<../../config_files.py#L26>) |

## context_focus.py

启动、HTTP、模型和外围基础设施；108 行；[打开文件](<../../context_focus.py#L1>)。

依赖：`json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `extract_title` | function | [37](<../../context_focus.py#L37>) |
| `apply_focus_filter` | function | [42](<../../context_focus.py#L42>) |
| `pressure_focus_level` | function | [61](<../../context_focus.py#L61>) |
| `read_focus_state` | function | [74](<../../context_focus.py#L74>) |
| `read_focus_state.integer` | function | [75](<../../context_focus.py#L75>) |
| `consume_focus_round` | function | [100](<../../context_focus.py#L100>) |

## crypto_utils.py

启动、HTTP、模型和外围基础设施；55 行；[打开文件](<../../crypto_utils.py#L1>)。

依赖：`base64`, `cryptography.hazmat.primitives.ciphers.aead`, `json`, `os`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `init` | function | [11](<../../crypto_utils.py#L11>) |
| `set_key_b64` | function | [22](<../../crypto_utils.py#L22>) |
| `get_key_b64` | function | [33](<../../crypto_utils.py#L33>) |
| `encrypt` | function | [38](<../../crypto_utils.py#L38>) |
| `decrypt` | function | [48](<../../crypto_utils.py#L48>) |

## custom_providers.py

启动、HTTP、模型和外围基础设施；130 行；[打开文件](<../../custom_providers.py#L1>)。

依赖：`json`, `pathlib`, `threading`, `urllib.error`, `urllib.parse`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_all` | function | [15](<../../custom_providers.py#L15>) |
| `get` | function | [23](<../../custom_providers.py#L23>) |
| `runtime_config` | function | [27](<../../custom_providers.py#L27>) |
| `public_list` | function | [37](<../../custom_providers.py#L37>) |
| `_save` | function | [47](<../../custom_providers.py#L47>) |
| `upsert` | function | [54](<../../custom_providers.py#L54>) |
| `remove` | function | [83](<../../custom_providers.py#L83>) |
| `probe` | function | [91](<../../custom_providers.py#L91>) |
| `query_balance` | function | [111](<../../custom_providers.py#L111>) |

## db.py

启动、HTTP、模型和外围基础设施；743 行；[打开文件](<../../db.py#L1>)。

依赖：`datetime`, `json`, `memory.msg_vectors`, `os`, `random`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `Database` | class | [139](<../../db.py#L139>) |
| `Database.__init__` | function | [140](<../../db.py#L140>) |
| `Database.conn` | function | [166](<../../db.py#L166>) |
| `Database.close_thread` | function | [170](<../../db.py#L170>) |
| `Database._get_conn` | function | [177](<../../db.py#L177>) |
| `Database._retry` | function | [195](<../../db.py#L195>) |
| `Database._execute` | function | [219](<../../db.py#L219>) |
| `Database._executemany` | function | [223](<../../db.py#L223>) |
| `Database._commit` | function | [227](<../../db.py#L227>) |
| `Database._fetchall` | function | [231](<../../db.py#L231>) |
| `Database._fetchall._do` | function | [233](<../../db.py#L233>) |
| `Database._fetchone` | function | [238](<../../db.py#L238>) |
| `Database._fetchone._do` | function | [240](<../../db.py#L240>) |
| `Database._executescript` | function | [245](<../../db.py#L245>) |
| `Database.create_topic` | function | [248](<../../db.py#L248>) |
| `Database.get_topic` | function | [258](<../../db.py#L258>) |
| `Database.list_topics` | function | [262](<../../db.py#L262>) |
| `Database._snippet` | function | [268](<../../db.py#L268>) |
| `Database.search` | function | [280](<../../db.py#L280>) |
| `Database.search._slot` | function | [294](<../../db.py#L294>) |
| `Database.update_topic` | function | [360](<../../db.py#L360>) |
| `Database.rename_topic` | function | [371](<../../db.py#L371>) |
| `Database.add_topic_cost` | function | [380](<../../db.py#L380>) |
| `Database.delete_topic` | function | [388](<../../db.py#L388>) |
| `Database.set_active_topic_id` | function | [412](<../../db.py#L412>) |
| `Database.get_active_topic_id` | function | [416](<../../db.py#L416>) |
| `Database.get_meta` | function | [420](<../../db.py#L420>) |
| `Database.set_meta` | function | [425](<../../db.py#L425>) |
| `Database.list_meta_keys` | function | [430](<../../db.py#L430>) |
| `Database.set_topic_meta` | function | [438](<../../db.py#L438>) |
| `Database.get_topic_meta` | function | [443](<../../db.py#L443>) |
| `Database.add_message` | function | [449](<../../db.py#L449>) |
| `Database.add_system_message` | function | [467](<../../db.py#L467>) |
| `Database.add_system_message._do` | function | [470](<../../db.py#L470>) |
| `Database.mark_message_error` | function | [481](<../../db.py#L481>) |
| `Database.update_message_text` | function | [489](<../../db.py#L489>) |
| `Database.update_message_thinking` | function | [494](<../../db.py#L494>) |
| `Database.add_messages_batch` | function | [499](<../../db.py#L499>) |
| `Database.get_messages` | function | [516](<../../db.py#L516>) |
| `Database.get_thinking_by_ids` | function | [573](<../../db.py#L573>) |
| `Database.message_count` | function | [585](<../../db.py#L585>) |
| `Database.set_working_state` | function | [589](<../../db.py#L589>) |
| `Database.get_working_state` | function | [595](<../../db.py#L595>) |
| `Database.clear_working_state` | function | [605](<../../db.py#L605>) |
| `Database.migrate_from_json` | function | [613](<../../db.py#L613>) |
| `Database._sync_session_to_db` | function | [660](<../../db.py#L660>) |
| `Database._read_session_file` | function | [682](<../../db.py#L682>) |
| `get_db` | function | [733](<../../db.py#L733>) |

## deploy/deploy.py

启动、HTTP、模型和外围基础设施；97 行；[打开文件](<../../deploy/deploy.py#L1>)。

依赖：`argparse`, `datetime`, `ipaddress`, `json`, `paramiko`, `pathlib`, `re`, `shlex`, `sys`, `tarfile`, `tempfile`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [25](<../../deploy/deploy.py#L25>) |

## desktop.py

启动、HTTP、模型和外围基础设施；502 行；[打开文件](<../../desktop.py#L1>)。

依赖：`System`, `System.Drawing`, `System.Windows.Forms`, `clr`, `ctypes`, `os`, `subprocess`, `sys`, `threading`, `time`, `tkinter`, `traceback`, `urllib.request`, `webbrowser`, `webview`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_is_web_url` | function | [30](<../../desktop.py#L30>) |
| `_clear_pip_window` | function | [36](<../../desktop.py#L36>) |
| `_splash_thread` | function | [43](<../../desktop.py#L43>) |
| `_splash_thread.close` | function | [98](<../../desktop.py#L98>) |
| `_splash_thread.tick` | function | [108](<../../desktop.py#L108>) |
| `_splash_log` | function | [134](<../../desktop.py#L134>) |
| `start_splash` | function | [143](<../../desktop.py#L143>) |
| `_set_window_icon` | function | [147](<../../desktop.py#L147>) |
| `_set_window_icon.enum_cb` | function | [163](<../../desktop.py#L163>) |
| `_set_maximized_bounds` | function | [200](<../../desktop.py#L200>) |
| `_set_dwm_frame` | function | [235](<../../desktop.py#L235>) |
| `_on_loaded` | function | [269](<../../desktop.py#L269>) |
| `_do_native_drag` | function | [278](<../../desktop.py#L278>) |
| `WinApi` | class | [287](<../../desktop.py#L287>) |
| `WinApi.minimize` | function | [290](<../../desktop.py#L290>) |
| `WinApi.toggle_max` | function | [294](<../../desktop.py#L294>) |
| `WinApi.is_maximized` | function | [306](<../../desktop.py#L306>) |
| `WinApi.close` | function | [310](<../../desktop.py#L310>) |
| `WinApi.set_frame_color` | function | [314](<../../desktop.py#L314>) |
| `WinApi.open_external` | function | [322](<../../desktop.py#L322>) |
| `WinApi.open_pip` | function | [336](<../../desktop.py#L336>) |
| `WinApi.start_drag` | function | [382](<../../desktop.py#L382>) |
| `server_alive` | function | [404](<../../desktop.py#L404>) |
| `_server_cmd` | function | [412](<../../desktop.py#L412>) |
| `main` | function | [424](<../../desktop.py#L424>) |

## file_delivery.py

启动、HTTP、模型和外围基础设施；33 行；[打开文件](<../../file_delivery.py#L1>)。

依赖：`mimetypes`, `pathlib`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `file_headers` | function | [20](<../../file_delivery.py#L20>) |

## file_search/__init__.py

本机文件检索与平台适配；16 行；[打开文件](<../../file_search/__init__.py#L1>)。

依赖：`core`。

## file_search/adapters/__init__.py

本机文件检索与平台适配；5 行；[打开文件](<../../file_search/adapters/__init__.py#L1>)。

依赖：`everything`, `native`。

## file_search/adapters/everything.py

本机文件检索与平台适配；152 行；[打开文件](<../../file_search/adapters/everything.py#L1>)。

依赖：`__future__`, `core`, `os`, `pathlib`, `re`, `subprocess`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `EverythingEngine` | class | [20](<../../file_search/adapters/everything.py#L20>) |
| `EverythingEngine.__init__` | function | [25](<../../file_search/adapters/everything.py#L25>) |
| `EverythingEngine._find_es` | function | [33](<../../file_search/adapters/everything.py#L33>) |
| `EverythingEngine._run_es` | function | [55](<../../file_search/adapters/everything.py#L55>) |
| `EverythingEngine._parse_output` | function | [70](<../../file_search/adapters/everything.py#L70>) |
| `EverythingEngine.search` | function | [96](<../../file_search/adapters/everything.py#L96>) |
| `EverythingEngine.count` | function | [125](<../../file_search/adapters/everything.py#L125>) |
| `EverythingEngine.is_available` | function | [139](<../../file_search/adapters/everything.py#L139>) |

## file_search/adapters/native.py

本机文件检索与平台适配；193 行；[打开文件](<../../file_search/adapters/native.py#L1>)。

依赖：`__future__`, `core`, `fnmatch`, `os`, `pathlib`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `NativeEngine` | class | [18](<../../file_search/adapters/native.py#L18>) |
| `NativeEngine.__init__` | function | [28](<../../file_search/adapters/native.py#L28>) |
| `NativeEngine._scan` | function | [38](<../../file_search/adapters/native.py#L38>) |
| `NativeEngine._scan._should_skip` | function | [54](<../../file_search/adapters/native.py#L54>) |
| `NativeEngine._load_or_scan` | function | [105](<../../file_search/adapters/native.py#L105>) |
| `NativeEngine.search` | function | [115](<../../file_search/adapters/native.py#L115>) |
| `NativeEngine._resolve_roots` | function | [155](<../../file_search/adapters/native.py#L155>) |
| `NativeEngine.count` | function | [179](<../../file_search/adapters/native.py#L179>) |

## file_search/core.py

本机文件检索与平台适配；178 行；[打开文件](<../../file_search/core.py#L1>)。

依赖：`__future__`, `abc`, `dataclasses`, `json`, `os`, `pathlib`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SearchResult` | class | [17](<../../file_search/core.py#L17>) |
| `SearchResult.__str__` | function | [26](<../../file_search/core.py#L26>) |
| `SearchEngine` | class | [32](<../../file_search/core.py#L32>) |
| `SearchEngine.search` | function | [38](<../../file_search/core.py#L38>) |
| `SearchEngine.count` | function | [57](<../../file_search/core.py#L57>) |
| `FileCache` | class | [64](<../../file_search/core.py#L64>) |
| `FileCache.__init__` | function | [78](<../../file_search/core.py#L78>) |
| `FileCache._key` | function | [85](<../../file_search/core.py#L85>) |
| `FileCache.get` | function | [90](<../../file_search/core.py#L90>) |
| `FileCache.set` | function | [105](<../../file_search/core.py#L105>) |
| `FileCache.clear` | function | [112](<../../file_search/core.py#L112>) |
| `FileCache.cache_dir` | function | [124](<../../file_search/core.py#L124>) |
| `register_engine` | function | [133](<../../file_search/core.py#L133>) |
| `get_search_engine` | function | [138](<../../file_search/core.py#L138>) |
| `search` | function | [162](<../../file_search/core.py#L162>) |

## guardian.py

启动、HTTP、模型和外围基础设施；595 行；[打开文件](<../../guardian.py#L1>)。

依赖：`ctypes`, `http.server`, `json`, `multiprocessing`, `os`, `rpc_server`, `signal`, `socket`, `sqlite3`, `state_manager`, `subprocess`, `sys`, `threading`, `time`, `traceback`, `urllib.request`, `version_manager`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_log_write` | function | [55](<../../guardian.py#L55>) |
| `_read_port_setting` | function | [73](<../../guardian.py#L73>) |
| `get_local_ip` | function | [89](<../../guardian.py#L89>) |
| `check_health` | function | [100](<../../guardian.py#L100>) |
| `GuardianHandler` | class | [113](<../../guardian.py#L113>) |
| `GuardianHandler.log_message` | function | [116](<../../guardian.py#L116>) |
| `GuardianHandler._json` | function | [119](<../../guardian.py#L119>) |
| `GuardianHandler._serve_html` | function | [128](<../../guardian.py#L128>) |
| `GuardianHandler.do_OPTIONS` | function | [142](<../../guardian.py#L142>) |
| `GuardianHandler.do_GET` | function | [149](<../../guardian.py#L149>) |
| `GuardianHandler._do_GET` | function | [157](<../../guardian.py#L157>) |
| `GuardianHandler.do_POST` | function | [203](<../../guardian.py#L203>) |
| `GuardianHandler._do_POST` | function | [211](<../../guardian.py#L211>) |
| `GuardianHandler._do_POST.do_rollback` | function | [226](<../../guardian.py#L226>) |
| `Guardian` | class | [260](<../../guardian.py#L260>) |
| `Guardian.__init__` | function | [261](<../../guardian.py#L261>) |
| `Guardian.active_slot` | function | [295](<../../guardian.py#L295>) |
| `Guardian.active_script` | function | [299](<../../guardian.py#L299>) |
| `Guardian.active_dir` | function | [303](<../../guardian.py#L303>) |
| `Guardian._script_label` | function | [306](<../../guardian.py#L306>) |
| `Guardian._start_slot` | function | [311](<../../guardian.py#L311>) |
| `Guardian._stop_slot` | function | [341](<../../guardian.py#L341>) |
| `Guardian._read_output` | function | [353](<../../guardian.py#L353>) |
| `Guardian.start_active` | function | [364](<../../guardian.py#L364>) |
| `Guardian._cleanup_orphans` | function | [388](<../../guardian.py#L388>) |
| `Guardian.restart_active` | function | [392](<../../guardian.py#L392>) |
| `Guardian.enter_emergency` | function | [416](<../../guardian.py#L416>) |
| `Guardian.exit_emergency` | function | [427](<../../guardian.py#L427>) |
| `Guardian.shutdown` | function | [438](<../../guardian.py#L438>) |
| `Guardian.monitor_loop` | function | [447](<../../guardian.py#L447>) |
| `Guardian._monitor_loop` | function | [456](<../../guardian.py#L456>) |
| `main` | function | [506](<../../guardian.py#L506>) |

## image_gen.py

启动、HTTP、模型和外围基础设施；188 行；[打开文件](<../../image_gen.py#L1>)。

依赖：`PIL`, `colorsys`, `datetime`, `io`, `json`, `math`, `os`, `random`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_match_theme` | function | [40](<../../image_gen.py#L40>) |
| `generate` | function | [48](<../../image_gen.py#L48>) |
| `generate_from_json` | function | [176](<../../image_gen.py#L176>) |

## intelligence/__init__.py

智能决策、模型路由、交付验收与经验优化；1 行；[打开文件](<../../intelligence/__init__.py#L1>)。

## intelligence/api.py

智能决策、模型路由、交付验收与经验优化；73 行；[打开文件](<../../intelligence/api.py#L1>)。

依赖：`intelligence`, `intelligence.runtime`, `json`, `personal.store`, `public_access`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `handle` | function | [9](<../../intelligence/api.py#L9>) |

## intelligence/config.py

智能决策、模型路由、交付验收与经验优化；147 行；[打开文件](<../../intelligence/config.py#L1>)。

依赖：`copy`, `json`, `math`, `os`, `pathlib`, `re`, `tempfile`, `threading`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `slot` | function | [16](<../../intelligence/config.py#L16>) |
| `number` | function | [34](<../../intelligence/config.py#L34>) |
| `validate` | function | [40](<../../intelligence/config.py#L40>) |
| `load` | function | [87](<../../intelligence/config.py#L87>) |
| `secret` | function | [102](<../../intelligence/config.py#L102>) |
| `public` | function | [106](<../../intelligence/config.py#L106>) |
| `save` | function | [114](<../../intelligence/config.py#L114>) |

## intelligence/contracts.py

智能决策、模型路由、交付验收与经验优化；119 行；[打开文件](<../../intelligence/contracts.py#L1>)。

依赖：`intelligence.text_requirements`, `json`, `math`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ContractError` | class | [15](<../../intelligence/contracts.py#L15>) |
| `ContractError.__init__` | function | [16](<../../intelligence/contracts.py#L16>) |
| `ContractError.result` | function | [20](<../../intelligence/contracts.py#L20>) |
| `capabilities` | function | [25](<../../intelligence/contracts.py#L25>) |
| `normalize` | function | [35](<../../intelligence/contracts.py#L35>) |
| `normalize.column` | function | [86](<../../intelligence/contracts.py#L86>) |
| `correction_fields` | function | [100](<../../intelligence/contracts.py#L100>) |
| `has_requirements` | function | [117](<../../intelligence/contracts.py#L117>) |

## intelligence/delivery_feedback.py

智能决策、模型路由、交付验收与经验优化；57 行；[打开文件](<../../intelligence/delivery_feedback.py#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `next_action` | function | [4](<../../intelligence/delivery_feedback.py#L4>) |
| `compact_report` | function | [22](<../../intelligence/delivery_feedback.py#L22>) |
| `incomplete_document_response` | function | [38](<../../intelligence/delivery_feedback.py#L38>) |

## intelligence/document_edit.py

智能决策、模型路由、交付验收与经验优化；49 行；[打开文件](<../../intelligence/document_edit.py#L1>)。

依赖：`intelligence.verification`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DocumentEdit` | class | [7](<../../intelligence/document_edit.py#L7>) |
| `DocumentEdit.__init__` | function | [8](<../../intelligence/document_edit.py#L8>) |
| `DocumentEdit.verify` | function | [35](<../../intelligence/document_edit.py#L35>) |

## intelligence/evidence_review.py

智能决策、模型路由、交付验收与经验优化；220 行；[打开文件](<../../intelligence/evidence_review.py#L1>)。

依赖：`hashlib`, `intelligence.review_client`, `intelligence.source_ledger`, `intelligence.verification`, `intelligence.workspace_evidence`, `json`, `pathlib`, `re`, `research.evidence`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `needs_external_sources` | function | [32](<../../intelligence/evidence_review.py#L32>) |
| `statements_for` | function | [39](<../../intelligence/evidence_review.py#L39>) |
| `EvidenceReview` | class | [48](<../../intelligence/evidence_review.py#L48>) |
| `EvidenceReview.__init__` | function | [49](<../../intelligence/evidence_review.py#L49>) |
| `EvidenceReview.observe` | function | [59](<../../intelligence/evidence_review.py#L59>) |
| `EvidenceReview._document` | function | [65](<../../intelligence/evidence_review.py#L65>) |
| `EvidenceReview._check` | function | [80](<../../intelligence/evidence_review.py#L80>) |
| `EvidenceReview.review` | function | [151](<../../intelligence/evidence_review.py#L151>) |

## intelligence/experience.py

智能决策、模型路由、交付验收与经验优化；118 行；[打开文件](<../../intelligence/experience.py#L1>)。

依赖：`intelligence.store`, `json`, `re`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `terms` | function | [13](<../../intelligence/experience.py#L13>) |
| `Experience` | class | [21](<../../intelligence/experience.py#L21>) |
| `Experience.__init__` | function | [22](<../../intelligence/experience.py#L22>) |
| `Experience.decode` | function | [26](<../../intelligence/experience.py#L26>) |
| `Experience.list` | function | [29](<../../intelligence/experience.py#L29>) |
| `Experience.propose` | function | [50](<../../intelligence/experience.py#L50>) |
| `Experience.review` | function | [80](<../../intelligence/experience.py#L80>) |

## intelligence/jev.py

智能决策、模型路由、交付验收与经验优化；106 行；[打开文件](<../../intelligence/jev.py#L1>)。

依赖：`intelligence.config`, `json`, `math`, `public_access`, `research.model`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `parse_choice` | function | [21](<../../intelligence/jev.py#L21>) |
| `decide` | function | [41](<../../intelligence/jev.py#L41>) |

## intelligence/optimizer.py

智能决策、模型路由、交付验收与经验优化；149 行；[打开文件](<../../intelligence/optimizer.py#L1>)。

依赖：`gepa`, `hashlib`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.context`, `research.model`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_cases` | function | [22](<../../intelligence/optimizer.py#L22>) |
| `grade` | function | [49](<../../intelligence/optimizer.py#L49>) |
| `Adapter` | class | [65](<../../intelligence/optimizer.py#L65>) |
| `Adapter.__init__` | function | [66](<../../intelligence/optimizer.py#L66>) |
| `Adapter.evaluate` | function | [69](<../../intelligence/optimizer.py#L69>) |
| `Adapter.make_reflective_dataset` | function | [86](<../../intelligence/optimizer.py#L86>) |
| `Adapter.propose_new_texts` | function | [89](<../../intelligence/optimizer.py#L89>) |
| `optimize` | function | [98](<../../intelligence/optimizer.py#L98>) |
| `DemoModel` | class | [139](<../../intelligence/optimizer.py#L139>) |
| `DemoModel.complete` | function | [141](<../../intelligence/optimizer.py#L141>) |
| `DemoModel.json` | function | [146](<../../intelligence/optimizer.py#L146>) |

## intelligence/requirements.py

智能决策、模型路由、交付验收与经验优化；154 行；[打开文件](<../../intelligence/requirements.py#L1>)。

依赖：`intelligence.text_requirements`, `pathlib`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `phase_request` | function | [11](<../../intelligence/requirements.py#L11>) |
| `explicit_title` | function | [52](<../../intelligence/requirements.py#L52>) |
| `Requirements` | class | [57](<../../intelligence/requirements.py#L57>) |
| `Requirements.__init__` | function | [58](<../../intelligence/requirements.py#L58>) |
| `Requirements.update` | function | [74](<../../intelligence/requirements.py#L74>) |
| `Requirements.specs` | function | [99](<../../intelligence/requirements.py#L99>) |
| `Requirements.merge` | function | [124](<../../intelligence/requirements.py#L124>) |
| `Requirements.public` | function | [141](<../../intelligence/requirements.py#L141>) |
| `Requirements.snapshot` | function | [144](<../../intelligence/requirements.py#L144>) |
| `Requirements.restore` | function | [148](<../../intelligence/requirements.py#L148>) |

## intelligence/review_client.py

智能决策、模型路由、交付验收与经验优化；65 行；[打开文件](<../../intelligence/review_client.py#L1>)。

依赖：`copy`, `llm`, `research.model`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ReviewDeferred` | class | [8](<../../intelligence/review_client.py#L8>) |
| `ReviewProtocolError` | class | [12](<../../intelligence/review_client.py#L12>) |
| `ReviewClient` | class | [16](<../../intelligence/review_client.py#L16>) |
| `ReviewClient.__init__` | function | [17](<../../intelligence/review_client.py#L17>) |
| `ReviewClient.json` | function | [20](<../../intelligence/review_client.py#L20>) |

## intelligence/router.py

智能决策、模型路由、交付验收与经验优化；120 行；[打开文件](<../../intelligence/router.py#L1>)。

依赖：`intelligence.config`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `sensitive_input` | function | [8](<../../intelligence/router.py#L8>) |
| `heuristic` | function | [12](<../../intelligence/router.py#L12>) |
| `complete_tool_pairs` | function | [23](<../../intelligence/router.py#L23>) |
| `select` | function | [39](<../../intelligence/router.py#L39>) |
| `call_metrics` | function | [101](<../../intelligence/router.py#L101>) |

## intelligence/runtime.py

智能决策、模型路由、交付验收与经验优化；524 行；[打开文件](<../../intelligence/runtime.py#L1>)。

依赖：`intelligence`, `intelligence.contracts`, `intelligence.document_edit`, `intelligence.evidence_review`, `intelligence.experience`, `intelligence.jev`, `intelligence.requirements`, `intelligence.review_client`, `intelligence.router`, `intelligence.search_quality`, `intelligence.store`, `intelligence.text_requirements`, `intelligence.verification`, `intelligence.web_sources`, `json`, `pathlib`, `re`, `research.engine`, `threading`, `time`, `tools.execution`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `service` | function | [43](<../../intelligence/runtime.py#L43>) |
| `current` | function | [51](<../../intelligence/runtime.py#L51>) |
| `detach` | function | [55](<../../intelligence/runtime.py#L55>) |
| `Service` | class | [59](<../../intelligence/runtime.py#L59>) |
| `Service.__init__` | function | [60](<../../intelligence/runtime.py#L60>) |
| `Service.scopes` | function | [65](<../../intelligence/runtime.py#L65>) |
| `Service.begin` | function | [69](<../../intelligence/runtime.py#L69>) |
| `Turn` | class | [75](<../../intelligence/runtime.py#L75>) |
| `Turn.__init__` | function | [76](<../../intelligence/runtime.py#L76>) |
| `Turn.bind_execution` | function | [122](<../../intelligence/runtime.py#L122>) |
| `Turn.accept_user_input` | function | [127](<../../intelligence/runtime.py#L127>) |
| `Turn.before_tool` | function | [149](<../../intelligence/runtime.py#L149>) |
| `Turn.request_tools` | function | [167](<../../intelligence/runtime.py#L167>) |
| `Turn.request_tools.tool_name` | function | [169](<../../intelligence/runtime.py#L169>) |
| `Turn.direct_document_action` | function | [185](<../../intelligence/runtime.py#L185>) |
| `Turn.review_terminal` | function | [193](<../../intelligence/runtime.py#L193>) |
| `Turn.review_delivery` | function | [198](<../../intelligence/runtime.py#L198>) |
| `Turn.check_delivery` | function | [229](<../../intelligence/runtime.py#L229>) |
| `Turn._refresh_source_versions` | function | [239](<../../intelligence/runtime.py#L239>) |
| `Turn.event` | function | [246](<../../intelligence/runtime.py#L246>) |
| `Turn.analyze` | function | [252](<../../intelligence/runtime.py#L252>) |
| `Turn.context` | function | [275](<../../intelligence/runtime.py#L275>) |
| `Turn.choose` | function | [314](<../../intelligence/runtime.py#L314>) |
| `Turn.record_call` | function | [321](<../../intelligence/runtime.py#L321>) |
| `Turn.tool_result` | function | [328](<../../intelligence/runtime.py#L328>) |
| `Turn._judge_search` | function | [351](<../../intelligence/runtime.py#L351>) |
| `Turn.declare` | function | [369](<../../intelligence/runtime.py#L369>) |
| `Turn.reject_contract` | function | [385](<../../intelligence/runtime.py#L385>) |
| `Turn.verify` | function | [401](<../../intelligence/runtime.py#L401>) |
| `Turn.repair_hint` | function | [443](<../../intelligence/runtime.py#L443>) |
| `Turn.propose_note` | function | [478](<../../intelligence/runtime.py#L478>) |
| `Turn.finish` | function | [484](<../../intelligence/runtime.py#L484>) |
| `annotate` | function | [496](<../../intelligence/runtime.py#L496>) |

## intelligence/search_quality.py

智能决策、模型路由、交付验收与经验优化；112 行；[打开文件](<../../intelligence/search_quality.py#L1>)。

依赖：`hashlib`, `html`, `intelligence.web_sources`, `re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `clean` | function | [16](<../../intelligence/search_quality.py#L16>) |
| `url_key` | function | [20](<../../intelligence/search_quality.py#L20>) |
| `assess` | function | [28](<../../intelligence/search_quality.py#L28>) |
| `SearchProgress` | class | [54](<../../intelligence/search_quality.py#L54>) |
| `SearchProgress.__init__` | function | [55](<../../intelligence/search_quality.py#L55>) |
| `SearchProgress.stopped` | function | [62](<../../intelligence/search_quality.py#L62>) |
| `SearchProgress.blocked` | function | [65](<../../intelligence/search_quality.py#L65>) |
| `SearchProgress.observe` | function | [70](<../../intelligence/search_quality.py#L70>) |
| `PageProgress` | class | [83](<../../intelligence/search_quality.py#L83>) |
| `PageProgress.__init__` | function | [85](<../../intelligence/search_quality.py#L85>) |
| `PageProgress.stopped` | function | [91](<../../intelligence/search_quality.py#L91>) |
| `PageProgress.duplicate` | function | [94](<../../intelligence/search_quality.py#L94>) |
| `PageProgress.observe` | function | [97](<../../intelligence/search_quality.py#L97>) |
| `PageProgress.public` | function | [110](<../../intelligence/search_quality.py#L110>) |

## intelligence/source_ledger.py

智能决策、模型路由、交付验收与经验优化；145 行；[打开文件](<../../intelligence/source_ledger.py#L1>)。

依赖：`hashlib`, `intelligence.search_quality`, `intelligence.web_sources`, `json`, `math`, `re`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `source_excerpts` | function | [12](<../../intelligence/source_ledger.py#L12>) |
| `source_excerpts.terms` | function | [14](<../../intelligence/source_ledger.py#L14>) |
| `SourceLedger` | class | [49](<../../intelligence/source_ledger.py#L49>) |
| `SourceLedger.__init__` | function | [50](<../../intelligence/source_ledger.py#L50>) |
| `SourceLedger.observe` | function | [55](<../../intelligence/source_ledger.py#L55>) |
| `SourceLedger.context` | function | [107](<../../intelligence/source_ledger.py#L107>) |
| `SourceLedger.review_context` | function | [114](<../../intelligence/source_ledger.py#L114>) |
| `SourceLedger.focus_range` | function | [117](<../../intelligence/source_ledger.py#L117>) |
| `SourceLedger.fingerprint` | function | [124](<../../intelligence/source_ledger.py#L124>) |
| `SourceLedger.validate_imports` | function | [131](<../../intelligence/source_ledger.py#L131>) |

## intelligence/store.py

智能决策、模型路由、交付验收与经验优化；198 行；[打开文件](<../../intelligence/store.py#L1>)。

依赖：`contextlib`, `hashlib`, `intelligence.contracts`, `json`, `pathlib`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dumps` | function | [11](<../../intelligence/store.py#L11>) |
| `Store` | class | [15](<../../intelligence/store.py#L15>) |
| `Store.__init__` | function | [16](<../../intelligence/store.py#L16>) |
| `Store.connect` | function | [58](<../../intelligence/store.py#L58>) |
| `Store.start` | function | [69](<../../intelligence/store.py#L69>) |
| `Store.recover_interrupted` | function | [76](<../../intelligence/store.py#L76>) |
| `Store.execution_phase` | function | [81](<../../intelligence/store.py#L81>) |
| `Store.finish` | function | [101](<../../intelligence/store.py#L101>) |
| `Store.event` | function | [106](<../../intelligence/store.py#L106>) |
| `Store.run` | function | [110](<../../intelligence/store.py#L110>) |
| `Store.runs` | function | [126](<../../intelligence/store.py#L126>) |
| `Store.contract` | function | [131](<../../intelligence/store.py#L131>) |
| `Store.contracts` | function | [165](<../../intelligence/store.py#L165>) |
| `Store.add_prompt` | function | [169](<../../intelligence/store.py#L169>) |
| `Store.prompts` | function | [177](<../../intelligence/store.py#L177>) |
| `Store.activate_prompt` | function | [182](<../../intelligence/store.py#L182>) |
| `Store.active_prompt` | function | [195](<../../intelligence/store.py#L195>) |

## intelligence/text_requirements.py

智能决策、模型路由、交付验收与经验优化；108 行；[打开文件](<../../intelligence/text_requirements.py#L1>)。

依赖：`intelligence.requirements`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `integer` | function | [21](<../../intelligence/text_requirements.py#L21>) |
| `unit_name` | function | [38](<../../intelligence/text_requirements.py#L38>) |
| `parsed_requirements` | function | [43](<../../intelligence/text_requirements.py#L43>) |
| `parsed_requirements.add` | function | [45](<../../intelligence/text_requirements.py#L45>) |
| `ground` | function | [84](<../../intelligence/text_requirements.py#L84>) |
| `effective` | function | [106](<../../intelligence/text_requirements.py#L106>) |

## intelligence/verification.py

智能决策、模型路由、交付验收与经验优化；248 行；[打开文件](<../../intelligence/verification.py#L1>)。

依赖：`csv`, `hashlib`, `intelligence.contracts`, `intelligence.text_requirements`, `io`, `json`, `math`, `openpyxl`, `openpyxl.utils.cell`, `pathlib`, `pypdf`, `re`, `xml.etree.ElementTree`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `CheckLimit` | class | [20](<../../intelligence/verification.py#L20>) |
| `safe_path` | function | [24](<../../intelligence/verification.py#L24>) |
| `contract_spec` | function | [34](<../../intelligence/verification.py#L34>) |
| `bounded_zip` | function | [40](<../../intelligence/verification.py#L40>) |
| `check_table` | function | [50](<../../intelligence/verification.py#L50>) |
| `docx_paragraphs` | function | [60](<../../intelligence/verification.py#L60>) |
| `check_text` | function | [81](<../../intelligence/verification.py#L81>) |
| `verify_file` | function | [111](<../../intelligence/verification.py#L111>) |
| `verify` | function | [235](<../../intelligence/verification.py#L235>) |

## intelligence/web_sources.py

智能决策、模型路由、交付验收与经验优化；23 行；[打开文件](<../../intelligence/web_sources.py#L1>)。

依赖：`re`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `search_index` | function | [6](<../../intelligence/web_sources.py#L6>) |
| `access_challenge` | function | [19](<../../intelligence/web_sources.py#L19>) |

## intelligence/workspace_evidence.py

智能决策、模型路由、交付验收与经验优化；61 行；[打开文件](<../../intelligence/workspace_evidence.py#L1>)。

依赖：`hashlib`, `intelligence.verification`, `pathlib`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WorkspaceEvidence` | class | [8](<../../intelligence/workspace_evidence.py#L8>) |
| `WorkspaceEvidence.__init__` | function | [9](<../../intelligence/workspace_evidence.py#L9>) |
| `WorkspaceEvidence.observe` | function | [14](<../../intelligence/workspace_evidence.py#L14>) |
| `WorkspaceEvidence.sync` | function | [28](<../../intelligence/workspace_evidence.py#L28>) |

## lab助手.bat

启动、HTTP、模型和外围基础设施；8 行；[打开文件](<../../lab助手.bat#L1>)。

## llm.py

启动、HTTP、模型和外围基础设施；1163 行；[打开文件](<../../llm.py#L1>)。

依赖：`api_logger`, `base64`, `copy`, `custom_providers`, `json`, `llm_cache`, `os`, `public_access`, `ssl`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `is_transient_conn_error` | function | [42](<../../llm.py#L42>) |
| `LLMError` | class | [47](<../../llm.py#L47>) |
| `LLMConfig` | class | [51](<../../llm.py#L51>) |
| `LLMConfig.__init__` | function | [53](<../../llm.py#L53>) |
| `LLMConfig.from_config` | function | [72](<../../llm.py#L72>) |
| `LLMConfig.to_dict` | function | [102](<../../llm.py#L102>) |
| `LLMConfig.clone_with` | function | [111](<../../llm.py#L111>) |
| `_build_messages` | function | [120](<../../llm.py#L120>) |
| `image_mime_type` | function | [152](<../../llm.py#L152>) |
| `is_vision_model` | function | [157](<../../llm.py#L157>) |
| `build_multimodal_content` | function | [168](<../../llm.py#L168>) |
| `strip_image_content` | function | [197](<../../llm.py#L197>) |
| `_schema_size_bytes` | function | [239](<../../llm.py#L239>) |
| `_strip_inner_descriptions` | function | [247](<../../llm.py#L247>) |
| `_drop_definitions` | function | [270](<../../llm.py#L270>) |
| `_collapse_deep_objects` | function | [286](<../../llm.py#L286>) |
| `_prune_compositions` | function | [308](<../../llm.py#L308>) |
| `compact_tool_schema` | function | [328](<../../llm.py#L328>) |
| `_build_tools` | function | [351](<../../llm.py#L351>) |
| `_log_raw_request` | function | [374](<../../llm.py#L374>) |
| `_log_raw_response` | function | [383](<../../llm.py#L383>) |
| `_parse_tool_arguments` | function | [396](<../../llm.py#L396>) |
| `_content_to_text` | function | [425](<../../llm.py#L425>) |
| `_to_anthropic_blocks` | function | [447](<../../llm.py#L447>) |
| `_to_anthropic_messages` | function | [477](<../../llm.py#L477>) |
| `_to_anthropic_tools` | function | [546](<../../llm.py#L546>) |
| `_norm_usage_anthropic` | function | [564](<../../llm.py#L564>) |
| `_chat_stream_anthropic` | function | [578](<../../llm.py#L578>) |
| `compatible_thinking_config` | function | [790](<../../llm.py#L790>) |
| `generation_options` | function | [803](<../../llm.py#L803>) |
| `wire_messages` | function | [812](<../../llm.py#L812>) |
| `chat_stream` | function | [817](<../../llm.py#L817>) |
| `set_cache_enabled` | function | [1047](<../../llm.py#L1047>) |
| `is_cache_enabled` | function | [1053](<../../llm.py#L1053>) |
| `chat_stream_cached` | function | [1057](<../../llm.py#L1057>) |
| `chat_once_cached` | function | [1137](<../../llm.py#L1137>) |

## llm_cache.py

启动、HTTP、模型和外围基础设施；223 行；[打开文件](<../../llm_cache.py#L1>)。

依赖：`hashlib`, `json`, `os`, `sqlite3`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [24](<../../llm_cache.py#L24>) |
| `LLMCache` | class | [35](<../../llm_cache.py#L35>) |
| `LLMCache.__init__` | function | [38](<../../llm_cache.py#L38>) |
| `LLMCache._conn` | function | [45](<../../llm_cache.py#L45>) |
| `LLMCache._ensure_schema` | function | [53](<../../llm_cache.py#L53>) |
| `LLMCache.compute_key` | function | [77](<../../llm_cache.py#L77>) |
| `LLMCache.get` | function | [101](<../../llm_cache.py#L101>) |
| `LLMCache.put` | function | [137](<../../llm_cache.py#L137>) |
| `LLMCache._evict` | function | [156](<../../llm_cache.py#L156>) |
| `LLMCache.clear` | function | [173](<../../llm_cache.py#L173>) |
| `LLMCache.stats` | function | [183](<../../llm_cache.py#L183>) |
| `get_cache` | function | [215](<../../llm_cache.py#L215>) |
| `compute_key` | function | [222](<../../llm_cache.py#L222>) |

## local_llm.py

启动、HTTP、模型和外围基础设施；605 行；[打开文件](<../../local_llm.py#L1>)。

依赖：`__future__`, `json`, `os`, `subprocess`, `sys`, `threading`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `configure` | function | [85](<../../local_llm.py#L85>) |
| `_is_windows` | function | [95](<../../local_llm.py#L95>) |
| `_no_window_kwargs` | function | [99](<../../local_llm.py#L99>) |
| `get_config` | function | [108](<../../local_llm.py#L108>) |
| `save_config` | function | [130](<../../local_llm.py#L130>) |
| `base_url` | function | [154](<../../local_llm.py#L154>) |
| `is_local_model` | function | [159](<../../local_llm.py#L159>) |
| `find_mmproj` | function | [178](<../../local_llm.py#L178>) |
| `find_mmproj._rank` | function | [197](<../../local_llm.py#L197>) |
| `resolve_mmproj` | function | [210](<../../local_llm.py#L210>) |
| `supports_vision` | function | [219](<../../local_llm.py#L219>) |
| `_get_json` | function | [236](<../../local_llm.py#L236>) |
| `_invalidate` | function | [242](<../../local_llm.py#L242>) |
| `_spawn_alive` | function | [248](<../../local_llm.py#L248>) |
| `probe` | function | [255](<../../local_llm.py#L255>) |
| `effective_ctx` | function | [347](<../../local_llm.py#L347>) |
| `_port_pids` | function | [361](<../../local_llm.py#L361>) |
| `_proc_name` | function | [385](<../../local_llm.py#L385>) |
| `_log_path` | function | [401](<../../local_llm.py#L401>) |
| `log_tail` | function | [409](<../../local_llm.py#L409>) |
| `_build_cmd` | function | [424](<../../local_llm.py#L424>) |
| `start` | function | [454](<../../local_llm.py#L454>) |
| `stop` | function | [509](<../../local_llm.py#L509>) |
| `status` | function | [532](<../../local_llm.py#L532>) |
| `wait_ready` | function | [558](<../../local_llm.py#L558>) |

## loop_detector.py

启动、HTTP、模型和外围基础设施；148 行；[打开文件](<../../loop_detector.py#L1>)。

依赖：`collections`, `threading`, `time`, `tools.execution`, `tools.progress`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_classify` | function | [55](<../../loop_detector.py#L55>) |
| `_Detector` | class | [76](<../../loop_detector.py#L76>) |
| `_Detector.__init__` | function | [79](<../../loop_detector.py#L79>) |
| `_Detector.record` | function | [84](<../../loop_detector.py#L84>) |
| `_Detector.check` | function | [91](<../../loop_detector.py#L91>) |
| `record_call` | function | [124](<../../loop_detector.py#L124>) |
| `check_spinning` | function | [133](<../../loop_detector.py#L133>) |
| `reset` | function | [142](<../../loop_detector.py#L142>) |

## mcp_client.py

启动、HTTP、模型和外围基础设施；257 行；[打开文件](<../../mcp_client.py#L1>)。

依赖：`json`, `os`, `subprocess`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_rpc_request` | function | [37](<../../mcp_client.py#L37>) |
| `_rpc_notification` | function | [45](<../../mcp_client.py#L45>) |
| `MCPServer` | class | [54](<../../mcp_client.py#L54>) |
| `MCPServer.__init__` | function | [57](<../../mcp_client.py#L57>) |
| `MCPServer.start` | function | [70](<../../mcp_client.py#L70>) |
| `MCPServer.stop` | function | [108](<../../mcp_client.py#L108>) |
| `MCPServer._send` | function | [118](<../../mcp_client.py#L118>) |
| `MCPServer._reader` | function | [128](<../../mcp_client.py#L128>) |
| `MCPServer._call` | function | [147](<../../mcp_client.py#L147>) |
| `MCPServer.call_tool` | function | [158](<../../mcp_client.py#L158>) |
| `_load_config` | function | [192](<../../mcp_client.py#L192>) |
| `load_mcp_servers` | function | [206](<../../mcp_client.py#L206>) |
| `get_mcp_tool_defs` | function | [223](<../../mcp_client.py#L223>) |
| `execute_mcp_tool` | function | [239](<../../mcp_client.py#L239>) |
| `list_mcp_servers` | function | [249](<../../mcp_client.py#L249>) |

## memory/__init__.py

长期记忆与文件切片；1 行；[打开文件](<../../memory/__init__.py#L1>)。

## memory/cmn_retriever.py

长期记忆与文件切片；582 行；[打开文件](<../../memory/cmn_retriever.py#L1>)。

依赖：`hashlib`, `json`, `memory.file_crystal_store`, `memory.file_slicer`, `memory.fragment_store`, `memory.msg_vectors`, `memory.relation_store`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [23](<../../memory/cmn_retriever.py#L23>) |
| `CMNRetriever` | class | [36](<../../memory/cmn_retriever.py#L36>) |
| `CMNRetriever.__init__` | function | [54](<../../memory/cmn_retriever.py#L54>) |
| `CMNRetriever._import_stores` | function | [58](<../../memory/cmn_retriever.py#L58>) |
| `CMNRetriever.retrieve` | function | [78](<../../memory/cmn_retriever.py#L78>) |
| `CMNRetriever.get_by_hash` | function | [169](<../../memory/cmn_retriever.py#L169>) |
| `CMNRetriever.get_by_id` | function | [187](<../../memory/cmn_retriever.py#L187>) |
| `CMNRetriever.walk_edges` | function | [215](<../../memory/cmn_retriever.py#L215>) |
| `CMNRetriever._get_neighbors` | function | [244](<../../memory/cmn_retriever.py#L244>) |
| `CMNRetriever._expand_via_edges` | function | [294](<../../memory/cmn_retriever.py#L294>) |
| `CMNRetriever._expand_via_ids` | function | [312](<../../memory/cmn_retriever.py#L312>) |
| `CMNRetriever._enrich_with_decay` | function | [335](<../../memory/cmn_retriever.py#L335>) |
| `CMNRetriever._compute_file_decay` | function | [361](<../../memory/cmn_retriever.py#L361>) |
| `CMNRetriever.refresh_decay_all` | function | [376](<../../memory/cmn_retriever.py#L376>) |
| `CMNRetriever.verify_hash` | function | [410](<../../memory/cmn_retriever.py#L410>) |
| `CMNRetriever._verify_file_crystal` | function | [421](<../../memory/cmn_retriever.py#L421>) |
| `CMNRetriever._verify_self_crystal` | function | [476](<../../memory/cmn_retriever.py#L476>) |
| `CMNRetriever.stats` | function | [521](<../../memory/cmn_retriever.py#L521>) |
| `CMNRetriever._table_exists` | function | [565](<../../memory/cmn_retriever.py#L565>) |
| `get_retriever` | function | [578](<../../memory/cmn_retriever.py#L578>) |

## memory/cmn_viz.py

长期记忆与文件切片；358 行；[打开文件](<../../memory/cmn_viz.py#L1>)。

依赖：`memory.file_crystal_store`, `os`, `sqlite3`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [17](<../../memory/cmn_viz.py#L17>) |
| `build_network_graph` | function | [27](<../../memory/cmn_viz.py#L27>) |
| `build_relations_graph` | function | [182](<../../memory/cmn_viz.py#L182>) |
| `build_relations_graph._ensure_node` | function | [219](<../../memory/cmn_viz.py#L219>) |
| `get_pyramid_tree` | function | [286](<../../memory/cmn_viz.py#L286>) |
| `pyramid_to_x6` | function | [292](<../../memory/cmn_viz.py#L292>) |
| `pyramid_to_x6._walk` | function | [297](<../../memory/cmn_viz.py#L297>) |
| `list_indexed_files` | function | [337](<../../memory/cmn_viz.py#L337>) |

## memory/embedder.py

长期记忆与文件切片；368 行；[打开文件](<../../memory/embedder.py#L1>)。

依赖：`json`, `math`, `numpy`, `onnxruntime`, `os`, `re`, `sentence_transformers`, `sys`, `threading`, `time`, `tokenizers`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_onnx_model_dir` | function | [42](<../../memory/embedder.py#L42>) |
| `_load_onnx_model` | function | [55](<../../memory/embedder.py#L55>) |
| `_onnx_embed` | function | [90](<../../memory/embedder.py#L90>) |
| `_tokenize` | function | [127](<../../memory/embedder.py#L127>) |
| `_hash_to_dim` | function | [144](<../../memory/embedder.py#L144>) |
| `_tfidf_embed` | function | [152](<../../memory/embedder.py#L152>) |
| `_tfidf_add_document` | function | [185](<../../memory/embedder.py#L185>) |
| `_load_st_model` | function | [201](<../../memory/embedder.py#L201>) |
| `_st_embed` | function | [228](<../../memory/embedder.py#L228>) |
| `_ollama_embed` | function | [242](<../../memory/embedder.py#L242>) |
| `_openai_embed` | function | [264](<../../memory/embedder.py#L264>) |
| `embed` | function | [290](<../../memory/embedder.py#L290>) |
| `cosine_sim` | function | [348](<../../memory/embedder.py#L348>) |
| `cache_stats` | function | [360](<../../memory/embedder.py#L360>) |
| `clear_cache` | function | [364](<../../memory/embedder.py#L364>) |

## memory/entity_store.py

长期记忆与文件切片；250 行；[打开文件](<../../memory/entity_store.py#L1>)。

依赖：`embedder`, `json`, `os`, `sqlite3`, `sys`, `time`, `vec_index`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [23](<../../memory/entity_store.py#L23>) |
| `_normalize_name` | function | [49](<../../memory/entity_store.py#L49>) |
| `EntityStore` | class | [54](<../../memory/entity_store.py#L54>) |
| `EntityStore.__init__` | function | [55](<../../memory/entity_store.py#L55>) |
| `EntityStore._ensure_schema` | function | [62](<../../memory/entity_store.py#L62>) |
| `EntityStore._conn` | function | [73](<../../memory/entity_store.py#L73>) |
| `EntityStore.upsert` | function | [81](<../../memory/entity_store.py#L81>) |
| `EntityStore.get` | function | [130](<../../memory/entity_store.py#L130>) |
| `EntityStore.get_by_name` | function | [138](<../../memory/entity_store.py#L138>) |
| `EntityStore.get_or_create` | function | [156](<../../memory/entity_store.py#L156>) |
| `EntityStore.list_all` | function | [164](<../../memory/entity_store.py#L164>) |
| `EntityStore.search_by_embedding` | function | [175](<../../memory/entity_store.py#L175>) |
| `EntityStore.search_by_name` | function | [205](<../../memory/entity_store.py#L205>) |
| `EntityStore.deactivate_stale` | function | [216](<../../memory/entity_store.py#L216>) |
| `EntityStore.reactivate` | function | [230](<../../memory/entity_store.py#L230>) |
| `EntityStore.stats` | function | [243](<../../memory/entity_store.py#L243>) |

## memory/extractor.py

长期记忆与文件切片；225 行；[打开文件](<../../memory/extractor.py#L1>)。

依赖：`json`, `os`, `sys`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_llm_call` | function | [24](<../../memory/extractor.py#L24>) |
| `_try_load_config` | function | [65](<../../memory/extractor.py#L65>) |
| `extract_entities` | function | [139](<../../memory/extractor.py#L139>) |
| `extract_relations` | function | [153](<../../memory/extractor.py#L153>) |
| `extract_epistemic` | function | [180](<../../memory/extractor.py#L180>) |
| `estimate_importance` | function | [195](<../../memory/extractor.py#L195>) |
| `extract_all` | function | [210](<../../memory/extractor.py#L210>) |

## memory/file_crystal_store.py

长期记忆与文件切片；1135 行；[打开文件](<../../memory/file_crystal_store.py#L1>)。

依赖：`hashlib`, `json`, `memory.embedder`, `memory.file_slicer`, `memory.vec_index`, `os`, `prompts.file_crystal_prompts`, `server`, `sqlite3`, `sys`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [30](<../../memory/file_crystal_store.py#L30>) |
| `_call_llm_for_summary` | function | [73](<../../memory/file_crystal_store.py#L73>) |
| `_fallback_summary` | function | [113](<../../memory/file_crystal_store.py#L113>) |
| `_fallback_pyramid_summary` | function | [124](<../../memory/file_crystal_store.py#L124>) |
| `_compute_hash` | function | [139](<../../memory/file_crystal_store.py#L139>) |
| `FileCrystalStore` | class | [146](<../../memory/file_crystal_store.py#L146>) |
| `FileCrystalStore.__init__` | function | [153](<../../memory/file_crystal_store.py#L153>) |
| `FileCrystalStore._ensure_schema` | function | [162](<../../memory/file_crystal_store.py#L162>) |
| `FileCrystalStore._ensure_physical_dirs` | function | [175](<../../memory/file_crystal_store.py#L175>) |
| `FileCrystalStore._conn` | function | [189](<../../memory/file_crystal_store.py#L189>) |
| `FileCrystalStore._resolve_source_type` | function | [197](<../../memory/file_crystal_store.py#L197>) |
| `FileCrystalStore._is_authority` | function | [219](<../../memory/file_crystal_store.py#L219>) |
| `FileCrystalStore.build_file_crystals` | function | [225](<../../memory/file_crystal_store.py#L225>) |
| `FileCrystalStore.build_slices_only` | function | [316](<../../memory/file_crystal_store.py#L316>) |
| `FileCrystalStore.get_file_status` | function | [430](<../../memory/file_crystal_store.py#L430>) |
| `FileCrystalStore.get_thoughts_for_path` | function | [511](<../../memory/file_crystal_store.py#L511>) |
| `FileCrystalStore.get_thoughts_for_slice` | function | [570](<../../memory/file_crystal_store.py#L570>) |
| `FileCrystalStore.detect_hash_changes` | function | [587](<../../memory/file_crystal_store.py#L587>) |
| `FileCrystalStore.mark_stale` | function | [663](<../../memory/file_crystal_store.py#L663>) |
| `FileCrystalStore.recall` | function | [678](<../../memory/file_crystal_store.py#L678>) |
| `FileCrystalStore.get_by_path` | function | [732](<../../memory/file_crystal_store.py#L732>) |
| `FileCrystalStore.get_by_hash` | function | [749](<../../memory/file_crystal_store.py#L749>) |
| `FileCrystalStore.get_by_id` | function | [761](<../../memory/file_crystal_store.py#L761>) |
| `FileCrystalStore.read_file_slice` | function | [774](<../../memory/file_crystal_store.py#L774>) |
| `FileCrystalStore.stats` | function | [788](<../../memory/file_crystal_store.py#L788>) |
| `FileCrystalStore.build_pyramid` | function | [827](<../../memory/file_crystal_store.py#L827>) |
| `FileCrystalStore.drill_down` | function | [955](<../../memory/file_crystal_store.py#L955>) |
| `FileCrystalStore.drill_up` | function | [972](<../../memory/file_crystal_store.py#L972>) |
| `FileCrystalStore.get_pyramid` | function | [989](<../../memory/file_crystal_store.py#L989>) |
| `FileCrystalStore.get_pyramid.build_node` | function | [1011](<../../memory/file_crystal_store.py#L1011>) |
| `FileCrystalStore.read_top_layer` | function | [1028](<../../memory/file_crystal_store.py#L1028>) |
| `FileCrystalStore.propagate_stale_upward` | function | [1066](<../../memory/file_crystal_store.py#L1066>) |
| `_cosine` | function | [1097](<../../memory/file_crystal_store.py#L1097>) |
| `_row_to_dict` | function | [1109](<../../memory/file_crystal_store.py#L1109>) |
| `get_store` | function | [1130](<../../memory/file_crystal_store.py#L1130>) |

## memory/file_slicer.py

长期记忆与文件切片；265 行；[打开文件](<../../memory/file_slicer.py#L1>)。

依赖：`dataclasses`, `os`, `re`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `Slice` | class | [18](<../../memory/file_slicer.py#L18>) |
| `_slice_code` | function | [83](<../../memory/file_slicer.py#L83>) |
| `_slice_document` | function | [144](<../../memory/file_slicer.py#L144>) |
| `_slice_generic` | function | [204](<../../memory/file_slicer.py#L204>) |
| `get_slice_strategy` | function | [231](<../../memory/file_slicer.py#L231>) |
| `slice_file` | function | [241](<../../memory/file_slicer.py#L241>) |
| `slice_content` | function | [255](<../../memory/file_slicer.py#L255>) |

## memory/fragment_store.py

长期记忆与文件切片；1724 行；[打开文件](<../../memory/fragment_store.py#L1>)。

依赖：`embedder`, `hashlib`, `json`, `math`, `os`, `sqlite3`, `sys`, `time`, `vec_index`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [54](<../../memory/fragment_store.py#L54>) |
| `FragmentStore` | class | [154](<../../memory/fragment_store.py#L154>) |
| `FragmentStore.__init__` | function | [155](<../../memory/fragment_store.py#L155>) |
| `FragmentStore._ensure_schema` | function | [163](<../../memory/fragment_store.py#L163>) |
| `FragmentStore._conn` | function | [275](<../../memory/fragment_store.py#L275>) |
| `FragmentStore.add` | function | [282](<../../memory/fragment_store.py#L282>) |
| `FragmentStore.recall` | function | [439](<../../memory/fragment_store.py#L439>) |
| `FragmentStore.recall_guaranteed` | function | [508](<../../memory/fragment_store.py#L508>) |
| `FragmentStore._fetch_candidates` | function | [547](<../../memory/fragment_store.py#L547>) |
| `FragmentStore.rebuild_index` | function | [585](<../../memory/fragment_store.py#L585>) |
| `FragmentStore._five_factor_score` | function | [609](<../../memory/fragment_store.py#L609>) |
| `FragmentStore._mmr_select` | function | [648](<../../memory/fragment_store.py#L648>) |
| `FragmentStore._fetch_causal_neighbors` | function | [688](<../../memory/fragment_store.py#L688>) |
| `FragmentStore.recall_archive` | function | [758](<../../memory/fragment_store.py#L758>) |
| `FragmentStore.move_to_archive` | function | [813](<../../memory/fragment_store.py#L813>) |
| `FragmentStore.move_to_core` | function | [841](<../../memory/fragment_store.py#L841>) |
| `FragmentStore.prune` | function | [860](<../../memory/fragment_store.py#L860>) |
| `FragmentStore._anchors` | function | [892](<../../memory/fragment_store.py#L892>) |
| `FragmentStore.recall_by_topic` | function | [913](<../../memory/fragment_store.py#L913>) |
| `FragmentStore.get_latest_fragment_id` | function | [925](<../../memory/fragment_store.py#L925>) |
| `FragmentStore._effective_weight` | function | [937](<../../memory/fragment_store.py#L937>) |
| `FragmentStore.reinforce` | function | [942](<../../memory/fragment_store.py#L942>) |
| `FragmentStore.update_cmn_fields` | function | [961](<../../memory/fragment_store.py#L961>) |
| `FragmentStore.promote_to_authority` | function | [1002](<../../memory/fragment_store.py#L1002>) |
| `FragmentStore.link_cores_to_knowledge` | function | [1006](<../../memory/fragment_store.py#L1006>) |
| `FragmentStore.link_materials` | function | [1113](<../../memory/fragment_store.py#L1113>) |
| `FragmentStore.find_story_by_topic` | function | [1139](<../../memory/fragment_store.py#L1139>) |
| `FragmentStore.update_story` | function | [1209](<../../memory/fragment_store.py#L1209>) |
| `FragmentStore.find_similar_knowledge` | function | [1268](<../../memory/fragment_store.py#L1268>) |
| `FragmentStore.update_observation` | function | [1306](<../../memory/fragment_store.py#L1306>) |
| `FragmentStore.bump_observation` | function | [1372](<../../memory/fragment_store.py#L1372>) |
| `FragmentStore.mark_contradiction` | function | [1400](<../../memory/fragment_store.py#L1400>) |
| `FragmentStore.link_stories` | function | [1425](<../../memory/fragment_store.py#L1425>) |
| `FragmentStore.get_story_chain` | function | [1449](<../../memory/fragment_store.py#L1449>) |
| `FragmentStore.get_unconsolidated_cores` | function | [1480](<../../memory/fragment_store.py#L1480>) |
| `FragmentStore.count_unconsolidated_cores` | function | [1501](<../../memory/fragment_store.py#L1501>) |
| `FragmentStore.get_by_hash` | function | [1514](<../../memory/fragment_store.py#L1514>) |
| `FragmentStore.forget` | function | [1526](<../../memory/fragment_store.py#L1526>) |
| `FragmentStore.edit` | function | [1529](<../../memory/fragment_store.py#L1529>) |
| `FragmentStore.stats` | function | [1558](<../../memory/fragment_store.py#L1558>) |
| `FragmentStore.list_all` | function | [1583](<../../memory/fragment_store.py#L1583>) |
| `FragmentStore.search_by_text` | function | [1594](<../../memory/fragment_store.py#L1594>) |
| `FragmentStore.get_chain` | function | [1607](<../../memory/fragment_store.py#L1607>) |
| `FragmentStore.get_all` | function | [1642](<../../memory/fragment_store.py#L1642>) |
| `FragmentStore.get_graph` | function | [1653](<../../memory/fragment_store.py#L1653>) |
| `FragmentStore.get_task_roots` | function | [1674](<../../memory/fragment_store.py#L1674>) |
| `FragmentStore.delete` | function | [1687](<../../memory/fragment_store.py#L1687>) |
| `FragmentStore.delete_all` | function | [1696](<../../memory/fragment_store.py#L1696>) |
| `_add_col_if_missing` | function | [1708](<../../memory/fragment_store.py#L1708>) |
| `get_store` | function | [1720](<../../memory/fragment_store.py#L1720>) |

## memory/knowledge_pages.py

长期记忆与文件切片；583 行；[打开文件](<../../memory/knowledge_pages.py#L1>)。

依赖：`embedder`, `json`, `os`, `prompts.consolidation_prompts`, `re`, `sqlite3`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [34](<../../memory/knowledge_pages.py#L34>) |
| `_norm` | function | [76](<../../memory/knowledge_pages.py#L76>) |
| `_vec_mean` | function | [89](<../../memory/knowledge_pages.py#L89>) |
| `KnowledgePageStore` | class | [102](<../../memory/knowledge_pages.py#L102>) |
| `KnowledgePageStore.__init__` | function | [105](<../../memory/knowledge_pages.py#L105>) |
| `KnowledgePageStore._ensure_schema` | function | [112](<../../memory/knowledge_pages.py#L112>) |
| `KnowledgePageStore._conn` | function | [121](<../../memory/knowledge_pages.py#L121>) |
| `KnowledgePageStore.absorb` | function | [129](<../../memory/knowledge_pages.py#L129>) |
| `KnowledgePageStore._absorb_into` | function | [162](<../../memory/knowledge_pages.py#L162>) |
| `KnowledgePageStore._materialize` | function | [191](<../../memory/knowledge_pages.py#L191>) |
| `KnowledgePageStore.get_page` | function | [229](<../../memory/knowledge_pages.py#L229>) |
| `KnowledgePageStore.list_pages` | function | [258](<../../memory/knowledge_pages.py#L258>) |
| `KnowledgePageStore.get_page_versions` | function | [276](<../../memory/knowledge_pages.py#L276>) |
| `KnowledgePageStore.backfill` | function | [294](<../../memory/knowledge_pages.py#L294>) |
| `KnowledgePageStore.compose_all` | function | [331](<../../memory/knowledge_pages.py#L331>) |
| `KnowledgePageStore._all_grouped_obs_ids` | function | [357](<../../memory/knowledge_pages.py#L357>) |
| `KnowledgePageStore._find_best_page` | function | [373](<../../memory/knowledge_pages.py#L373>) |
| `KnowledgePageStore._get_obs_text` | function | [416](<../../memory/knowledge_pages.py#L416>) |
| `KnowledgePageStore._get_obs_texts` | function | [424](<../../memory/knowledge_pages.py#L424>) |
| `KnowledgePageStore._get_member_embeddings` | function | [434](<../../memory/knowledge_pages.py#L434>) |
| `KnowledgePageStore._get_latest_content` | function | [461](<../../memory/knowledge_pages.py#L461>) |
| `KnowledgePageStore._gen_page_key` | function | [468](<../../memory/knowledge_pages.py#L468>) |
| `KnowledgePageStore._parse_compose` | function | [483](<../../memory/knowledge_pages.py#L483>) |
| `_get_authority_count` | function | [514](<../../memory/knowledge_pages.py#L514>) |
| `get_page_meta` | function | [535](<../../memory/knowledge_pages.py#L535>) |
| `get_related_books` | function | [562](<../../memory/knowledge_pages.py#L562>) |

## memory/msg_vectors.py

长期记忆与文件切片；245 行；[打开文件](<../../memory/msg_vectors.py#L1>)。

依赖：`memory.embedder`, `numpy`, `os`, `sqlite3`, `struct`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_conn` | function | [46](<../../memory/msg_vectors.py#L46>) |
| `_vec_to_blob` | function | [52](<../../memory/msg_vectors.py#L52>) |
| `_blob_to_vec` | function | [56](<../../memory/msg_vectors.py#L56>) |
| `_cosine` | function | [60](<../../memory/msg_vectors.py#L60>) |
| `_cosine_batch` | function | [69](<../../memory/msg_vectors.py#L69>) |
| `index_user_message` | function | [85](<../../memory/msg_vectors.py#L85>) |
| `_load_cache` | function | [108](<../../memory/msg_vectors.py#L108>) |
| `recall_related_dialogs` | function | [130](<../../memory/msg_vectors.py#L130>) |
| `recall_with_context` | function | [182](<../../memory/msg_vectors.py#L182>) |
| `stats` | function | [235](<../../memory/msg_vectors.py#L235>) |

## memory/reflection.py

长期记忆与文件切片；256 行；[打开文件](<../../memory/reflection.py#L1>)。

依赖：`fragment_store`, `json`, `llm`, `memory.reflection_loop`, `os`, `re`, `sys`, `threading`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_load_reflection_prompt` | function | [37](<../../memory/reflection.py#L37>) |
| `_load_checkpoint` | function | [48](<../../memory/reflection.py#L48>) |
| `_save_checkpoint` | function | [61](<../../memory/reflection.py#L61>) |
| `_llm_prompt` | function | [74](<../../memory/reflection.py#L74>) |
| `MemoryAI` | class | [97](<../../memory/reflection.py#L97>) |
| `MemoryAI.__init__` | function | [102](<../../memory/reflection.py#L102>) |
| `MemoryAI.trigger_deep_integration` | function | [110](<../../memory/reflection.py#L110>) |
| `MemoryAI._run_deep_integration` | function | [125](<../../memory/reflection.py#L125>) |
| `MemoryAI._acquire` | function | [197](<../../memory/reflection.py#L197>) |
| `MemoryAI._release` | function | [204](<../../memory/reflection.py#L204>) |
| `MemoryAI._store_fragments` | function | [210](<../../memory/reflection.py#L210>) |
| `MemoryAI._format_messages` | function | [224](<../../memory/reflection.py#L224>) |
| `get_memory_ai` | function | [247](<../../memory/reflection.py#L247>) |
| `trigger_deep_integration_now` | function | [254](<../../memory/reflection.py#L254>) |

## memory/reflection_loop.py

长期记忆与文件切片；1406 行；[打开文件](<../../memory/reflection_loop.py#L1>)。

依赖：`hashlib`, `json`, `memory.embedder`, `memory.entity_store`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.knowledge_pages`, `memory.reflection`, `memory.relation_store`, `os`, `prompts.consolidation_prompts`, `prompts.narrative_prompts`, `re`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [24](<../../memory/reflection_loop.py#L24>) |
| `ReflectionLoop` | class | [57](<../../memory/reflection_loop.py#L57>) |
| `ReflectionLoop.__init__` | function | [67](<../../memory/reflection_loop.py#L67>) |
| `ReflectionLoop._import_stores` | function | [72](<../../memory/reflection_loop.py#L72>) |
| `ReflectionLoop.run` | function | [92](<../../memory/reflection_loop.py#L92>) |
| `ReflectionLoop.build_weak_associations` | function | [179](<../../memory/reflection_loop.py#L179>) |
| `ReflectionLoop.emerge_meta_crystals` | function | [252](<../../memory/reflection_loop.py#L252>) |
| `ReflectionLoop._generate_meta_crystal` | function | [353](<../../memory/reflection_loop.py#L353>) |
| `ReflectionLoop.prune_entropy` | function | [379](<../../memory/reflection_loop.py#L379>) |
| `ReflectionLoop.detect_gaps` | function | [416](<../../memory/reflection_loop.py#L416>) |
| `ReflectionLoop.promote_authority` | function | [462](<../../memory/reflection_loop.py#L462>) |
| `ReflectionLoop.link_knowledge_cores` | function | [515](<../../memory/reflection_loop.py#L515>) |
| `ReflectionLoop.narrative_consolidation` | function | [548](<../../memory/reflection_loop.py#L548>) |
| `ReflectionLoop.consolidate_observations` | function | [754](<../../memory/reflection_loop.py#L754>) |
| `ReflectionLoop._count_page_action` | function | [906](<../../memory/reflection_loop.py#L906>) |
| `ReflectionLoop._parse_obs_decision` | function | [914](<../../memory/reflection_loop.py#L914>) |
| `ReflectionLoop._link_story_to_topic_chain` | function | [933](<../../memory/reflection_loop.py#L933>) |
| `ReflectionLoop.build_story_weak_assocs` | function | [960](<../../memory/reflection_loop.py#L960>) |
| `ReflectionLoop.extract_file_thoughts` | function | [1104](<../../memory/reflection_loop.py#L1104>) |
| `ReflectionLoop.backfill_entities` | function | [1266](<../../memory/reflection_loop.py#L1266>) |
| `_cosine` | function | [1362](<../../memory/reflection_loop.py#L1362>) |
| `_avg_pairwise_cosine` | function | [1374](<../../memory/reflection_loop.py#L1374>) |
| `_default_llm_call` | function | [1392](<../../memory/reflection_loop.py#L1392>) |
| `get_loop` | function | [1402](<../../memory/reflection_loop.py#L1402>) |

## memory/relation_store.py

长期记忆与文件切片；398 行；[打开文件](<../../memory/relation_store.py#L1>)。

依赖：`embedder`, `json`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [32](<../../memory/relation_store.py#L32>) |
| `RelationStore` | class | [67](<../../memory/relation_store.py#L67>) |
| `RelationStore.__init__` | function | [68](<../../memory/relation_store.py#L68>) |
| `RelationStore._ensure_schema` | function | [72](<../../memory/relation_store.py#L72>) |
| `RelationStore._conn` | function | [89](<../../memory/relation_store.py#L89>) |
| `RelationStore.add` | function | [97](<../../memory/relation_store.py#L97>) |
| `RelationStore.upsert_with_invalidation` | function | [130](<../../memory/relation_store.py#L130>) |
| `RelationStore.fetch_active_facts` | function | [184](<../../memory/relation_store.py#L184>) |
| `RelationStore.fetch_causal_neighbors` | function | [207](<../../memory/relation_store.py#L207>) |
| `RelationStore.fetch_entity_history` | function | [234](<../../memory/relation_store.py#L234>) |
| `RelationStore.list_all` | function | [251](<../../memory/relation_store.py#L251>) |
| `RelationStore.get` | function | [277](<../../memory/relation_store.py#L277>) |
| `RelationStore.stats` | function | [292](<../../memory/relation_store.py#L292>) |
| `RelationStore.get_edges_by_type` | function | [312](<../../memory/relation_store.py#L312>) |
| `RelationStore.find_weak_assocs_for` | function | [324](<../../memory/relation_store.py#L324>) |
| `RelationStore.find_isolated_fragments` | function | [336](<../../memory/relation_store.py#L336>) |
| `RelationStore.count_edges_for_fragment` | function | [358](<../../memory/relation_store.py#L358>) |
| `RelationStore.delete_edge` | function | [369](<../../memory/relation_store.py#L369>) |
| `RelationStore.find_duplicate_edges` | function | [381](<../../memory/relation_store.py#L381>) |

## memory/summary_tree.py

长期记忆与文件切片；446 行；[打开文件](<../../memory/summary_tree.py#L1>)。

依赖：`calendar`, `hashlib`, `json`, `os`, `sqlite3`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_db_path` | function | [27](<../../memory/summary_tree.py#L27>) |
| `_hash` | function | [58](<../../memory/summary_tree.py#L58>) |
| `_period_for_layer` | function | [64](<../../memory/summary_tree.py#L64>) |
| `_parent_period` | function | [77](<../../memory/summary_tree.py#L77>) |
| `_parent_layer` | function | [96](<../../memory/summary_tree.py#L96>) |
| `_layers_below` | function | [101](<../../memory/summary_tree.py#L101>) |
| `SummaryTree` | class | [118](<../../memory/summary_tree.py#L118>) |
| `SummaryTree.__init__` | function | [119](<../../memory/summary_tree.py#L119>) |
| `SummaryTree._ensure_schema` | function | [123](<../../memory/summary_tree.py#L123>) |
| `SummaryTree._conn` | function | [134](<../../memory/summary_tree.py#L134>) |
| `SummaryTree.add_leaf` | function | [142](<../../memory/summary_tree.py#L142>) |
| `SummaryTree.get_summary` | function | [220](<../../memory/summary_tree.py#L220>) |
| `SummaryTree.get_children` | function | [232](<../../memory/summary_tree.py#L232>) |
| `SummaryTree.get_tree` | function | [251](<../../memory/summary_tree.py#L251>) |
| `SummaryTree._build_tree` | function | [267](<../../memory/summary_tree.py#L267>) |
| `SummaryTree.list_layer` | function | [290](<../../memory/summary_tree.py#L290>) |
| `SummaryTree._recompute_upward` | function | [302](<../../memory/summary_tree.py#L302>) |
| `SummaryTree._maybe_promote_to_parent_layer` | function | [357](<../../memory/summary_tree.py#L357>) |
| `SummaryTree.stats` | function | [438](<../../memory/summary_tree.py#L438>) |

## memory/vec_index.py

长期记忆与文件切片；182 行；[打开文件](<../../memory/vec_index.py#L1>)。

依赖：`ctypes`, `ctypes.util`, `json`, `os`, `sqlite3`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_find_vec_dylib` | function | [26](<../../memory/vec_index.py#L26>) |
| `load_vec_ext` | function | [46](<../../memory/vec_index.py#L46>) |
| `has_vec_ext` | function | [70](<../../memory/vec_index.py#L70>) |
| `VecIndex` | class | [81](<../../memory/vec_index.py#L81>) |
| `VecIndex.__init__` | function | [87](<../../memory/vec_index.py#L87>) |
| `VecIndex._get_conn` | function | [91](<../../memory/vec_index.py#L91>) |
| `VecIndex.ensure_table` | function | [104](<../../memory/vec_index.py#L104>) |
| `VecIndex.insert` | function | [126](<../../memory/vec_index.py#L126>) |
| `VecIndex.delete` | function | [141](<../../memory/vec_index.py#L141>) |
| `VecIndex.query` | function | [152](<../../memory/vec_index.py#L152>) |
| `VecIndex.is_available` | function | [177](<../../memory/vec_index.py#L177>) |

## personal/__init__.py

个人状态、上下文与请求交付；1 行；[打开文件](<../../personal/__init__.py#L1>)。

## personal/agents.py

个人状态、上下文与请求交付；218 行；[打开文件](<../../personal/agents.py#L1>)。

依赖：`json`, `personal.store`, `sqlite3`, `time`, `unicodedata`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AgentStoreMixin` | class | [50](<../../personal/agents.py#L50>) |
| `AgentStoreMixin.initialize_agents` | function | [51](<../../personal/agents.py#L51>) |
| `AgentStoreMixin.agents` | function | [86](<../../personal/agents.py#L86>) |
| `AgentStoreMixin.agent` | function | [93](<../../personal/agents.py#L93>) |
| `AgentStoreMixin.agent_id_for_topic` | function | [105](<../../personal/agents.py#L105>) |
| `AgentStoreMixin.agent_for_topic` | function | [111](<../../personal/agents.py#L111>) |
| `AgentStoreMixin.save_agent` | function | [114](<../../personal/agents.py#L114>) |
| `AgentStoreMixin.agent_history` | function | [153](<../../personal/agents.py#L153>) |
| `AgentStoreMixin.bind_agent` | function | [159](<../../personal/agents.py#L159>) |
| `AgentStoreMixin.handoff` | function | [191](<../../personal/agents.py#L191>) |
| `AgentStoreMixin.decorate_topics` | function | [196](<../../personal/agents.py#L196>) |
| `AgentStoreMixin.same_agent_topics` | function | [208](<../../personal/agents.py#L208>) |
| `agent_label` | function | [217](<../../personal/agents.py#L217>) |

## personal/api.py

个人状态、上下文与请求交付；131 行；[打开文件](<../../personal/api.py#L1>)。

依赖：`pathlib`, `personal.agents`, `personal.context`, `personal.delegation`, `personal.store`, `tools.ask_user`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `create_role_topic` | function | [8](<../../personal/api.py#L8>) |
| `handle` | function | [44](<../../personal/api.py#L44>) |

## personal/budget.py

个人状态、上下文与请求交付；80 行；[打开文件](<../../personal/budget.py#L1>)。

依赖：`json`, `pathlib`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ChatBudget` | class | [7](<../../personal/budget.py#L7>) |
| `ChatBudget.__init__` | function | [8](<../../personal/budget.py#L8>) |
| `ChatBudget.estimate_input` | function | [20](<../../personal/budget.py#L20>) |
| `ChatBudget.observe_estimate` | function | [26](<../../personal/budget.py#L26>) |
| `ChatBudget.output_allowance` | function | [31](<../../personal/budget.py#L31>) |
| `ChatBudget.reason` | function | [35](<../../personal/budget.py#L35>) |
| `ChatBudget.begin` | function | [44](<../../personal/budget.py#L44>) |
| `ChatBudget.record` | function | [53](<../../personal/budget.py#L53>) |
| `ChatBudget.record.measured` | function | [56](<../../personal/budget.py#L56>) |
| `ChatBudget.should_finalize` | function | [64](<../../personal/budget.py#L64>) |
| `ChatBudget.metrics` | function | [70](<../../personal/budget.py#L70>) |
| `ChatBudget.hint` | function | [74](<../../personal/budget.py#L74>) |

## personal/chat_requests.py

个人状态、上下文与请求交付；80 行；[打开文件](<../../personal/chat_requests.py#L1>)。

依赖：`contextlib`, `hashlib`, `json`, `re`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RequestConflict` | class | [11](<../../personal/chat_requests.py#L11>) |
| `ChatRequests` | class | [15](<../../personal/chat_requests.py#L15>) |
| `ChatRequests.__init__` | function | [16](<../../personal/chat_requests.py#L16>) |
| `ChatRequests.connect` | function | [27](<../../personal/chat_requests.py#L27>) |
| `ChatRequests.request_id` | function | [38](<../../personal/chat_requests.py#L38>) |
| `ChatRequests.claim` | function | [45](<../../personal/chat_requests.py#L45>) |
| `ChatRequests.finish` | function | [64](<../../personal/chat_requests.py#L64>) |
| `ChatRequests.recover_interrupted` | function | [71](<../../personal/chat_requests.py#L71>) |

## personal/context.py

个人状态、上下文与请求交付；113 行；[打开文件](<../../personal/context.py#L1>)。

依赖：`intelligence.delivery_feedback`, `json`, `personal.delegation`, `project_identity`, `research.context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `memory_priority` | function | [35](<../../personal/context.py#L35>) |
| `resolve_memories` | function | [39](<../../personal/context.py#L39>) |
| `context_payload` | function | [50](<../../personal/context.py#L50>) |
| `refresh_context` | function | [75](<../../personal/context.py#L75>) |
| `archive_result` | function | [82](<../../personal/context.py#L82>) |
| `restore_output` | function | [112](<../../personal/context.py#L112>) |

## personal/delegation.py

个人状态、上下文与请求交付；304 行；[打开文件](<../../personal/delegation.py#L1>)。

依赖：`concurrent.futures`, `contextlib`, `hashlib`, `json`, `personal.agents`, `personal.store`, `personal.turn_outcome`, `sqlite3`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_delegations` | function | [38](<../../personal/delegation.py#L38>) |
| `context_tasks` | function | [44](<../../personal/delegation.py#L44>) |
| `DelegationService` | class | [51](<../../personal/delegation.py#L51>) |
| `DelegationService.__init__` | function | [52](<../../personal/delegation.py#L52>) |
| `DelegationService.connect` | function | [67](<../../personal/delegation.py#L67>) |
| `DelegationService.get` | function | [76](<../../personal/delegation.py#L76>) |
| `DelegationService.list` | function | [83](<../../personal/delegation.py#L83>) |
| `DelegationService.offer` | function | [90](<../../personal/delegation.py#L90>) |
| `DelegationService.decide` | function | [117](<../../personal/delegation.py#L117>) |
| `DelegationService.cancel` | function | [145](<../../personal/delegation.py#L145>) |
| `DelegationService.recover` | function | [162](<../../personal/delegation.py#L162>) |
| `DelegationService._finish` | function | [176](<../../personal/delegation.py#L176>) |
| `DelegationService._run` | function | [188](<../../personal/delegation.py#L188>) |
| `DelegationService.deliver` | function | [221](<../../personal/delegation.py#L221>) |
| `DelegationService.tick` | function | [257](<../../personal/delegation.py#L257>) |
| `DelegationService.start` | function | [275](<../../personal/delegation.py#L275>) |
| `DelegationService.start.loop` | function | [277](<../../personal/delegation.py#L277>) |
| `DelegationService.close` | function | [289](<../../personal/delegation.py#L289>) |
| `install` | function | [301](<../../personal/delegation.py#L301>) |

## personal/memory_decisions.py

个人状态、上下文与请求交付；132 行；[打开文件](<../../personal/memory_decisions.py#L1>)。

依赖：`hashlib`, `json`, `personal.store`, `re`, `time`, `tools.task_context`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `user_sources` | function | [15](<../../personal/memory_decisions.py#L15>) |
| `trusted_evidence` | function | [34](<../../personal/memory_decisions.py#L34>) |
| `choose_scope` | function | [48](<../../personal/memory_decisions.py#L48>) |
| `MemoryDecisionMixin` | class | [72](<../../personal/memory_decisions.py#L72>) |
| `MemoryDecisionMixin.initialize_memory_decisions` | function | [73](<../../personal/memory_decisions.py#L73>) |
| `MemoryDecisionMixin.memory_decisions` | function | [82](<../../personal/memory_decisions.py#L82>) |
| `MemoryDecisionMixin.propose_memory` | function | [87](<../../personal/memory_decisions.py#L87>) |
| `MemoryDecisionMixin.resolve_memory` | function | [109](<../../personal/memory_decisions.py#L109>) |

## personal/policy.py

个人状态、上下文与请求交付；42 行；[打开文件](<../../personal/policy.py#L1>)。

依赖：`db`, `personal.store`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `check_role_tool` | function | [12](<../../personal/policy.py#L12>) |
| `filter_legacy_recall` | function | [33](<../../personal/policy.py#L33>) |

## personal/response_guard.py

个人状态、上下文与请求交付；78 行；[打开文件](<../../personal/response_guard.py#L1>)。

依赖：`json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `finalize_messages` | function | [6](<../../personal/response_guard.py#L6>) |
| `is_hanging_announcement` | function | [14](<../../personal/response_guard.py#L14>) |
| `ToolMarkupFilter` | class | [30](<../../personal/response_guard.py#L30>) |
| `ToolMarkupFilter.__init__` | function | [38](<../../personal/response_guard.py#L38>) |
| `ToolMarkupFilter._possible_prefix` | function | [43](<../../personal/response_guard.py#L43>) |
| `ToolMarkupFilter.feed` | function | [54](<../../personal/response_guard.py#L54>) |
| `ToolMarkupFilter.finish` | function | [71](<../../personal/response_guard.py#L71>) |

## personal/store.py

个人状态、上下文与请求交付；229 行；[打开文件](<../../personal/store.py#L1>)。

依赖：`json`, `personal.agents`, `personal.context`, `personal.memory_decisions`, `research.engine`, `time`, `unicodedata`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `clean` | function | [38](<../../personal/store.py#L38>) |
| `PersonalStore` | class | [47](<../../personal/store.py#L47>) |
| `PersonalStore.__init__` | function | [48](<../../personal/store.py#L48>) |
| `PersonalStore.projects` | function | [55](<../../personal/store.py#L55>) |
| `PersonalStore.project` | function | [59](<../../personal/store.py#L59>) |
| `PersonalStore.current_project` | function | [66](<../../personal/store.py#L66>) |
| `PersonalStore.attach` | function | [72](<../../personal/store.py#L72>) |
| `PersonalStore.save_project` | function | [83](<../../personal/store.py#L83>) |
| `PersonalStore.scope` | function | [116](<../../personal/store.py#L116>) |
| `PersonalStore.memories` | function | [128](<../../personal/store.py#L128>) |
| `PersonalStore.put_memory` | function | [136](<../../personal/store.py#L136>) |
| `PersonalStore._put_memory` | function | [142](<../../personal/store.py#L142>) |
| `PersonalStore._owned_memory` | function | [162](<../../personal/store.py#L162>) |
| `PersonalStore.forget` | function | [168](<../../personal/store.py#L168>) |
| `PersonalStore.memory_history` | function | [181](<../../personal/store.py#L181>) |
| `PersonalStore.link_research` | function | [186](<../../personal/store.py#L186>) |
| `PersonalStore.research_tasks` | function | [192](<../../personal/store.py#L192>) |
| `PersonalStore.require_research` | function | [201](<../../personal/store.py#L201>) |
| `PersonalStore.recent_outputs` | function | [211](<../../personal/store.py#L211>) |
| `PersonalStore.state` | function | [216](<../../personal/store.py#L216>) |
| `get_personal` | function | [225](<../../personal/store.py#L225>) |

## personal/turn_outcome.py

个人状态、上下文与请求交付；77 行；[打开文件](<../../personal/turn_outcome.py#L1>)。

依赖：`os`, `pathlib`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `workspace_snapshot` | function | [7](<../../personal/turn_outcome.py#L7>) |
| `TurnOutcome` | class | [30](<../../personal/turn_outcome.py#L30>) |
| `TurnOutcome.__init__` | function | [31](<../../personal/turn_outcome.py#L31>) |
| `TurnOutcome.record` | function | [36](<../../personal/turn_outcome.py#L36>) |
| `TurnOutcome.artifacts` | function | [48](<../../personal/turn_outcome.py#L48>) |
| `TurnOutcome.paused_response` | function | [58](<../../personal/turn_outcome.py#L58>) |
| `append_artifacts` | function | [70](<../../personal/turn_outcome.py#L70>) |

## project_identity.py

启动、HTTP、模型和外围基础设施；33 行；[打开文件](<../../project_identity.py#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `project_identity` | function | [9](<../../project_identity.py#L9>) |

## prompts/consolidation_prompts.py

记忆整理提示模板；127 行；[打开文件](<../../prompts/consolidation_prompts.py#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_observation_decision_prompt` | function | [42](<../../prompts/consolidation_prompts.py#L42>) |
| `format_merge_observations_prompt` | function | [82](<../../prompts/consolidation_prompts.py#L82>) |
| `format_page_compose_prompt` | function | [112](<../../prompts/consolidation_prompts.py#L112>) |

## prompts/file_crystal_prompts.py

记忆整理提示模板；68 行；[打开文件](<../../prompts/file_crystal_prompts.py#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_crystal_prompt` | function | [52](<../../prompts/file_crystal_prompts.py#L52>) |
| `format_pyramid_prompt` | function | [61](<../../prompts/file_crystal_prompts.py#L61>) |

## prompts/memory_prompts.py

记忆整理提示模板；101 行；[打开文件](<../../prompts/memory_prompts.py#L1>)。

## prompts/narrative_prompts.py

记忆整理提示模板；153 行；[打开文件](<../../prompts/narrative_prompts.py#L1>)。

依赖：`time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `format_narrative_prompt` | function | [61](<../../prompts/narrative_prompts.py#L61>) |
| `format_merge_story_prompt` | function | [94](<../../prompts/narrative_prompts.py#L94>) |
| `format_chain_consolidation_prompt` | function | [128](<../../prompts/narrative_prompts.py#L128>) |

## public/agents.css

浏览器页面、交互与展示；79 行；[打开文件](<../../public/agents.css#L1>)。

## public/agents.js

浏览器页面、交互与展示；150 行；[打开文件](<../../public/agents.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/agents.js#L2>) |
| `label` | function | [4](<../../public/agents.js#L4>) |
| `escape` | function | [5](<../../public/agents.js#L5>) |
| `escape / callback@6` | function | [6](<../../public/agents.js#L6>) |
| `api` | function | [18](<../../public/agents.js#L18>) |
| `catalog` | function | [26](<../../public/agents.js#L26>) |
| `catalog / callback@28` | function | [28](<../../public/agents.js#L28>) |
| `catalog / callback@28` | function | [28](<../../public/agents.js#L28>) |
| `header` | function | [30](<../../public/agents.js#L30>) |
| `message` | function | [33](<../../public/agents.js#L33>) |
| `action` | function | [36](<../../public/agents.js#L36>) |
| `callback@2 / callback@42` | function | [42](<../../public/agents.js#L42>) |
| `chooseForNewTopic` | function | [46](<../../public/agents.js#L46>) |
| `chooseForNewTopic / callback@52` | function | [52](<../../public/agents.js#L52>) |
| `chooseForNewTopic / callback@52` | function | [52](<../../public/agents.js#L52>) |
| `chooseForNewTopic / callback@55` | function | [55](<../../public/agents.js#L55>) |
| `picker.querySelector("[data-ag-close]").onclick` | function | [63](<../../public/agents.js#L63>) |
| `picker.querySelector("#agent-open-manager").onclick` | function | [64](<../../public/agents.js#L64>) |
| `picker.querySelector("#agent-open-manager").onclick / callback@64` | function | [64](<../../public/agents.js#L64>) |
| `chooseForNewTopic / callback@65` | function | [65](<../../public/agents.js#L65>) |
| `picker.querySelector("form").onsubmit` | function | [66](<../../public/agents.js#L66>) |
| `openManager` | function | [82](<../../public/agents.js#L82>) |
| `openManager / callback@84` | function | [84](<../../public/agents.js#L84>) |
| `openManager / callback@86` | function | [86](<../../public/agents.js#L86>) |
| `manager.querySelector("[data-ag-close]").onclick` | function | [99](<../../public/agents.js#L99>) |
| `openManager / callback@100` | function | [100](<../../public/agents.js#L100>) |
| `openManager / callback@100 / callback@100` | function | [100](<../../public/agents.js#L100>) |
| `manager.querySelector(".ag-profile-list").onclick` | function | [101](<../../public/agents.js#L101>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@105` | function | [105](<../../public/agents.js#L105>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@106` | function | [106](<../../public/agents.js#L106>) |
| `manager.querySelector(".ag-profile-list").onclick / callback@106 / callback@112` | function | [112](<../../public/agents.js#L112>) |
| `manager.querySelector("form").onsubmit` | function | [123](<../../public/agents.js#L123>) |
| `manager.querySelector("form").onsubmit / callback@126` | function | [126](<../../public/agents.js#L126>) |
| `callback@2 / callback@139` | function | [139](<../../public/agents.js#L139>) |
| `callback@2 / callback@139 / callback@145` | function | [145](<../../public/agents.js#L145>) |
| `callback@2 / callback@139 / callback@146` | function | [146](<../../public/agents.js#L146>) |

## public/chat_identity.js

浏览器页面、交互与展示；125 行；[打开文件](<../../public/chat_identity.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/chat_identity.js#L2>) |
| `requestId` | function | [4](<../../public/chat_identity.js#L4>) |
| `keys` | function | [8](<../../public/chat_identity.js#L8>) |
| `dedupe` | function | [20](<../../public/chat_identity.js#L20>) |
| `dedupe / callback@22` | function | [22](<../../public/chat_identity.js#L22>) |
| `dedupe / callback@22 / callback@28` | function | [28](<../../public/chat_identity.js#L28>) |
| `dedupe / callback@22 / callback@35` | function | [35](<../../public/chat_identity.js#L35>) |
| `dedupe / callback@22 / callback@36` | function | [36](<../../public/chat_identity.js#L36>) |
| `contains` | function | [40](<../../public/chat_identity.js#L40>) |
| `contains / callback@42` | function | [42](<../../public/chat_identity.js#L42>) |
| `contains / callback@42 / callback@43` | function | [43](<../../public/chat_identity.js#L43>) |
| `stepKeys` | function | [46](<../../public/chat_identity.js#L46>) |
| `dedupeProcess` | function | [56](<../../public/chat_identity.js#L56>) |
| `dedupeProcess / callback@58` | function | [58](<../../public/chat_identity.js#L58>) |
| `dedupeProcess / callback@58 / callback@62` | function | [62](<../../public/chat_identity.js#L62>) |
| `dedupeProcess / callback@58 / callback@62 / callback@64` | function | [64](<../../public/chat_identity.js#L64>) |
| `dedupeProcess / callback@58 / callback@62 / callback@78` | function | [78](<../../public/chat_identity.js#L78>) |
| `dedupeProcess / callback@58 / callback@82` | function | [82](<../../public/chat_identity.js#L82>) |
| `dedupeProcess / callback@58 / callback@82` | function | [82](<../../public/chat_identity.js#L82>) |
| `dedupeProcess / callback@58 / callback@84` | function | [84](<../../public/chat_identity.js#L84>) |
| `placeProcessBeforeReply` | function | [90](<../../public/chat_identity.js#L90>) |
| `placeProcessBeforeReply / callback@92` | function | [92](<../../public/chat_identity.js#L92>) |
| `placeProcessBeforeReply / callback@93` | function | [93](<../../public/chat_identity.js#L93>) |
| `alignProcessMessages` | function | [98](<../../public/chat_identity.js#L98>) |
| `alignProcessMessages / callback@105` | function | [105](<../../public/chat_identity.js#L105>) |

## public/cmn-viz.html

浏览器页面、交互与展示；941 行；[打开文件](<../../public/cmn-viz.html#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `initGraph` | function | [411](<../../public/cmn-viz.html#L411>) |
| `initGraph / callback@430` | function | [430](<../../public/cmn-viz.html#L430>) |
| `initGraph / callback@441` | function | [441](<../../public/cmn-viz.html#L441>) |
| `initGraph / callback@444` | function | [444](<../../public/cmn-viz.html#L444>) |
| `initGraph / callback@447` | function | [447](<../../public/cmn-viz.html#L447>) |
| `updateZoomDisplay` | function | [450](<../../public/cmn-viz.html#L450>) |
| `dagreLayout` | function | [457](<../../public/cmn-viz.html#L457>) |
| `dagreLayout / callback@460` | function | [460](<../../public/cmn-viz.html#L460>) |
| `dagreLayout / callback@462` | function | [462](<../../public/cmn-viz.html#L462>) |
| `dagreLayout / callback@465` | function | [465](<../../public/cmn-viz.html#L465>) |
| `dagreLayout / callback@471` | function | [471](<../../public/cmn-viz.html#L471>) |
| `renderGraph` | function | [478](<../../public/cmn-viz.html#L478>) |
| `renderGraph / callback@492` | function | [492](<../../public/cmn-viz.html#L492>) |
| `renderGraph / callback@495` | function | [495](<../../public/cmn-viz.html#L495>) |
| `renderGraph / callback@530` | function | [530](<../../public/cmn-viz.html#L530>) |
| `renderGraph / callback@577` | function | [577](<../../public/cmn-viz.html#L577>) |
| `wrapText` | function | [583](<../../public/cmn-viz.html#L583>) |
| `showDetail` | function | [603](<../../public/cmn-viz.html#L603>) |
| `hideDetail` | function | [654](<../../public/cmn-viz.html#L654>) |
| `escapeHtml` | function | [659](<../../public/cmn-viz.html#L659>) |
| `escapeHtml / callback@661` | function | [661](<../../public/cmn-viz.html#L661>) |
| `formatTs` | function | [663](<../../public/cmn-viz.html#L663>) |
| `loadView` | function | [669](<../../public/cmn-viz.html#L669>) |
| `loadView / callback@671` | function | [671](<../../public/cmn-viz.html#L671>) |
| `showLoading` | function | [718](<../../public/cmn-viz.html#L718>) |
| `updateStatus` | function | [722](<../../public/cmn-viz.html#L722>) |
| `renderNetworkLegend` | function | [727](<../../public/cmn-viz.html#L727>) |
| `renderRelationsLegend` | function | [739](<../../public/cmn-viz.html#L739>) |
| `renderRelationsLegend / callback@741` | function | [741](<../../public/cmn-viz.html#L741>) |
| `renderPyramidLegend` | function | [752](<../../public/cmn-viz.html#L752>) |
| `renderSidebar` | function | [762](<../../public/cmn-viz.html#L762>) |
| `loadFileList` | function | [834](<../../public/cmn-viz.html#L834>) |
| `loadFileList / callback@843` | function | [843](<../../public/cmn-viz.html#L843>) |
| `loadFileList / callback@857` | function | [857](<../../public/cmn-viz.html#L857>) |
| `loadFileList / callback@857 / callback@858` | function | [858](<../../public/cmn-viz.html#L858>) |
| `loadFileList / callback@857 / callback@858 / callback@860` | function | [860](<../../public/cmn-viz.html#L860>) |
| `callback@871` | function | [871](<../../public/cmn-viz.html#L871>) |
| `callback@871 / callback@877` | function | [877](<../../public/cmn-viz.html#L877>) |
| `callback@891` | function | [891](<../../public/cmn-viz.html#L891>) |
| `callback@899` | function | [899](<../../public/cmn-viz.html#L899>) |
| `callback@904` | function | [904](<../../public/cmn-viz.html#L904>) |
| `callback@909` | function | [909](<../../public/cmn-viz.html#L909>) |
| `callback@914` | function | [914](<../../public/cmn-viz.html#L914>) |
| `callback@922` | function | [922](<../../public/cmn-viz.html#L922>) |
| `callback@930` | function | [930](<../../public/cmn-viz.html#L930>) |
| `callback@930 / callback@932` | function | [932](<../../public/cmn-viz.html#L932>) |

## public/collaboration.js

浏览器页面、交互与展示；275 行；[打开文件](<../../public/collaboration.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/collaboration.js#L2>) |
| `esc` | function | [4](<../../public/collaboration.js#L4>) |
| `esc / callback@5` | function | [5](<../../public/collaboration.js#L5>) |
| `current` | function | [6](<../../public/collaboration.js#L6>) |
| `readDismissals` | function | [11](<../../public/collaboration.js#L11>) |
| `readDismissals / callback@15` | function | [15](<../../public/collaboration.js#L15>) |
| `dismissalId` | function | [19](<../../public/collaboration.js#L19>) |
| `isDismissed` | function | [20](<../../public/collaboration.js#L20>) |
| `api` | function | [38](<../../public/collaboration.js#L38>) |
| `show` | function | [45](<../../public/collaboration.js#L45>) |
| `show / callback@49` | function | [49](<../../public/collaboration.js#L49>) |
| `switchView` | function | [51](<../../public/collaboration.js#L51>) |
| `card` | function | [58](<../../public/collaboration.js#L58>) |
| `renderSnapshot` | function | [67](<../../public/collaboration.js#L67>) |
| `renderSnapshot / callback@76` | function | [76](<../../public/collaboration.js#L76>) |
| `renderSnapshot / callback@99` | function | [99](<../../public/collaboration.js#L99>) |
| `refresh` | function | [108](<../../public/collaboration.js#L108>) |
| `setDismissed` | function | [122](<../../public/collaboration.js#L122>) |
| `setDismissed / callback@123` | function | [123](<../../public/collaboration.js#L123>) |
| `openConversation` | function | [135](<../../public/collaboration.js#L135>) |
| `continueHere` | function | [140](<../../public/collaboration.js#L140>) |
| `continueHere / callback@146` | function | [146](<../../public/collaboration.js#L146>) |
| `continueHere / callback@148` | function | [148](<../../public/collaboration.js#L148>) |
| `continueHere / callback@150` | function | [150](<../../public/collaboration.js#L150>) |
| `callback@2 / callback@153` | function | [153](<../../public/collaboration.js#L153>) |
| `callback@2 / callback@153 / callback@176` | function | [176](<../../public/collaboration.js#L176>) |
| `renderHistory` | function | [192](<../../public/collaboration.js#L192>) |
| `renderHistory / callback@196` | function | [196](<../../public/collaboration.js#L196>) |
| `renderHistory / callback@200` | function | [200](<../../public/collaboration.js#L200>) |
| `callback@2 / callback@210` | function | [210](<../../public/collaboration.js#L210>) |
| `callback@2 / callback@210 / callback@220` | function | [220](<../../public/collaboration.js#L220>) |
| `button.onclick` | function | [229](<../../public/collaboration.js#L229>) |
| `button.onclick / callback@237` | function | [237](<../../public/collaboration.js#L237>) |
| `button.onclick / callback@242` | function | [242](<../../public/collaboration.js#L242>) |
| `dialog.querySelector("[data-close]").onclick` | function | [247](<../../public/collaboration.js#L247>) |
| `form.onsubmit` | function | [250](<../../public/collaboration.js#L250>) |
| `callback@2 / callback@266` | function | [266](<../../public/collaboration.js#L266>) |
| `callback@2 / callback@272` | function | [272](<../../public/collaboration.js#L272>) |

## public/companion-sidebar.js

浏览器页面、交互与展示；217 行；[打开文件](<../../public/companion-sidebar.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/companion-sidebar.js#L2>) |
| `escape` | function | [18](<../../public/companion-sidebar.js#L18>) |
| `escape / callback@19` | function | [19](<../../public/companion-sidebar.js#L19>) |
| `icon` | function | [20](<../../public/companion-sidebar.js#L20>) |
| `name` | function | [21](<../../public/companion-sidebar.js#L21>) |
| `label` | function | [22](<../../public/companion-sidebar.js#L22>) |
| `save` | function | [31](<../../public/companion-sidebar.js#L31>) |
| `groupTopics` | function | [33](<../../public/companion-sidebar.js#L33>) |
| `groupTopics / callback@34` | function | [34](<../../public/companion-sidebar.js#L34>) |
| `order` | function | [41](<../../public/companion-sidebar.js#L41>) |
| `order / callback@41` | function | [41](<../../public/companion-sidebar.js#L41>) |
| `groupTopics / callback@42` | function | [42](<../../public/companion-sidebar.js#L42>) |
| `groupTopics / callback@42` | function | [42](<../../public/companion-sidebar.js#L42>) |
| `rerender` | function | [46](<../../public/companion-sidebar.js#L46>) |
| `refreshProfiles` | function | [54](<../../public/companion-sidebar.js#L54>) |
| `sectionTitle` | function | [65](<../../public/companion-sidebar.js#L65>) |
| `render` | function | [71](<../../public/companion-sidebar.js#L71>) |
| `render / callback@74` | function | [74](<../../public/companion-sidebar.js#L74>) |
| `render / callback@88` | function | [88](<../../public/companion-sidebar.js#L88>) |
| `render / callback@103` | function | [103](<../../public/companion-sidebar.js#L103>) |
| `render / callback@143` | function | [143](<../../public/companion-sidebar.js#L143>) |
| `render / callback@162` | function | [162](<../../public/companion-sidebar.js#L162>) |
| `handleAction` | function | [166](<../../public/companion-sidebar.js#L166>) |
| `welcomeHTML` | function | [190](<../../public/companion-sidebar.js#L190>) |
| `welcomeHTML / callback@192` | function | [192](<../../public/companion-sidebar.js#L192>) |
| `welcomeHTML / callback@192` | function | [192](<../../public/companion-sidebar.js#L192>) |
| `welcomeHTML / callback@198` | function | [198](<../../public/companion-sidebar.js#L198>) |
| `callback@2 / callback@203` | function | [203](<../../public/companion-sidebar.js#L203>) |

## public/index.html

浏览器页面、交互与展示；10968 行；[打开文件](<../../public/index.html#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `getTheme` | function | [6](<../../public/index.html#L6>) |
| `syncFrameColor` | function | [71](<../../public/index.html#L71>) |
| `syncFrameColor / callback@81` | function | [81](<../../public/index.html#L81>) |
| `setTheme` | function | [85](<../../public/index.html#L85>) |
| `callback@1493` | function | [1493](<../../public/index.html#L1493>) |
| `_notifyKeyErr` | function | [1499](<../../public/index.html#L1499>) |
| `_notifyKeyErr / callback@1503` | function | [1503](<../../public/index.html#L1503>) |
| `_notifyNetErr` | function | [1505](<../../public/index.html#L1505>) |
| `_notifyNetErr / callback@1509` | function | [1509](<../../public/index.html#L1509>) |
| `_b64ToBytes` | function | [1547](<../../public/index.html#L1547>) |
| `_bytesToB64` | function | [1554](<../../public/index.html#L1554>) |
| `_decrypt` | function | [1564](<../../public/index.html#L1564>) |
| `_encrypt` | function | [1574](<../../public/index.html#L1574>) |
| `_refreshKeyFromLS` | function | [1586](<../../public/index.html#L1586>) |
| `_wrapResp` | function | [1598](<../../public/index.html#L1598>) |
| `window.fetch` | function | [1617](<../../public/index.html#L1617>) |
| `window.fetch / callback@1632` | function | [1632](<../../public/index.html#L1632>) |
| `window.fetch / callback@1632 / callback@1637` | function | [1637](<../../public/index.html#L1637>) |
| `window.fetch / callback@1632 / callback@1638` | function | [1638](<../../public/index.html#L1638>) |
| `window.fetch / callback@1644` | function | [1644](<../../public/index.html#L1644>) |
| `window.fetch / callback@1645` | function | [1645](<../../public/index.html#L1645>) |
| `callback@1658` | function | [1658](<../../public/index.html#L1658>) |
| `callback@1659` | function | [1659](<../../public/index.html#L1659>) |
| `saveMemCache` | function | [1664](<../../public/index.html#L1664>) |
| `loadMemCache` | function | [1665](<../../public/index.html#L1665>) |
| `_slimForCache` | function | [1669](<../../public/index.html#L1669>) |
| `_slimForCache / callback@1670` | function | [1670](<../../public/index.html#L1670>) |
| `_slimForCache / callback@1670 / callback@1675` | function | [1675](<../../public/index.html#L1675>) |
| `saveCache` | function | [1682](<../../public/index.html#L1682>) |
| `saveDraft` | function | [1687](<../../public/index.html#L1687>) |
| `loadDraft` | function | [1696](<../../public/index.html#L1696>) |
| `restoreDraft` | function | [1705](<../../public/index.html#L1705>) |
| `restoreScroll` | function | [1716](<../../public/index.html#L1716>) |
| `restoreScroll / callback@1723` | function | [1723](<../../public/index.html#L1723>) |
| `loadCache` | function | [1727](<../../public/index.html#L1727>) |
| `restorePagingFromCache` | function | [1729](<../../public/index.html#L1729>) |
| `cacheFresh` | function | [1730](<../../public/index.html#L1730>) |
| `dropCache` | function | [1731](<../../public/index.html#L1731>) |
| `dropTopicCache` | function | [1732](<../../public/index.html#L1732>) |
| `pruneCache` | function | [1734](<../../public/index.html#L1734>) |
| `initDom` | function | [1735](<../../public/index.html#L1735>) |
| `setBal` | function | [1760](<../../public/index.html#L1760>) |
| `updateBalance` | function | [1765](<../../public/index.html#L1765>) |
| `toggleBannerHidden` | function | [1790](<../../public/index.html#L1790>) |
| `toggleBannerHidden / callback@1792` | function | [1792](<../../public/index.html#L1792>) |
| `normMode` | function | [1800](<../../public/index.html#L1800>) |
| `setBalMode` | function | [1802](<../../public/index.html#L1802>) |
| `setBalMode / callback@1807` | function | [1807](<../../public/index.html#L1807>) |
| `setBalMode / callback@1809` | function | [1809](<../../public/index.html#L1809>) |
| `setBalMode / callback@1809` | function | [1809](<../../public/index.html#L1809>) |
| `applyBalMode` | function | [1811](<../../public/index.html#L1811>) |
| `setWmMode` | function | [1817](<../../public/index.html#L1817>) |
| `applyWmMode` | function | [1823](<../../public/index.html#L1823>) |
| `loadTopbarModes` | function | [1832](<../../public/index.html#L1832>) |
| `updateBalanceBanner` | function | [1843](<../../public/index.html#L1843>) |
| `updateCost` | function | [1871](<../../public/index.html#L1871>) |
| `updateToken` | function | [1880](<../../public/index.html#L1880>) |
| `tokenDisplay.onclick` | function | [1884](<../../public/index.html#L1884>) |
| `showReqModal` | function | [1893](<../../public/index.html#L1893>) |
| `showReqModal / callback@1900` | function | [1900](<../../public/index.html#L1900>) |
| `showReqModal / callback@1901` | function | [1901](<../../public/index.html#L1901>) |
| `showReqModal / callback@1902` | function | [1902](<../../public/index.html#L1902>) |
| `closeReqModal` | function | [1904](<../../public/index.html#L1904>) |
| `copyReqBody` | function | [1909](<../../public/index.html#L1909>) |
| `copyReqBody / callback@1913` | function | [1913](<../../public/index.html#L1913>) |
| `copyReqBody / callback@1913 / callback@1915` | function | [1915](<../../public/index.html#L1915>) |
| `copyReqBody / callback@1916` | function | [1916](<../../public/index.html#L1916>) |
| `setSt` | function | [1920](<../../public/index.html#L1920>) |
| `pad2` | function | [1932](<../../public/index.html#L1932>) |
| `ts` | function | [1933](<../../public/index.html#L1933>) |
| `_legacyCopy` | function | [1936](<../../public/index.html#L1936>) |
| `copyProcThinking` | function | [1945](<../../public/index.html#L1945>) |
| `copyProcThinking / callback@1946` | function | [1946](<../../public/index.html#L1946>) |
| `copyProcThinking / callback@1955` | function | [1955](<../../public/index.html#L1955>) |
| `copyProcThinking / callback@1955` | function | [1955](<../../public/index.html#L1955>) |
| `copyProcThinking / callback@1956` | function | [1956](<../../public/index.html#L1956>) |
| `copyProcThinking / callback@1956` | function | [1956](<../../public/index.html#L1956>) |
| `copyProcThinking / callback@1962` | function | [1962](<../../public/index.html#L1962>) |
| `copyProcThinking / callback@1964` | function | [1964](<../../public/index.html#L1964>) |
| `copyProcThinking / callback@1985` | function | [1985](<../../public/index.html#L1985>) |
| `copyMsg` | function | [1988](<../../public/index.html#L1988>) |
| `done` | function | [1993](<../../public/index.html#L1993>) |
| `done / callback@1993` | function | [1993](<../../public/index.html#L1993>) |
| `copyMsg / callback@1994` | function | [1994](<../../public/index.html#L1994>) |
| `fmt` | function | [1998](<../../public/index.html#L1998>) |
| `fmt / callback@2003` | function | [2003](<../../public/index.html#L2003>) |
| `fmtThink` | function | [2013](<../../public/index.html#L2013>) |
| `closeSidebar` | function | [2020](<../../public/index.html#L2020>) |
| `openSidebar` | function | [2021](<../../public/index.html#L2021>) |
| `setSidebarOpen` | function | [2022](<../../public/index.html#L2022>) |
| `setSidebarOpen / callback@2023` | function | [2023](<../../public/index.html#L2023>) |
| `setSidebarOpen / callback@2035` | function | [2035](<../../public/index.html#L2035>) |
| `setSidebarOpen / callback@2035 / callback@2035` | function | [2035](<../../public/index.html#L2035>) |
| `toggleSidebar` | function | [2037](<../../public/index.html#L2037>) |
| `syncWorkingDots` | function | [2042](<../../public/index.html#L2042>) |
| `syncWorkingDots / callback@2047` | function | [2047](<../../public/index.html#L2047>) |
| `ssInit` | function | [2063](<../../public/index.html#L2063>) |
| `ssInit / callback@2068` | function | [2068](<../../public/index.html#L2068>) |
| `ssInit / callback@2068 / callback@2073` | function | [2073](<../../public/index.html#L2073>) |
| `ssInit / callback@2075` | function | [2075](<../../public/index.html#L2075>) |
| `ssInit / callback@2080` | function | [2080](<../../public/index.html#L2080>) |
| `ssClear` | function | [2083](<../../public/index.html#L2083>) |
| `ssExit` | function | [2088](<../../public/index.html#L2088>) |
| `ssStatus` | function | [2094](<../../public/index.html#L2094>) |
| `ssRun` | function | [2096](<../../public/index.html#L2096>) |
| `ssHighlight` | function | [2114](<../../public/index.html#L2114>) |
| `_renderSearchResults` | function | [2129](<../../public/index.html#L2129>) |
| `_renderSearchResults / callback@2150` | function | [2150](<../../public/index.html#L2150>) |
| `_renderSearchResults / callback@2154` | function | [2154](<../../public/index.html#L2154>) |
| `item.onclick` | function | [2155](<../../public/index.html#L2155>) |
| `ssGoto` | function | [2165](<../../public/index.html#L2165>) |
| `ssScrollToMsg` | function | [2171](<../../public/index.html#L2171>) |
| `ssScrollToMsg / callback@2176` | function | [2176](<../../public/index.html#L2176>) |
| `ssScrollToMsg / callback@2176 / callback@2176` | function | [2176](<../../public/index.html#L2176>) |
| `ssScrollToMsg / callback@2180` | function | [2180](<../../public/index.html#L2180>) |
| `ssScrollToMsg / callback@2180 / callback@2180` | function | [2180](<../../public/index.html#L2180>) |
| `ssFlashByText` | function | [2186](<../../public/index.html#L2186>) |
| `ssFlashByText / callback@2194` | function | [2194](<../../public/index.html#L2194>) |
| `ssFlashByText / callback@2194 / callback@2194` | function | [2194](<../../public/index.html#L2194>) |
| `renderTopics` | function | [2200](<../../public/index.html#L2200>) |
| `createTopicRow` | function | [2213](<../../public/index.html#L2213>) |
| `item.onkeydown` | function | [2225](<../../public/index.html#L2225>) |
| `createTopicRow / callback@2226` | function | [2226](<../../public/index.html#L2226>) |
| `createTopicRow / callback@2226 / callback@2226` | function | [2226](<../../public/index.html#L2226>) |
| `createTopicRow / callback@2246` | function | [2246](<../../public/index.html#L2246>) |
| `actions.querySelector('.act-rename').onclick` | function | [2249](<../../public/index.html#L2249>) |
| `actions.querySelector('.act-delete').onclick` | function | [2250](<../../public/index.html#L2250>) |
| `closeTopicSwipe` | function | [2258](<../../public/index.html#L2258>) |
| `deleteTopicItem` | function | [2266](<../../public/index.html#L2266>) |
| `deleteTopicItem / callback@2267` | function | [2267](<../../public/index.html#L2267>) |
| `deleteTopicItem / callback@2272` | function | [2272](<../../public/index.html#L2272>) |
| `deleteTopicItem / callback@2275` | function | [2275](<../../public/index.html#L2275>) |
| `deleteTopicItem / callback@2284` | function | [2284](<../../public/index.html#L2284>) |
| `deleteTopicItem / callback@2296` | function | [2296](<../../public/index.html#L2296>) |
| `deleteTopicItem / callback@2306` | function | [2306](<../../public/index.html#L2306>) |
| `renameTopicItem` | function | [2319](<../../public/index.html#L2319>) |
| `chatNearBottom` | function | [2334](<../../public/index.html#L2334>) |
| `updateJumpBtn` | function | [2335](<../../public/index.html#L2335>) |
| `jumpBottom` | function | [2336](<../../public/index.html#L2336>) |
| `lazyThink` | function | [2343](<../../public/index.html#L2343>) |
| `lazyThink / callback@2371` | function | [2371](<../../public/index.html#L2371>) |
| `lazyThink / callback@2371` | function | [2371](<../../public/index.html#L2371>) |
| `lazyThink / callback@2383` | function | [2383](<../../public/index.html#L2383>) |
| `smoothBubbleResize` | function | [2395](<../../public/index.html#L2395>) |
| `_renderSig` | function | [2404](<../../public/index.html#L2404>) |
| `render` | function | [2419](<../../public/index.html#L2419>) |
| `render / callback@2453` | function | [2453](<../../public/index.html#L2453>) |
| `render / callback@2453` | function | [2453](<../../public/index.html#L2453>) |
| `render / callback@2456` | function | [2456](<../../public/index.html#L2456>) |
| `_lmr.onclick` | function | [2470](<../../public/index.html#L2470>) |
| `render / callback@2500` | function | [2500](<../../public/index.html#L2500>) |
| `render / callback@2501` | function | [2501](<../../public/index.html#L2501>) |
| `loadTopics` | function | [2570](<../../public/index.html#L2570>) |
| `newTopic` | function | [2598](<../../public/index.html#L2598>) |
| `newTopic / callback@2615` | function | [2615](<../../public/index.html#L2615>) |
| `sameChatView` | function | [2637](<../../public/index.html#L2637>) |
| `switchTopic` | function | [2638](<../../public/index.html#L2638>) |
| `dedupeMsgs` | function | [2749](<../../public/index.html#L2749>) |
| `_loadHintEl` | function | [2755](<../../public/index.html#L2755>) |
| `_loadBegin` | function | [2756](<../../public/index.html#L2756>) |
| `_loadBegin / callback@2769` | function | [2769](<../../public/index.html#L2769>) |
| `_loadEnd` | function | [2776](<../../public/index.html#L2776>) |
| `_loadEnd / callback@2787` | function | [2787](<../../public/index.html#L2787>) |
| `_mapServerMsgs` | function | [2797](<../../public/index.html#L2797>) |
| `_mapServerMsgs / callback@2826` | function | [2826](<../../public/index.html#L2826>) |
| `loadMessages` | function | [2836](<../../public/index.html#L2836>) |
| `loadNewMessages` | function | [2891](<../../public/index.html#L2891>) |
| `_msgChars` | function | [2961](<../../public/index.html#L2961>) |
| `_loadMoreRowHTML` | function | [2963](<../../public/index.html#L2963>) |
| `_syncLoadMoreRow` | function | [2972](<../../public/index.html#L2972>) |
| `loadMoreMessages` | function | [2977](<../../public/index.html#L2977>) |
| `_maybeAutoFill` | function | [3022](<../../public/index.html#L3022>) |
| `_scheduleAutoFill` | function | [3027](<../../public/index.html#L3027>) |
| `setupScrollLoad` | function | [3029](<../../public/index.html#L3029>) |
| `setupScrollLoad / callback@3032` | function | [3032](<../../public/index.html#L3032>) |
| `setupScrollLoad / callback@3032 / callback@3038` | function | [3038](<../../public/index.html#L3038>) |
| `setupScrollLoad / callback@3049` | function | [3049](<../../public/index.html#L3049>) |
| `setupScrollLoad / callback@3054` | function | [3054](<../../public/index.html#L3054>) |
| `_pullEnd` | function | [3063](<../../public/index.html#L3063>) |
| `_pullEnd / callback@3069` | function | [3069](<../../public/index.html#L3069>) |
| `setupScrollLoad / callback@3078` | function | [3078](<../../public/index.html#L3078>) |
| `mid` | function | [3088](<../../public/index.html#L3088>) |
| `makeLiveProc` | function | [3089](<../../public/index.html#L3089>) |
| `applyWorkingData` | function | [3095](<../../public/index.html#L3095>) |
| `applyWorkingData / callback@3103` | function | [3103](<../../public/index.html#L3103>) |
| `renderAskUserCard` | function | [3123](<../../public/index.html#L3123>) |
| `renderAskUserCard / callback@3130` | function | [3130](<../../public/index.html#L3130>) |
| `renderAskUserCard / callback@3157` | function | [3157](<../../public/index.html#L3157>) |
| `renderAskUserCard / callback@3160` | function | [3160](<../../public/index.html#L3160>) |
| `submitAskUserAnswer` | function | [3162](<../../public/index.html#L3162>) |
| `submitAskUserAnswer / callback@3175` | function | [3175](<../../public/index.html#L3175>) |
| `submitAskUserAnswer / callback@3176` | function | [3176](<../../public/index.html#L3176>) |
| `submitAskUserAnswer / callback@3179` | function | [3179](<../../public/index.html#L3179>) |
| `_splitInterMark` | function | [3189](<../../public/index.html#L3189>) |
| `procSummary` | function | [3193](<../../public/index.html#L3193>) |
| `procBodyHTML` | function | [3229](<../../public/index.html#L3229>) |
| `syncLiveThinkBody` | function | [3258](<../../public/index.html#L3258>) |
| `_isAtBottom` | function | [3287](<../../public/index.html#L3287>) |
| `_scrollToBottom` | function | [3290](<../../public/index.html#L3290>) |
| `_bindProcScroll` | function | [3293](<../../public/index.html#L3293>) |
| `handler` | function | [3295](<../../public/index.html#L3295>) |
| `_unbindProcScroll` | function | [3312](<../../public/index.html#L3312>) |
| `updateProcDom` | function | [3321](<../../public/index.html#L3321>) |
| `toggleProc` | function | [3355](<../../public/index.html#L3355>) |
| `_pendingThinkMids` | function | [3403](<../../public/index.html#L3403>) |
| `_ensureProcThinking` | function | [3410](<../../public/index.html#L3410>) |
| `_hydrateOpenProcs` | function | [3434](<../../public/index.html#L3434>) |
| `finalizeLiveProc` | function | [3444](<../../public/index.html#L3444>) |
| `finalizeAllLiveProcs` | function | [3459](<../../public/index.html#L3459>) |
| `cleanupLiveMsgs` | function | [3477](<../../public/index.html#L3477>) |
| `_fixToolStep` | function | [3505](<../../public/index.html#L3505>) |
| `groupProcess` | function | [3514](<../../public/index.html#L3514>) |
| `flush` | function | [3517](<../../public/index.html#L3517>) |
| `isBoundary` | function | [3524](<../../public/index.html#L3524>) |
| `_seenKey` | function | [3558](<../../public/index.html#L3558>) |
| `resendByUid` | function | [3560](<../../public/index.html#L3560>) |
| `tsTopic` | function | [3566](<../../public/index.html#L3566>) |
| `fillEmptySuggestions` | function | [3575](<../../public/index.html#L3575>) |
| `fillEmptySuggestions / callback@3578` | function | [3578](<../../public/index.html#L3578>) |
| `fillEmptySuggestions / callback@3579` | function | [3579](<../../public/index.html#L3579>) |
| `fillEmptySuggestions / callback@3583` | function | [3583](<../../public/index.html#L3583>) |
| `checkAgentActive` | function | [3594](<../../public/index.html#L3594>) |
| `recoverPendingReply` | function | [3603](<../../public/index.html#L3603>) |
| `quitRecovery` | function | [3612](<../../public/index.html#L3612>) |
| `recoverPendingReply / callback@3613` | function | [3613](<../../public/index.html#L3613>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<../../public/index.html#L3645>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<../../public/index.html#L3645>) |
| `recoverPendingReply / callback@3613 / callback@3645` | function | [3645](<../../public/index.html#L3645>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<../../public/index.html#L3646>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<../../public/index.html#L3646>) |
| `recoverPendingReply / callback@3613 / callback@3646` | function | [3646](<../../public/index.html#L3646>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<../../public/index.html#L3647>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<../../public/index.html#L3647>) |
| `recoverPendingReply / callback@3613 / callback@3647` | function | [3647](<../../public/index.html#L3647>) |
| `readFileB64` | function | [3665](<../../public/index.html#L3665>) |
| `readFileB64 / callback@3666` | function | [3666](<../../public/index.html#L3666>) |
| `reader.onload` | function | [3668](<../../public/index.html#L3668>) |
| `reader.onerror` | function | [3669](<../../public/index.html#L3669>) |
| `uploadChatFile` | function | [3674](<../../public/index.html#L3674>) |
| `uploadChatFile / callback@3685` | function | [3685](<../../public/index.html#L3685>) |
| `uploadChatFile / callback@3693` | function | [3693](<../../public/index.html#L3693>) |
| `onFileSelect` | function | [3698](<../../public/index.html#L3698>) |
| `uploadFbFile` | function | [3704](<../../public/index.html#L3704>) |
| `onFbUploadSelect` | function | [3717](<../../public/index.html#L3717>) |
| `dragZoneFor` | function | [3728](<../../public/index.html#L3728>) |
| `updateDropHints` | function | [3736](<../../public/index.html#L3736>) |
| `callback@3741` | function | [3741](<../../public/index.html#L3741>) |
| `callback@3741 / callback@3742` | function | [3742](<../../public/index.html#L3742>) |
| `callback@3748` | function | [3748](<../../public/index.html#L3748>) |
| `callback@3751` | function | [3751](<../../public/index.html#L3751>) |
| `callback@3751 / callback@3761` | function | [3761](<../../public/index.html#L3761>) |
| `callback@3751 / callback@3763` | function | [3763](<../../public/index.html#L3763>) |
| `callback@3769` | function | [3769](<../../public/index.html#L3769>) |
| `callback@3769 / callback@3773` | function | [3773](<../../public/index.html#L3773>) |
| `callback@3769 / callback@3782` | function | [3782](<../../public/index.html#L3782>) |
| `callback@3769 / callback@3790` | function | [3790](<../../public/index.html#L3790>) |
| `callback@3769 / callback@3797` | function | [3797](<../../public/index.html#L3797>) |
| `callback@3769 / callback@3798` | function | [3798](<../../public/index.html#L3798>) |
| `callback@3769 / callback@3804` | function | [3804](<../../public/index.html#L3804>) |
| `callback@3769 / callback@3812` | function | [3812](<../../public/index.html#L3812>) |
| `bMin.onclick` | function | [3818](<../../public/index.html#L3818>) |
| `bClose.onclick` | function | [3820](<../../public/index.html#L3820>) |
| `_syncMaxIcon` | function | [3822](<../../public/index.html#L3822>) |
| `winToggleMax` | function | [3829](<../../public/index.html#L3829>) |
| `uploadFile` | function | [3833](<../../public/index.html#L3833>) |
| `attachVisionHintHtml` | function | [3846](<../../public/index.html#L3846>) |
| `renderAttachPreview` | function | [3866](<../../public/index.html#L3866>) |
| `removeAttach` | function | [3882](<../../public/index.html#L3882>) |
| `resendMsg` | function | [3884](<../../public/index.html#L3884>) |
| `resendMsg / callback@3901` | function | [3901](<../../public/index.html#L3901>) |
| `_doSendInner` | function | [3905](<../../public/index.html#L3905>) |
| `ownsSendView` | function | [3916](<../../public/index.html#L3916>) |
| `_doSendInner / callback@3921` | function | [3921](<../../public/index.html#L3921>) |
| `_doSendInner / callback@3940` | function | [3940](<../../public/index.html#L3940>) |
| `_doSendInner / callback@3963` | function | [3963](<../../public/index.html#L3963>) |
| `_doSendInner / callback@3984` | function | [3984](<../../public/index.html#L3984>) |
| `_doSendInner / callback@4009` | function | [4009](<../../public/index.html#L4009>) |
| `_doSendInner / callback@4009` | function | [4009](<../../public/index.html#L4009>) |
| `_doSendInner / callback@4009` | function | [4009](<../../public/index.html#L4009>) |
| `_doSendInner / callback@4010` | function | [4010](<../../public/index.html#L4010>) |
| `_doSendInner / callback@4010` | function | [4010](<../../public/index.html#L4010>) |
| `_doSendInner / callback@4010` | function | [4010](<../../public/index.html#L4010>) |
| `_doSendInner / callback@4064` | function | [4064](<../../public/index.html#L4064>) |
| `_doSendInner / callback@4065` | function | [4065](<../../public/index.html#L4065>) |
| `_doSendInner / callback@4073` | function | [4073](<../../public/index.html#L4073>) |
| `_doSendInner / callback@4073` | function | [4073](<../../public/index.html#L4073>) |
| `_doSendInner / callback@4073` | function | [4073](<../../public/index.html#L4073>) |
| `_doSendInner / callback@4074` | function | [4074](<../../public/index.html#L4074>) |
| `_doSendInner / callback@4074` | function | [4074](<../../public/index.html#L4074>) |
| `_doSendInner / callback@4074` | function | [4074](<../../public/index.html#L4074>) |
| `_doSendInner / callback@4075` | function | [4075](<../../public/index.html#L4075>) |
| `_doSendInner / callback@4075` | function | [4075](<../../public/index.html#L4075>) |
| `_doSendInner / callback@4075` | function | [4075](<../../public/index.html#L4075>) |
| `_setBtnStopping` | function | [4190](<../../public/index.html#L4190>) |
| `_setBtnSending` | function | [4197](<../../public/index.html#L4197>) |
| `toggleSend` | function | [4204](<../../public/index.html#L4204>) |
| `stopThinking` | function | [4212](<../../public/index.html#L4212>) |
| `doSend` | function | [4224](<../../public/index.html#L4224>) |
| `window.onKey` | function | [4248](<../../public/index.html#L4248>) |
| `callback@4257` | function | [4257](<../../public/index.html#L4257>) |
| `callback@4257 / callback@4259` | function | [4259](<../../public/index.html#L4259>) |
| `callback@4257 / callback@4267` | function | [4267](<../../public/index.html#L4267>) |
| `callback@4257 / callback@4283` | function | [4283](<../../public/index.html#L4283>) |
| `callback@4257 / callback@4297` | function | [4297](<../../public/index.html#L4297>) |
| `callback@4257 / callback@4302` | function | [4302](<../../public/index.html#L4302>) |
| `sidebarOpen` | function | [4313](<../../public/index.html#L4313>) |
| `callback@4314` | function | [4314](<../../public/index.html#L4314>) |
| `callback@4321` | function | [4321](<../../public/index.html#L4321>) |
| `callback@4390` | function | [4390](<../../public/index.html#L4390>) |
| `callback@4390 / callback@4408` | function | [4408](<../../public/index.html#L4408>) |
| `callback@4390 / callback@4417` | function | [4417](<../../public/index.html#L4417>) |
| `callback@4390 / callback@4417 / callback@4421` | function | [4421](<../../public/index.html#L4421>) |
| `callback@4390 / callback@4426` | function | [4426](<../../public/index.html#L4426>) |
| `callback@4452` | function | [4452](<../../public/index.html#L4452>) |
| `_fbSvg` | function | [4475](<../../public/index.html#L4475>) |
| `fileTypeIcon` | function | [4478](<../../public/index.html#L4478>) |
| `syncFbBtn` | function | [4492](<../../public/index.html#L4492>) |
| `updateFbLayout` | function | [4494](<../../public/index.html#L4494>) |
| `toggleFileBrowser` | function | [4507](<../../public/index.html#L4507>) |
| `openFileBrowser` | function | [4508](<../../public/index.html#L4508>) |
| `closeFileBrowser` | function | [4529](<../../public/index.html#L4529>) |
| `closeFileBrowser / callback@4549` | function | [4549](<../../public/index.html#L4549>) |
| `loadWorkspaceFiles` | function | [4557](<../../public/index.html#L4557>) |
| `loadWorkspaceFiles / callback@4568` | function | [4568](<../../public/index.html#L4568>) |
| `loadWorkspaceFiles / callback@4570` | function | [4570](<../../public/index.html#L4570>) |
| `renderFileBrowser` | function | [4573](<../../public/index.html#L4573>) |
| `renderFileBrowser / callback@4601` | function | [4601](<../../public/index.html#L4601>) |
| `navigateToDir` | function | [4674](<../../public/index.html#L4674>) |
| `navigateToWorkspace` | function | [4679](<../../public/index.html#L4679>) |
| `navigateBack` | function | [4683](<../../public/index.html#L4683>) |
| `toggleFileSelection` | function | [4694](<../../public/index.html#L4694>) |
| `updateFileSelectionUI` | function | [4701](<../../public/index.html#L4701>) |
| `updateFileSelectionUI / callback@4702` | function | [4702](<../../public/index.html#L4702>) |
| `fbFullPath` | function | [4730](<../../public/index.html#L4730>) |
| `clearFileSelection` | function | [4734](<../../public/index.html#L4734>) |
| `deleteMissionFile` | function | [4739](<../../public/index.html#L4739>) |
| `deleteMissionFile / callback@4743` | function | [4743](<../../public/index.html#L4743>) |
| `deleteMissionFile / callback@4744` | function | [4744](<../../public/index.html#L4744>) |
| `deleteMissionFile / callback@4745` | function | [4745](<../../public/index.html#L4745>) |
| `xferFmtB` | function | [4751](<../../public/index.html#L4751>) |
| `xferPctText` | function | [4752](<../../public/index.html#L4752>) |
| `xferAdd` | function | [4759](<../../public/index.html#L4759>) |
| `runXfer` | function | [4765](<../../public/index.html#L4765>) |
| `done` | function | [4771](<../../public/index.html#L4771>) |
| `xferRunUpload` | function | [4778](<../../public/index.html#L4778>) |
| `reader.onerror` | function | [4780](<../../public/index.html#L4780>) |
| `reader.onload` | function | [4781](<../../public/index.html#L4781>) |
| `reader.onload / callback@4787` | function | [4787](<../../public/index.html#L4787>) |
| `xhr.upload.onprogress` | function | [4792](<../../public/index.html#L4792>) |
| `xhr.onload` | function | [4795](<../../public/index.html#L4795>) |
| `xhr.onload / callback@4798` | function | [4798](<../../public/index.html#L4798>) |
| `xhr.onload / callback@4800` | function | [4800](<../../public/index.html#L4800>) |
| `xhr.onerror` | function | [4812](<../../public/index.html#L4812>) |
| `reader.onload / callback@4814` | function | [4814](<../../public/index.html#L4814>) |
| `xferRunDownload` | function | [4818](<../../public/index.html#L4818>) |
| `xferRunDownload / callback@4819` | function | [4819](<../../public/index.html#L4819>) |
| `pump` | function | [4824](<../../public/index.html#L4824>) |
| `pump / callback@4825` | function | [4825](<../../public/index.html#L4825>) |
| `xferRunDownload / callback@4834` | function | [4834](<../../public/index.html#L4834>) |
| `xferRunDownload / callback@4834 / callback@4838` | function | [4838](<../../public/index.html#L4838>) |
| `xferRunDownload / callback@4840` | function | [4840](<../../public/index.html#L4840>) |
| `xferRetry` | function | [4842](<../../public/index.html#L4842>) |
| `xferClearDone` | function | [4846](<../../public/index.html#L4846>) |
| `xferClearDone / callback@4847` | function | [4847](<../../public/index.html#L4847>) |
| `toggleXferPanel` | function | [4850](<../../public/index.html#L4850>) |
| `renderXferBar` | function | [4858](<../../public/index.html#L4858>) |
| `renderXfer` | function | [4864](<../../public/index.html#L4864>) |
| `wpIsWeb` | function | [4908](<../../public/index.html#L4908>) |
| `wpHostOf` | function | [4909](<../../public/index.html#L4909>) |
| `wpOriginOf` | function | [4910](<../../public/index.html#L4910>) |
| `wpPathOf` | function | [4911](<../../public/index.html#L4911>) |
| `wpEl` | function | [4914](<../../public/index.html#L4914>) |
| `wpSetHead` | function | [4917](<../../public/index.html#L4917>) |
| `wpGeom` | function | [4926](<../../public/index.html#L4926>) |
| `wpSaveGeom` | function | [4938](<../../public/index.html#L4938>) |
| `wpClamp` | function | [4939](<../../public/index.html#L4939>) |
| `wpApplyGeom` | function | [4949](<../../public/index.html#L4949>) |
| `wpInitPip` | function | [4957](<../../public/index.html#L4957>) |
| `down` | function | [4962](<../../public/index.html#L4962>) |
| `wpInitPip / callback@4970` | function | [4970](<../../public/index.html#L4970>) |
| `wpInitPip / callback@4974` | function | [4974](<../../public/index.html#L4974>) |
| `wpInitPip / callback@4975` | function | [4975](<../../public/index.html#L4975>) |
| `wpInitPip / callback@4984` | function | [4984](<../../public/index.html#L4984>) |
| `wpInitPip / callback@4990` | function | [4990](<../../public/index.html#L4990>) |
| `wpInitPip / callback@4991` | function | [4991](<../../public/index.html#L4991>) |
| `wpTick` | function | [4999](<../../public/index.html#L4999>) |
| `wpStopTimers` | function | [5003](<../../public/index.html#L5003>) |
| `wpShowState` | function | [5007](<../../public/index.html#L5007>) |
| `wpLoad` | function | [5049](<../../public/index.html#L5049>) |
| `fr.onload` | function | [5062](<../../public/index.html#L5062>) |
| `wpLoad / callback@5063` | function | [5063](<../../public/index.html#L5063>) |
| `openWebPip` | function | [5070](<../../public/index.html#L5070>) |
| `openWebPip / callback@5086` | function | [5086](<../../public/index.html#L5086>) |
| `openWebPip / callback@5087` | function | [5087](<../../public/index.html#L5087>) |
| `openWebPip / callback@5092` | function | [5092](<../../public/index.html#L5092>) |
| `wpMinimize` | function | [5096](<../../public/index.html#L5096>) |
| `closeWebPip` | function | [5102](<../../public/index.html#L5102>) |
| `wpChipClose` | function | [5111](<../../public/index.html#L5111>) |
| `wpAct` | function | [5113](<../../public/index.html#L5113>) |
| `wpOpenExternal` | function | [5120](<../../public/index.html#L5120>) |
| `wpOpenWindow` | function | [5130](<../../public/index.html#L5130>) |
| `callback@5138` | function | [5138](<../../public/index.html#L5138>) |
| `fvExt` | function | [5161](<../../public/index.html#L5161>) |
| `fvKind` | function | [5162](<../../public/index.html#L5162>) |
| `fvUrl` | function | [5171](<../../public/index.html#L5171>) |
| `fvFind` | function | [5175](<../../public/index.html#L5175>) |
| `openImgLightbox` | function | [5176](<../../public/index.html#L5176>) |
| `closeImgLightbox` | function | [5182](<../../public/index.html#L5182>) |
| `fvIsOpen` | function | [5183](<../../public/index.html#L5183>) |
| `openViewerByIdx` | function | [5184](<../../public/index.html#L5184>) |
| `closeViewer` | function | [5193](<../../public/index.html#L5193>) |
| `fvPrev` | function | [5199](<../../public/index.html#L5199>) |
| `fvNext` | function | [5200](<../../public/index.html#L5200>) |
| `fvDownload` | function | [5201](<../../public/index.html#L5201>) |
| `fvRender` | function | [5206](<../../public/index.html#L5206>) |
| `fvRender / callback@5227` | function | [5227](<../../public/index.html#L5227>) |
| `fvRender / callback@5227` | function | [5227](<../../public/index.html#L5227>) |
| `fvRender / callback@5232` | function | [5232](<../../public/index.html#L5232>) |
| `_assetTime` | function | [5246](<../../public/index.html#L5246>) |
| `p` | function | [5246](<../../public/index.html#L5246>) |
| `toggleAssetView` | function | [5247](<../../public/index.html#L5247>) |
| `closeAssetView` | function | [5248](<../../public/index.html#L5248>) |
| `openAssetView` | function | [5256](<../../public/index.html#L5256>) |
| `openAssetView / callback@5267` | function | [5267](<../../public/index.html#L5267>) |
| `openAssetView / callback@5268` | function | [5268](<../../public/index.html#L5268>) |
| `openAssetView / callback@5269` | function | [5269](<../../public/index.html#L5269>) |
| `openAssetView / callback@5269 / callback@5272` | function | [5272](<../../public/index.html#L5272>) |
| `openAssetView / callback@5269 / callback@5273` | function | [5273](<../../public/index.html#L5273>) |
| `openAssetView / callback@5269 / callback@5274` | function | [5274](<../../public/index.html#L5274>) |
| `renderAssetPanel` | function | [5277](<../../public/index.html#L5277>) |
| `renderAssetPanel / callback@5283` | function | [5283](<../../public/index.html#L5283>) |
| `renderAssetPanel / callback@5283 / callback@5287` | function | [5287](<../../public/index.html#L5287>) |
| `openAssetViewerIdx` | function | [5304](<../../public/index.html#L5304>) |
| `fbSelectRange` | function | [5317](<../../public/index.html#L5317>) |
| `fbSelectAll` | function | [5326](<../../public/index.html#L5326>) |
| `downloadSelectedFiles` | function | [5331](<../../public/index.html#L5331>) |
| `deleteSelectedFiles` | function | [5341](<../../public/index.html#L5341>) |
| `deleteSelectedFiles / callback@5343` | function | [5343](<../../public/index.html#L5343>) |
| `deleteSelectedFiles / callback@5347` | function | [5347](<../../public/index.html#L5347>) |
| `deleteSelectedFiles / callback@5347 / callback@5350` | function | [5350](<../../public/index.html#L5350>) |
| `deleteSelectedFiles / callback@5347 / callback@5351` | function | [5351](<../../public/index.html#L5351>) |
| `deleteSelectedFiles / callback@5347 / callback@5356` | function | [5356](<../../public/index.html#L5356>) |
| `finishBatchDelete` | function | [5358](<../../public/index.html#L5358>) |
| `renameSelectedFile` | function | [5365](<../../public/index.html#L5365>) |
| `renameSelectedFile / callback@5371` | function | [5371](<../../public/index.html#L5371>) |
| `renameSelectedFile / callback@5372` | function | [5372](<../../public/index.html#L5372>) |
| `renameSelectedFile / callback@5376` | function | [5376](<../../public/index.html#L5376>) |
| `copySelectedFiles` | function | [5379](<../../public/index.html#L5379>) |
| `copySelectedFiles / callback@5381` | function | [5381](<../../public/index.html#L5381>) |
| `cutSelectedFiles` | function | [5387](<../../public/index.html#L5387>) |
| `cutSelectedFiles / callback@5389` | function | [5389](<../../public/index.html#L5389>) |
| `pasteFiles` | function | [5394](<../../public/index.html#L5394>) |
| `pasteFiles / callback@5401` | function | [5401](<../../public/index.html#L5401>) |
| `pasteFiles / callback@5401 / callback@5413` | function | [5413](<../../public/index.html#L5413>) |
| `pasteFiles / callback@5401 / callback@5414` | function | [5414](<../../public/index.html#L5414>) |
| `pasteFiles / callback@5401 / callback@5419` | function | [5419](<../../public/index.html#L5419>) |
| `finishPaste` | function | [5421](<../../public/index.html#L5421>) |
| `uiDialog` | function | [5435](<../../public/index.html#L5435>) |
| `uiDialog / callback@5438` | function | [5438](<../../public/index.html#L5438>) |
| `uiDialog / callback@5438 / callback@5445` | function | [5445](<../../public/index.html#L5445>) |
| `addLabel` | function | [5457](<../../public/index.html#L5457>) |
| `cancelVal` | function | [5509](<../../public/index.html#L5509>) |
| `done` | function | [5510](<../../public/index.html#L5510>) |
| `done / callback@5515` | function | [5515](<../../public/index.html#L5515>) |
| `okVal` | function | [5519](<../../public/index.html#L5519>) |
| `onKey` | function | [5523](<../../public/index.html#L5523>) |
| `uiDialog / callback@5438 / callback@5533` | function | [5533](<../../public/index.html#L5533>) |
| `uiDialog / callback@5438 / callback@5535` | function | [5535](<../../public/index.html#L5535>) |
| `uiDialog / callback@5438 / callback@5538` | function | [5538](<../../public/index.html#L5538>) |
| `uiDialog / callback@5438 / callback@5538 / callback@5538` | function | [5538](<../../public/index.html#L5538>) |
| `uiDialog / callback@5438 / callback@5540` | function | [5540](<../../public/index.html#L5540>) |
| `uiPrompt` | function | [5546](<../../public/index.html#L5546>) |
| `uiConfirm` | function | [5547](<../../public/index.html#L5547>) |
| `uiSelect` | function | [5548](<../../public/index.html#L5548>) |
| `fbMenuHide` | function | [5551](<../../public/index.html#L5551>) |
| `fbCopyText` | function | [5557](<../../public/index.html#L5557>) |
| `fallback` | function | [5558](<../../public/index.html#L5558>) |
| `fbRevealFile` | function | [5570](<../../public/index.html#L5570>) |
| `fbRevealFile / callback@5572` | function | [5572](<../../public/index.html#L5572>) |
| `fbRevealFile / callback@5573` | function | [5573](<../../public/index.html#L5573>) |
| `fbRevealFile / callback@5577` | function | [5577](<../../public/index.html#L5577>) |
| `fbShowContextMenu` | function | [5580](<../../public/index.html#L5580>) |
| `action` | function | [5596](<../../public/index.html#L5596>) |
| `action` | function | [5597](<../../public/index.html#L5597>) |
| `action` | function | [5606](<../../public/index.html#L5606>) |
| `action` | function | [5607](<../../public/index.html#L5607>) |
| `action` | function | [5608](<../../public/index.html#L5608>) |
| `action` | function | [5609](<../../public/index.html#L5609>) |
| `fbShowContextMenu / callback@5615` | function | [5615](<../../public/index.html#L5615>) |
| `el.onmouseenter` | function | [5620](<../../public/index.html#L5620>) |
| `el.onmouseleave` | function | [5621](<../../public/index.html#L5621>) |
| `openPathPicker` | function | [5631](<../../public/index.html#L5631>) |
| `openPathPicker / callback@5638` | function | [5638](<../../public/index.html#L5638>) |
| `openPathPicker / callback@5638 / callback@5638` | function | [5638](<../../public/index.html#L5638>) |
| `closePathPicker` | function | [5658](<../../public/index.html#L5658>) |
| `closePathPicker / callback@5662` | function | [5662](<../../public/index.html#L5662>) |
| `ppCrumbClick` | function | [5664](<../../public/index.html#L5664>) |
| `loadDir` | function | [5666](<../../public/index.html#L5666>) |
| `loadDir / callback@5676` | function | [5676](<../../public/index.html#L5676>) |
| `loadDir / callback@5678` | function | [5678](<../../public/index.html#L5678>) |
| `renderBreadcrumb` | function | [5681](<../../public/index.html#L5681>) |
| `renderBreadcrumb / callback@5687` | function | [5687](<../../public/index.html#L5687>) |
| `renderPathPicker` | function | [5695](<../../public/index.html#L5695>) |
| `renderPathPicker / callback@5699` | function | [5699](<../../public/index.html#L5699>) |
| `setWorkspace` | function | [5731](<../../public/index.html#L5731>) |
| `setWorkspace / callback@5737` | function | [5737](<../../public/index.html#L5737>) |
| `setWorkspace / callback@5738` | function | [5738](<../../public/index.html#L5738>) |
| `setWorkspace / callback@5739` | function | [5739](<../../public/index.html#L5739>) |
| `callback@5744` | function | [5744](<../../public/index.html#L5744>) |
| `fbPC` | function | [5747](<../../public/index.html#L5747>) |
| `callback@5744 / callback@5748` | function | [5748](<../../public/index.html#L5748>) |
| `callback@5744 / callback@5774` | function | [5774](<../../public/index.html#L5774>) |
| `callback@5744 / callback@5784` | function | [5784](<../../public/index.html#L5784>) |
| `callback@5744 / callback@5796` | function | [5796](<../../public/index.html#L5796>) |
| `cXY` | function | [5799](<../../public/index.html#L5799>) |
| `callback@5744 / callback@5796 / callback@5800` | function | [5800](<../../public/index.html#L5800>) |
| `callback@5744 / callback@5796 / callback@5807` | function | [5807](<../../public/index.html#L5807>) |
| `lend` | function | [5835](<../../public/index.html#L5835>) |
| `lend / callback@5840` | function | [5840](<../../public/index.html#L5840>) |
| `callback@5744 / callback@5848` | function | [5848](<../../public/index.html#L5848>) |
| `isSidebarOpen` | function | [5858](<../../public/index.html#L5858>) |
| `onStart` | function | [5859](<../../public/index.html#L5859>) |
| `onMove` | function | [5875](<../../public/index.html#L5875>) |
| `onEnd` | function | [5900](<../../public/index.html#L5900>) |
| `onEnd / callback@5907` | function | [5907](<../../public/index.html#L5907>) |
| `onEnd / callback@5909` | function | [5909](<../../public/index.html#L5909>) |
| `onCancel` | function | [5914](<../../public/index.html#L5914>) |
| `onCancel / callback@5919` | function | [5919](<../../public/index.html#L5919>) |
| `callback@5932` | function | [5932](<../../public/index.html#L5932>) |
| `callback@5932 / callback@5937` | function | [5937](<../../public/index.html#L5937>) |
| `checkOmpStatus` | function | [5943](<../../public/index.html#L5943>) |
| `loadThemeSettings` | function | [5962](<../../public/index.html#L5962>) |
| `init` | function | [5989](<../../public/index.html#L5989>) |
| `init / callback@6019` | function | [6019](<../../public/index.html#L6019>) |
| `init / callback@6021` | function | [6021](<../../public/index.html#L6021>) |
| `init / callback@6043` | function | [6043](<../../public/index.html#L6043>) |
| `init / callback@6043` | function | [6043](<../../public/index.html#L6043>) |
| `init / callback@6049` | function | [6049](<../../public/index.html#L6049>) |
| `init / callback@6052` | function | [6052](<../../public/index.html#L6052>) |
| `init / callback@6052` | function | [6052](<../../public/index.html#L6052>) |
| `init / callback@6056` | function | [6056](<../../public/index.html#L6056>) |
| `init / callback@6107` | function | [6107](<../../public/index.html#L6107>) |
| `init / callback@6107` | function | [6107](<../../public/index.html#L6107>) |
| `init / callback@6115` | function | [6115](<../../public/index.html#L6115>) |
| `init / callback@6116` | function | [6116](<../../public/index.html#L6116>) |
| `init / callback@6118` | function | [6118](<../../public/index.html#L6118>) |
| `init / callback@6118 / callback@6122` | function | [6122](<../../public/index.html#L6122>) |
| `init / callback@6118 / callback@6122` | function | [6122](<../../public/index.html#L6122>) |
| `init / callback@6118 / callback@6122 / callback@6127` | function | [6127](<../../public/index.html#L6127>) |
| `init / callback@6118 / callback@6122 / callback@6138` | function | [6138](<../../public/index.html#L6138>) |
| `init / callback@6118 / callback@6122 / callback@6142` | function | [6142](<../../public/index.html#L6142>) |
| `init / callback@6118 / callback@6122 / callback@6144` | function | [6144](<../../public/index.html#L6144>) |
| `init / callback@6118 / callback@6147` | function | [6147](<../../public/index.html#L6147>) |
| `tabSync.onmessage` | function | [6153](<../../public/index.html#L6153>) |
| `tabSync.onmessage / callback@6157` | function | [6157](<../../public/index.html#L6157>) |
| `init / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `init / callback@6166 / callback@6166` | function | [6166](<../../public/index.html#L6166>) |
| `checkTopicWorking` | function | [6170](<../../public/index.html#L6170>) |
| `stale` | function | [6183](<../../public/index.html#L6183>) |
| `quit` | function | [6184](<../../public/index.html#L6184>) |
| `checkTopicWorking / callback@6187` | function | [6187](<../../public/index.html#L6187>) |
| `checkTopicWorking / callback@6187 / callback@6209` | function | [6209](<../../public/index.html#L6209>) |
| `checkTopicWorking / callback@6187 / callback@6210` | function | [6210](<../../public/index.html#L6210>) |
| `checkTopicWorking / callback@6187 / callback@6218` | function | [6218](<../../public/index.html#L6218>) |
| `callback@6250` | function | [6250](<../../public/index.html#L6250>) |
| `callback@6250 / callback@6253` | function | [6253](<../../public/index.html#L6253>) |
| `callback@6250 / callback@6259` | function | [6259](<../../public/index.html#L6259>) |
| `callback@6283` | function | [6283](<../../public/index.html#L6283>) |
| `showChangelog` | function | [6315](<../../public/index.html#L6315>) |
| `closeChangelog` | function | [6341](<../../public/index.html#L6341>) |
| `openSettings` | function | [6352](<../../public/index.html#L6352>) |
| `closeSettings` | function | [6362](<../../public/index.html#L6362>) |
| `openSysMemory` | function | [6368](<../../public/index.html#L6368>) |
| `openSysMemory / callback@6433` | function | [6433](<../../public/index.html#L6433>) |
| `closeSysMemory` | function | [6439](<../../public/index.html#L6439>) |
| `_mmThemeVars` | function | [6442](<../../public/index.html#L6442>) |
| `_renderTextTree` | function | [6452](<../../public/index.html#L6452>) |
| `draw` | function | [6461](<../../public/index.html#L6461>) |
| `draw / callback@6466` | function | [6466](<../../public/index.html#L6466>) |
| `fcApplyTheme` | function | [6491](<../../public/index.html#L6491>) |
| `fcApplyLayout` | function | [6497](<../../public/index.html#L6497>) |
| `fcApplyRouter` | function | [6503](<../../public/index.html#L6503>) |
| `fcToggleSettings` | function | [6510](<../../public/index.html#L6510>) |
| `fcToggleEdit` | function | [6518](<../../public/index.html#L6518>) |
| `fcReRender` | function | [6530](<../../public/index.html#L6530>) |
| `fcCollectX6Data` | function | [6547](<../../public/index.html#L6547>) |
| `fcCollectX6Data / callback@6552` | function | [6552](<../../public/index.html#L6552>) |
| `fcCollectX6Data / callback@6564` | function | [6564](<../../public/index.html#L6564>) |
| `fcSave` | function | [6577](<../../public/index.html#L6577>) |
| `_sig` | function | [6587](<../../public/index.html#L6587>) |
| `_sig / callback@6587` | function | [6587](<../../public/index.html#L6587>) |
| `fcSave / callback@6599` | function | [6599](<../../public/index.html#L6599>) |
| `fcShowNodeEditor` | function | [6611](<../../public/index.html#L6611>) |
| `close` | function | [6629](<../../public/index.html#L6629>) |
| `apply` | function | [6630](<../../public/index.html#L6630>) |
| `ta.onkeydown` | function | [6646](<../../public/index.html#L6646>) |
| `fcWrapText` | function | [6653](<../../public/index.html#L6653>) |
| `fcShowContextMenu` | function | [6669](<../../public/index.html#L6669>) |
| `action` | function | [6676](<../../public/index.html#L6676>) |
| `action` | function | [6677](<../../public/index.html#L6677>) |
| `action` | function | [6678](<../../public/index.html#L6678>) |
| `fcShowContextMenu / callback@6686` | function | [6686](<../../public/index.html#L6686>) |
| `el.onmouseenter` | function | [6690](<../../public/index.html#L6690>) |
| `el.onmouseleave` | function | [6691](<../../public/index.html#L6691>) |
| `fcShowBlankMenu` | function | [6702](<../../public/index.html#L6702>) |
| `el.onmouseenter` | function | [6711](<../../public/index.html#L6711>) |
| `el.onmouseleave` | function | [6712](<../../public/index.html#L6712>) |
| `el.onclick` | function | [6713](<../../public/index.html#L6713>) |
| `fcMarkDirty` | function | [6721](<../../public/index.html#L6721>) |
| `fcApplyEdgeStyle` | function | [6726](<../../public/index.html#L6726>) |
| `fcShowEdgeMenu` | function | [6739](<../../public/index.html#L6739>) |
| `action` | function | [6749](<../../public/index.html#L6749>) |
| `action` | function | [6750](<../../public/index.html#L6750>) |
| `action` | function | [6751](<../../public/index.html#L6751>) |
| `fcShowEdgeMenu / callback@6753` | function | [6753](<../../public/index.html#L6753>) |
| `el.onmouseenter` | function | [6757](<../../public/index.html#L6757>) |
| `el.onmouseleave` | function | [6758](<../../public/index.html#L6758>) |
| `fcHideContextMenu` | function | [6767](<../../public/index.html#L6767>) |
| `fcAddNodeAt` | function | [6774](<../../public/index.html#L6774>) |
| `buildFlowChartX6` | function | [6879](<../../public/index.html#L6879>) |
| `buildFlowChartX6 / callback@6894` | function | [6894](<../../public/index.html#L6894>) |
| `wrap` | function | [6900](<../../public/index.html#L6900>) |
| `createEdge` | function | [6945](<../../public/index.html#L6945>) |
| `validateConnection` | function | [6952](<../../public/index.html#L6952>) |
| `buildFlowChartX6 / callback@6972` | function | [6972](<../../public/index.html#L6972>) |
| `buildFlowChartX6 / callback@7007` | function | [7007](<../../public/index.html#L7007>) |
| `buildFlowChartX6 / callback@7029` | function | [7029](<../../public/index.html#L7029>) |
| `buildFlowChartX6 / callback@7030` | function | [7030](<../../public/index.html#L7030>) |
| `buildFlowChartX6 / callback@7031` | function | [7031](<../../public/index.html#L7031>) |
| `buildFlowChartX6 / callback@7036` | function | [7036](<../../public/index.html#L7036>) |
| `buildFlowChartX6 / callback@7044` | function | [7044](<../../public/index.html#L7044>) |
| `buildFlowChartX6 / callback@7050` | function | [7050](<../../public/index.html#L7050>) |
| `doFit` | function | [7071](<../../public/index.html#L7071>) |
| `onResize` | function | [7091](<../../public/index.html#L7091>) |
| `buildFlowChartX6 / callback@7096` | function | [7096](<../../public/index.html#L7096>) |
| `buildFlowChartX6 / callback@7104` | function | [7104](<../../public/index.html#L7104>) |
| `buildFlowChartX6 / callback@7115` | function | [7115](<../../public/index.html#L7115>) |
| `buildFlowChartX6 / callback@7124` | function | [7124](<../../public/index.html#L7124>) |
| `buildFlowChartX6 / callback@7132` | function | [7132](<../../public/index.html#L7132>) |
| `buildFlowChartX6 / callback@7138` | function | [7138](<../../public/index.html#L7138>) |
| `buildFlowChartX6 / callback@7138 / callback@7144` | function | [7144](<../../public/index.html#L7144>) |
| `buildFlowChartX6 / callback@7138 / callback@7150` | function | [7150](<../../public/index.html#L7150>) |
| `buildFlowChartX6 / callback@7160` | function | [7160](<../../public/index.html#L7160>) |
| `_fcStopInertia` | function | [7173](<../../public/index.html#L7173>) |
| `_fcStartInertia` | function | [7176](<../../public/index.html#L7176>) |
| `step` | function | [7180](<../../public/index.html#L7180>) |
| `buildFlowChartX6 / callback@7193` | function | [7193](<../../public/index.html#L7193>) |
| `buildFlowChartX6 / callback@7193 / callback@7252` | function | [7252](<../../public/index.html#L7252>) |
| `buildFlowChartX6 / callback@7193 / callback@7252 / callback@7253` | function | [7253](<../../public/index.html#L7253>) |
| `preventDefault` | function | [7257](<../../public/index.html#L7257>) |
| `buildFlowChartX6 / callback@7274` | function | [7274](<../../public/index.html#L7274>) |
| `buildFlowChartX6 / callback@7329` | function | [7329](<../../public/index.html#L7329>) |
| `buildFlowChartSVG` | function | [7363](<../../public/index.html#L7363>) |
| `collect` | function | [7372](<../../public/index.html#L7372>) |
| `wrap` | function | [7385](<../../public/index.html#L7385>) |
| `buildFlowChartSVG / callback@7391` | function | [7391](<../../public/index.html#L7391>) |
| `buildFlowChartSVG / callback@7398` | function | [7398](<../../public/index.html#L7398>) |
| `buildFlowChartSVG / callback@7401` | function | [7401](<../../public/index.html#L7401>) |
| `buildFlowChartSVG / callback@7402` | function | [7402](<../../public/index.html#L7402>) |
| `buildFlowChartSVG / callback@7403` | function | [7403](<../../public/index.html#L7403>) |
| `buildFlowChartSVG / callback@7403 / callback@7404` | function | [7404](<../../public/index.html#L7404>) |
| `buildFlowChartSVG / callback@7403 / callback@7405` | function | [7405](<../../public/index.html#L7405>) |
| `buildFlowChartSVG / callback@7411` | function | [7411](<../../public/index.html#L7411>) |
| `getDepth` | function | [7423](<../../public/index.html#L7423>) |
| `getDepth / callback@7423` | function | [7423](<../../public/index.html#L7423>) |
| `buildFlowChartSVG / callback@7425` | function | [7425](<../../public/index.html#L7425>) |
| `buildFlowChartSVG / callback@7425 / callback@7427` | function | [7427](<../../public/index.html#L7427>) |
| `buildFlowChartSVG / callback@7433` | function | [7433](<../../public/index.html#L7433>) |
| `esc` | function | [7435](<../../public/index.html#L7435>) |
| `buildFlowChartSVG / callback@7446` | function | [7446](<../../public/index.html#L7446>) |
| `buildFlowChartSVG / callback@7446 / callback@7447` | function | [7447](<../../public/index.html#L7447>) |
| `buildFlowChartSVG / callback@7463` | function | [7463](<../../public/index.html#L7463>) |
| `buildFlowChartSVG / callback@7463 / callback@7464` | function | [7464](<../../public/index.html#L7464>) |
| `buildFlowChartSVG / callback@7475` | function | [7475](<../../public/index.html#L7475>) |
| `buildFlowChartSVG / callback@7475 / callback@7481` | function | [7481](<../../public/index.html#L7481>) |
| `initFlowChartZoom` | function | [7494](<../../public/index.html#L7494>) |
| `clamp` | function | [7500](<../../public/index.html#L7500>) |
| `apply` | function | [7501](<../../public/index.html#L7501>) |
| `loop` | function | [7506](<../../public/index.html#L7506>) |
| `momentum` | function | [7515](<../../public/index.html#L7515>) |
| `initFlowChartZoom / callback@7517` | function | [7517](<../../public/index.html#L7517>) |
| `initFlowChartZoom / callback@7528` | function | [7528](<../../public/index.html#L7528>) |
| `initFlowChartZoom / callback@7545` | function | [7545](<../../public/index.html#L7545>) |
| `end` | function | [7569](<../../public/index.html#L7569>) |
| `initFlowChartZoom / callback@7588` | function | [7588](<../../public/index.html#L7588>) |
| `initFlowChartZoom / callback@7588 / callback@7593` | function | [7593](<../../public/index.html#L7593>) |
| `openFlowChart` | function | [7598](<../../public/index.html#L7598>) |
| `openFlowChart / callback@7633` | function | [7633](<../../public/index.html#L7633>) |
| `openFlowChart / callback@7636` | function | [7636](<../../public/index.html#L7636>) |
| `openFlowChart / callback@7639` | function | [7639](<../../public/index.html#L7639>) |
| `_buildTreeFromX6` | function | [7711](<../../public/index.html#L7711>) |
| `_buildTreeFromX6 / callback@7715` | function | [7715](<../../public/index.html#L7715>) |
| `_buildTreeFromX6 / callback@7717` | function | [7717](<../../public/index.html#L7717>) |
| `_buildTreeFromX6 / callback@7731` | function | [7731](<../../public/index.html#L7731>) |
| `attachChildren` | function | [7739](<../../public/index.html#L7739>) |
| `attachChildren / callback@7741` | function | [7741](<../../public/index.html#L7741>) |
| `attachChildren / callback@7745` | function | [7745](<../../public/index.html#L7745>) |
| `closeFlowChart` | function | [7755](<../../public/index.html#L7755>) |
| `esc` | function | [7762](<../../public/index.html#L7762>) |
| `escAttr` | function | [7764](<../../public/index.html#L7764>) |
| `viewSkill` | function | [7765](<../../public/index.html#L7765>) |
| `pushSettingsView` | function | [7778](<../../public/index.html#L7778>) |
| `pushSettingsView / callback@7780` | function | [7780](<../../public/index.html#L7780>) |
| `spBackClick` | function | [7797](<../../public/index.html#L7797>) |
| `settingsBack` | function | [7801](<../../public/index.html#L7801>) |
| `settingsBack / callback@7803` | function | [7803](<../../public/index.html#L7803>) |
| `loadSuggestionSettings` | function | [7825](<../../public/index.html#L7825>) |
| `renderSuggestionSettings` | function | [7832](<../../public/index.html#L7832>) |
| `renderSuggestionSettings / callback@7836` | function | [7836](<../../public/index.html#L7836>) |
| `saveSuggestionEnabled` | function | [7847](<../../public/index.html#L7847>) |
| `saveSuggestionFreq` | function | [7850](<../../public/index.html#L7850>) |
| `generateSuggestionsNow` | function | [7853](<../../public/index.html#L7853>) |
| `loadInterfaceSettings` | function | [7863](<../../public/index.html#L7863>) |
| `seg` | function | [7866](<../../public/index.html#L7866>) |
| `seg / callback@7868` | function | [7868](<../../public/index.html#L7868>) |
| `toggleTaskCostVisible` | function | [7884](<../../public/index.html#L7884>) |
| `updateWmDisplay` | function | [7890](<../../public/index.html#L7890>) |
| `updateWmDisplay / callback@7893` | function | [7893](<../../public/index.html#L7893>) |
| `updateWmDisplay / callback@7893` | function | [7893](<../../public/index.html#L7893>) |
| `updateWmDisplay / callback@7910` | function | [7910](<../../public/index.html#L7910>) |
| `getAvatarObjectURL` | function | [7917](<../../public/index.html#L7917>) |
| `callback@7932` | function | [7932](<../../public/index.html#L7932>) |
| `loadAvatarSettings` | function | [7945](<../../public/index.html#L7945>) |
| `onAvatarFileSelect` | function | [7963](<../../public/index.html#L7963>) |
| `reader.onload` | function | [7968](<../../public/index.html#L7968>) |
| `img.onload` | function | [7970](<../../public/index.html#L7970>) |
| `saveAvatar` | function | [7986](<../../public/index.html#L7986>) |
| `saveAvatar / callback@7990` | function | [7990](<../../public/index.html#L7990>) |
| `resetAvatar` | function | [7994](<../../public/index.html#L7994>) |
| `resetAvatar / callback@7998` | function | [7998](<../../public/index.html#L7998>) |
| `loadCompressConfig` | function | [8004](<../../public/index.html#L8004>) |
| `loadCompressConfig / callback@8008` | function | [8008](<../../public/index.html#L8008>) |
| `loadCompressConfig / callback@8066` | function | [8066](<../../public/index.html#L8066>) |
| `cfgToolsToggleAll` | function | [8098](<../../public/index.html#L8098>) |
| `cfgToolsFilter` | function | [8110](<../../public/index.html#L8110>) |
| `cfgToolsUpdateCount` | function | [8121](<../../public/index.html#L8121>) |
| `saveCompressConfig` | function | [8129](<../../public/index.html#L8129>) |
| `saveCompressConfig / callback@8162` | function | [8162](<../../public/index.html#L8162>) |
| `saveCompressConfig / callback@8173` | function | [8173](<../../public/index.html#L8173>) |
| `loadRecycleBin` | function | [8183](<../../public/index.html#L8183>) |
| `recycleRestore` | function | [8211](<../../public/index.html#L8211>) |
| `recycleClearAll` | function | [8223](<../../public/index.html#L8223>) |
| `renderSettingsMenu` | function | [8230](<../../public/index.html#L8230>) |
| `toggleDevMode` | function | [8262](<../../public/index.html#L8262>) |
| `toggleDevMode / callback@8266` | function | [8266](<../../public/index.html#L8266>) |
| `applyDevMode` | function | [8268](<../../public/index.html#L8268>) |
| `toggleLlmCache` | function | [8276](<../../public/index.html#L8276>) |
| `toggleLlmCache / callback@8280` | function | [8280](<../../public/index.html#L8280>) |
| `toggleLlmCache / callback@8280` | function | [8280](<../../public/index.html#L8280>) |
| `refreshLlmCacheStats` | function | [8282](<../../public/index.html#L8282>) |
| `refreshLlmCacheStats / callback@8285` | function | [8285](<../../public/index.html#L8285>) |
| `refreshLlmCacheStats / callback@8285` | function | [8285](<../../public/index.html#L8285>) |
| `refreshLlmCacheStats / callback@8289` | function | [8289](<../../public/index.html#L8289>) |
| `clearLlmCache` | function | [8291](<../../public/index.html#L8291>) |
| `clearLlmCache / callback@8293` | function | [8293](<../../public/index.html#L8293>) |
| `clearLlmCache / callback@8293` | function | [8293](<../../public/index.html#L8293>) |
| `cpProtoLabel` | function | [8318](<../../public/index.html#L8318>) |
| `cpMoney` | function | [8324](<../../public/index.html#L8324>) |
| `cpBalBadge` | function | [8326](<../../public/index.html#L8326>) |
| `cpPaintBal` | function | [8346](<../../public/index.html#L8346>) |
| `cpQueryBalance` | function | [8353](<../../public/index.html#L8353>) |
| `cpQueryBalance / callback@8363` | function | [8363](<../../public/index.html#L8363>) |
| `cpFind` | function | [8386](<../../public/index.html#L8386>) |
| `cpSectionHtml` | function | [8391](<../../public/index.html#L8391>) |
| `openCustomProviderForm` | function | [8421](<../../public/index.html#L8421>) |
| `openCustomProviderForm / callback@8434` | function | [8434](<../../public/index.html#L8434>) |
| `cpProtoBtns` | function | [8450](<../../public/index.html#L8450>) |
| `cpProtoSet` | function | [8459](<../../public/index.html#L8459>) |
| `cpApplyPreset` | function | [8461](<../../public/index.html#L8461>) |
| `cpReadForm` | function | [8474](<../../public/index.html#L8474>) |
| `g` | function | [8476](<../../public/index.html#L8476>) |
| `cpClearKey` | function | [8498](<../../public/index.html#L8498>) |
| `cpParseHeaders` | function | [8507](<../../public/index.html#L8507>) |
| `cpBalFormHtml` | function | [8528](<../../public/index.html#L8528>) |
| `cpQueryBalanceForm` | function | [8570](<../../public/index.html#L8570>) |
| `cpQueryBalanceForm / callback@8588` | function | [8588](<../../public/index.html#L8588>) |
| `cpResultHtml` | function | [8598](<../../public/index.html#L8598>) |
| `cpModelsHtml` | function | [8632](<../../public/index.html#L8632>) |
| `cpModelsHtml / callback@8633` | function | [8633](<../../public/index.html#L8633>) |
| `cpModelChips` | function | [8646](<../../public/index.html#L8646>) |
| `cpToggleModel` | function | [8656](<../../public/index.html#L8656>) |
| `cpSyncModelBox` | function | [8662](<../../public/index.html#L8662>) |
| `cpSyncModelBox / callback@8667` | function | [8667](<../../public/index.html#L8667>) |
| `cpSelectAll` | function | [8672](<../../public/index.html#L8672>) |
| `cpAddManualModel` | function | [8678](<../../public/index.html#L8678>) |
| `renderCustomProviderForm` | function | [8692](<../../public/index.html#L8692>) |
| `cpProbe` | function | [8741](<../../public/index.html#L8741>) |
| `cpProbe / callback@8759` | function | [8759](<../../public/index.html#L8759>) |
| `cpManualPayload` | function | [8784](<../../public/index.html#L8784>) |
| `cpSave` | function | [8793](<../../public/index.html#L8793>) |
| `cpSave / callback@8799` | function | [8799](<../../public/index.html#L8799>) |
| `cpSave / callback@8800` | function | [8800](<../../public/index.html#L8800>) |
| `cpSave / callback@8815` | function | [8815](<../../public/index.html#L8815>) |
| `deleteCustomProvider` | function | [8838](<../../public/index.html#L8838>) |
| `deleteCustomProvider / callback@8850` | function | [8850](<../../public/index.html#L8850>) |
| `loadModelConfig` | function | [8860](<../../public/index.html#L8860>) |
| `loadModelConfig / callback@8864` | function | [8864](<../../public/index.html#L8864>) |
| `loadModelConfig / callback@8868` | function | [8868](<../../public/index.html#L8868>) |
| `toggleKeyEdit` | function | [8976](<../../public/index.html#L8976>) |
| `saveKey` | function | [8999](<../../public/index.html#L8999>) |
| `saveKey / callback@9011` | function | [9011](<../../public/index.html#L9011>) |
| `deleteKey` | function | [9017](<../../public/index.html#L9017>) |
| `deleteKey / callback@9024` | function | [9024](<../../public/index.html#L9024>) |
| `clearAllKeys` | function | [9030](<../../public/index.html#L9030>) |
| `clearAllKeys / callback@9037` | function | [9037](<../../public/index.html#L9037>) |
| `editLocalLlmMmproj` | function | [9053](<../../public/index.html#L9053>) |
| `editLocalLlmMmproj / callback@9065` | function | [9065](<../../public/index.html#L9065>) |
| `fetchLocalLlmStatus` | function | [9079](<../../public/index.html#L9079>) |
| `fetchLocalLlmStatus / callback@9082` | function | [9082](<../../public/index.html#L9082>) |
| `startLocalLlm` | function | [9089](<../../public/index.html#L9089>) |
| `startLocalLlm / callback@9093` | function | [9093](<../../public/index.html#L9093>) |
| `stopLocalLlm` | function | [9098](<../../public/index.html#L9098>) |
| `stopLocalLlm / callback@9101` | function | [9101](<../../public/index.html#L9101>) |
| `stopLocalLlm / callback@9101` | function | [9101](<../../public/index.html#L9101>) |
| `localLlmProgressOverlay` | function | [9107](<../../public/index.html#L9107>) |
| `localLlmProgressOverlay / callback@9123` | function | [9123](<../../public/index.html#L9123>) |
| `localLlmProgressOverlay / callback@9123 / callback@9123` | function | [9123](<../../public/index.html#L9123>) |
| `waitLocalLlmReady` | function | [9128](<../../public/index.html#L9128>) |
| `close` | function | [9132](<../../public/index.html#L9132>) |
| `close / callback@9134` | function | [9134](<../../public/index.html#L9134>) |
| `document.getElementById('llmProgClose').onclick` | function | [9136](<../../public/index.html#L9136>) |
| `waitLocalLlmReady / callback@9154` | function | [9154](<../../public/index.html#L9154>) |
| `waitLocalLlmReady / callback@9180` | function | [9180](<../../public/index.html#L9180>) |
| `localServiceSectionHtml` | function | [9185](<../../public/index.html#L9185>) |
| `refreshLocalServiceStatus` | function | [9228](<../../public/index.html#L9228>) |
| `applyLocalVisionStatus` | function | [9256](<../../public/index.html#L9256>) |
| `toggleVisionFallback` | function | [9267](<../../public/index.html#L9267>) |
| `toggleVisionFallback / callback@9272` | function | [9272](<../../public/index.html#L9272>) |
| `renderVisionFallbackRow` | function | [9278](<../../public/index.html#L9278>) |
| `startLocalLlmFromPanel` | function | [9292](<../../public/index.html#L9292>) |
| `editLocalLlmCtx` | function | [9311](<../../public/index.html#L9311>) |
| `editLocalLlmCtx / callback@9320` | function | [9320](<../../public/index.html#L9320>) |
| `editLocalLlmCtx / callback@9320` | function | [9320](<../../public/index.html#L9320>) |
| `editLocalLlmCtx / callback@9326` | function | [9326](<../../public/index.html#L9326>) |
| `editLocalLlmCtx / callback@9326` | function | [9326](<../../public/index.html#L9326>) |
| `switchModel` | function | [9339](<../../public/index.html#L9339>) |
| `switchModel / callback@9371` | function | [9371](<../../public/index.html#L9371>) |
| `configureKey` | function | [9387](<../../public/index.html#L9387>) |
| `configureKey / callback@9395` | function | [9395](<../../public/index.html#L9395>) |
| `loadChangelog` | function | [9407](<../../public/index.html#L9407>) |
| `loadWebConfig` | function | [9432](<../../public/index.html#L9432>) |
| `loadWebConfig / callback@9436` | function | [9436](<../../public/index.html#L9436>) |
| `saveWebConfig` | function | [9467](<../../public/index.html#L9467>) |
| `saveWebConfig / callback@9487` | function | [9487](<../../public/index.html#L9487>) |
| `guardianApi` | function | [9507](<../../public/index.html#L9507>) |
| `loadVersions` | function | [9516](<../../public/index.html#L9516>) |
| `renderItem` | function | [9537](<../../public/index.html#L9537>) |
| `loadAiFileHistory` | function | [9571](<../../public/index.html#L9571>) |
| `toggleFhCard` | function | [9604](<../../public/index.html#L9604>) |
| `restoreAiFile` | function | [9641](<../../public/index.html#L9641>) |
| `restoreAiFileIdx` | function | [9654](<../../public/index.html#L9654>) |
| `selectArchive` | function | [9660](<../../public/index.html#L9660>) |
| `restoreArchive` | function | [9669](<../../public/index.html#L9669>) |
| `restoreArchive / callback@9677` | function | [9677](<../../public/index.html#L9677>) |
| `restoreArchive / callback@9677 / callback@9679` | function | [9679](<../../public/index.html#L9679>) |
| `restoreArchive / callback@9677 / callback@9681` | function | [9681](<../../public/index.html#L9681>) |
| `loadSystemInfo` | function | [9692](<../../public/index.html#L9692>) |
| `loadSystemInfo / callback@9697` | function | [9697](<../../public/index.html#L9697>) |
| `loadSystemInfo / callback@9698` | function | [9698](<../../public/index.html#L9698>) |
| `loadSystemInfo / callback@9699` | function | [9699](<../../public/index.html#L9699>) |
| `showDonationModal` | function | [9735](<../../public/index.html#L9735>) |
| `closeDonationModal` | function | [9738](<../../public/index.html#L9738>) |
| `copyWalletAddress` | function | [9743](<../../public/index.html#L9743>) |
| `copyWalletAddress / callback@9748` | function | [9748](<../../public/index.html#L9748>) |
| `copyWalletAddress / callback@9748 / callback@9751` | function | [9751](<../../public/index.html#L9751>) |
| `copyWalletAddress / callback@9752` | function | [9752](<../../public/index.html#L9752>) |
| `fallbackCopy` | function | [9759](<../../public/index.html#L9759>) |
| `fallbackCopy / callback@9767` | function | [9767](<../../public/index.html#L9767>) |
| `submitFreeApiKey` | function | [9769](<../../public/index.html#L9769>) |
| `callback@9778` | function | [9778](<../../public/index.html#L9778>) |
| `saveDebounced` | function | [9784](<../../public/index.html#L9784>) |
| `saveDebounced / callback@9786` | function | [9786](<../../public/index.html#L9786>) |
| `callback@9778 / callback@9791` | function | [9791](<../../public/index.html#L9791>) |
| `callback@9778 / callback@9797` | function | [9797](<../../public/index.html#L9797>) |
| `up` | function | [9807](<../../public/index.html#L9807>) |
| `callback@9778 / callback@9816` | function | [9816](<../../public/index.html#L9816>) |
| `callback@9818` | function | [9818](<../../public/index.html#L9818>) |
| `callback@9820` | function | [9820](<../../public/index.html#L9820>) |
| `dismiss` | function | [9821](<../../public/index.html#L9821>) |
| `callback@9834` | function | [9834](<../../public/index.html#L9834>) |
| `callback@9861` | function | [9861](<../../public/index.html#L9861>) |
| `callback@9861 / callback@9862` | function | [9862](<../../public/index.html#L9862>) |
| `callback@9861 / callback@9862` | function | [9862](<../../public/index.html#L9862>) |
| `callback@9861 / callback@9862` | function | [9862](<../../public/index.html#L9862>) |
| `wake` | function | [9866](<../../public/index.html#L9866>) |
| `toggleFragView` | function | [9867](<../../public/index.html#L9867>) |
| `loadFragGraph` | function | [9883](<../../public/index.html#L9883>) |
| `loadFragGraph / callback@9884` | function | [9884](<../../public/index.html#L9884>) |
| `loadFragGraph / callback@9884` | function | [9884](<../../public/index.html#L9884>) |
| `loadFragGraph / callback@9888` | function | [9888](<../../public/index.html#L9888>) |
| `runForceSim` | function | [9890](<../../public/index.html#L9890>) |
| `_fg.stop` | function | [9895](<../../public/index.html#L9895>) |
| `resize` | function | [9898](<../../public/index.html#L9898>) |
| `hash01` | function | [9908](<../../public/index.html#L9908>) |
| `runForceSim / callback@9926` | function | [9926](<../../public/index.html#L9926>) |
| `runForceSim / callback@9927` | function | [9927](<../../public/index.html#L9927>) |
| `_fg.wake` | function | [9931](<../../public/index.html#L9931>) |
| `physics` | function | [9932](<../../public/index.html#L9932>) |
| `viewRange` | function | [9970](<../../public/index.html#L9970>) |
| `resist` | function | [9984](<../../public/index.html#L9984>) |
| `springAxis` | function | [9989](<../../public/index.html#L9989>) |
| `viewPhysics` | function | [9997](<../../public/index.html#L9997>) |
| `draw` | function | [10019](<../../public/index.html#L10019>) |
| `loop` | function | [10044](<../../public/index.html#L10044>) |
| `fitView` | function | [10060](<../../public/index.html#L10060>) |
| `screenToWorld` | function | [10078](<../../public/index.html#L10078>) |
| `findNode` | function | [10082](<../../public/index.html#L10082>) |
| `panStart` | function | [10090](<../../public/index.html#L10090>) |
| `panMove` | function | [10097](<../../public/index.html#L10097>) |
| `panEnd` | function | [10111](<../../public/index.html#L10111>) |
| `canvas.onmousedown` | function | [10118](<../../public/index.html#L10118>) |
| `canvas.onmousemove` | function | [10122](<../../public/index.html#L10122>) |
| `canvas.onmouseup` | function | [10136](<../../public/index.html#L10136>) |
| `canvas.onmouseleave` | function | [10147](<../../public/index.html#L10147>) |
| `canvas.onwheel` | function | [10151](<../../public/index.html#L10151>) |
| `runForceSim / callback@10160` | function | [10160](<../../public/index.html#L10160>) |
| `runForceSim / callback@10176` | function | [10176](<../../public/index.html#L10176>) |
| `tEnd` | function | [10199](<../../public/index.html#L10199>) |
| `showFragPopup` | function | [10226](<../../public/index.html#L10226>) |
| `hideFragPopup` | function | [10232](<../../public/index.html#L10232>) |
| `lazyLoadFrags` | function | [10239](<../../public/index.html#L10239>) |
| `lazyLoadFrags / callback@10247` | function | [10247](<../../public/index.html#L10247>) |
| `lazyLoadFrags / callback@10248` | function | [10248](<../../public/index.html#L10248>) |
| `lazyLoadFrags / callback@10262` | function | [10262](<../../public/index.html#L10262>) |
| `toggleDebugPanel` | function | [10271](<../../public/index.html#L10271>) |
| `fetchDebugLogs` | function | [10283](<../../public/index.html#L10283>) |
| `fetchDebugLogs / callback@10287` | function | [10287](<../../public/index.html#L10287>) |
| `fetchDebugLogs / callback@10288` | function | [10288](<../../public/index.html#L10288>) |
| `fetchDebugLogs / callback@10295` | function | [10295](<../../public/index.html#L10295>) |
| `renderDebugLogs` | function | [10297](<../../public/index.html#L10297>) |
| `renderDebugLogs / callback@10318` | function | [10318](<../../public/index.html#L10318>) |
| `fmtDebugTime` | function | [10352](<../../public/index.html#L10352>) |
| `saveBodyScrolls` | function | [10357](<../../public/index.html#L10357>) |
| `restoreBodyScrolls` | function | [10365](<../../public/index.html#L10365>) |
| `toggleDebugEntry` | function | [10373](<../../public/index.html#L10373>) |
| `clearDebugLogs` | function | [10381](<../../public/index.html#L10381>) |
| `clearDebugLogs / callback@10385` | function | [10385](<../../public/index.html#L10385>) |
| `toggleDebugPause` | function | [10388](<../../public/index.html#L10388>) |
| `applyDebugFilter` | function | [10393](<../../public/index.html#L10393>) |
| `switchDebugTab` | function | [10403](<../../public/index.html#L10403>) |
| `applyRawApiFilter` | function | [10418](<../../public/index.html#L10418>) |
| `fetchRawApiLogs` | function | [10426](<../../public/index.html#L10426>) |
| `tryParse` | function | [10448](<../../public/index.html#L10448>) |
| `renderRawApiLogs` | function | [10450](<../../public/index.html#L10450>) |
| `toggleRawApiEntry` | function | [10527](<../../public/index.html#L10527>) |
| `_fmtMessages` | function | [10538](<../../public/index.html#L10538>) |
| `_fmtResponse` | function | [10552](<../../public/index.html#L10552>) |
| `lazyLoadApiBody` | function | [10574](<../../public/index.html#L10574>) |
| `copyApiBody` | function | [10605](<../../public/index.html#L10605>) |
| `copyApiBody / callback@10611` | function | [10611](<../../public/index.html#L10611>) |
| `copyApiBody / callback@10611 / callback@10614` | function | [10614](<../../public/index.html#L10614>) |
| `copyApiBody / callback@10615` | function | [10615](<../../public/index.html#L10615>) |
| `fetchDebugLogs` | function | [10621](<../../public/index.html#L10621>) |
| `loadDebugInfo` | function | [10626](<../../public/index.html#L10626>) |
| `loadDebugDomain` | function | [10661](<../../public/index.html#L10661>) |
| `fmtBytes` | function | [10692](<../../public/index.html#L10692>) |
| `_pairTok` | function | [10838](<../../public/index.html#L10838>) |
| `_pairAddrCandidates` | function | [10841](<../../public/index.html#L10841>) |
| `done` | function | [10845](<../../public/index.html#L10845>) |
| `x.onreadystatechange` | function | [10853](<../../public/index.html#L10853>) |
| `x.onerror` | function | [10854](<../../public/index.html#L10854>) |
| `_pairKey` | function | [10858](<../../public/index.html#L10858>) |
| `_pairFetchLocalKey` | function | [10870](<../../public/index.html#L10870>) |
| `x.onreadystatechange` | function | [10875](<../../public/index.html#L10875>) |
| `_pairPayload` | function | [10886](<../../public/index.html#L10886>) |
| `_pairHint` | function | [10887](<../../public/index.html#L10887>) |
| `renderMobilePairing` | function | [10893](<../../public/index.html#L10893>) |
| `renderMobilePairing / callback@10895` | function | [10895](<../../public/index.html#L10895>) |
| `renderMobilePairing / callback@10895 / callback@10899` | function | [10899](<../../public/index.html#L10899>) |
| `renderMobilePairing / callback@10895 / callback@10911` | function | [10911](<../../public/index.html#L10911>) |
| `_pairDraw` | function | [10914](<../../public/index.html#L10914>) |
| `_pairCopy` | function | [10921](<../../public/index.html#L10921>) |
| `_pairCopy / callback@10926` | function | [10926](<../../public/index.html#L10926>) |
| `_pairRefresh` | function | [10928](<../../public/index.html#L10928>) |
| `callback@10929` | function | [10929](<../../public/index.html#L10929>) |
| `a` | function | [10929](<../../public/index.html#L10929>) |
| `b` | function | [10929](<../../public/index.html#L10929>) |
| `i` | function | [10929](<../../public/index.html#L10929>) |
| `j` | function | [10929](<../../public/index.html#L10929>) |
| `k` | function | [10929](<../../public/index.html#L10929>) |
| `m` | function | [10929](<../../public/index.html#L10929>) |
| `n` | function | [10929](<../../public/index.html#L10929>) |
| `r` | function | [10929](<../../public/index.html#L10929>) |
| `s` | function | [10929](<../../public/index.html#L10929>) |
| `getLength` | function | [10929](<../../public/index.html#L10929>) |
| `write` | function | [10929](<../../public/index.html#L10929>) |
| `addData` | function | [10929](<../../public/index.html#L10929>) |
| `isDark` | function | [10929](<../../public/index.html#L10929>) |
| `getModuleCount` | function | [10929](<../../public/index.html#L10929>) |
| `make` | function | [10929](<../../public/index.html#L10929>) |
| `makeImpl` | function | [10929](<../../public/index.html#L10929>) |
| `setupPositionProbePattern` | function | [10929](<../../public/index.html#L10929>) |
| `getBestMaskPattern` | function | [10929](<../../public/index.html#L10929>) |
| `createMovieClip` | function | [10929](<../../public/index.html#L10929>) |
| `setupTimingPattern` | function | [10929](<../../public/index.html#L10929>) |
| `setupPositionAdjustPattern` | function | [10929](<../../public/index.html#L10929>) |
| `setupTypeNumber` | function | [10929](<../../public/index.html#L10929>) |
| `setupTypeInfo` | function | [10929](<../../public/index.html#L10929>) |
| `mapData` | function | [10929](<../../public/index.html#L10929>) |
| `b.createData` | function | [10929](<../../public/index.html#L10929>) |
| `b.createBytes` | function | [10929](<../../public/index.html#L10929>) |
| `getBCHTypeInfo` | function | [10929](<../../public/index.html#L10929>) |
| `getBCHTypeNumber` | function | [10929](<../../public/index.html#L10929>) |
| `getBCHDigit` | function | [10929](<../../public/index.html#L10929>) |
| `getPatternPosition` | function | [10929](<../../public/index.html#L10929>) |
| `getMask` | function | [10929](<../../public/index.html#L10929>) |
| `getErrorCorrectPolynomial` | function | [10929](<../../public/index.html#L10929>) |
| `getLengthInBits` | function | [10929](<../../public/index.html#L10929>) |
| `getLostPoint` | function | [10929](<../../public/index.html#L10929>) |
| `glog` | function | [10929](<../../public/index.html#L10929>) |
| `gexp` | function | [10929](<../../public/index.html#L10929>) |
| `get` | function | [10929](<../../public/index.html#L10929>) |
| `getLength` | function | [10929](<../../public/index.html#L10929>) |
| `multiply` | function | [10929](<../../public/index.html#L10929>) |
| `mod` | function | [10929](<../../public/index.html#L10929>) |
| `j.getRSBlocks` | function | [10929](<../../public/index.html#L10929>) |
| `j.getRsBlockTable` | function | [10929](<../../public/index.html#L10929>) |
| `get` | function | [10929](<../../public/index.html#L10929>) |
| `put` | function | [10929](<../../public/index.html#L10929>) |
| `getLengthInBits` | function | [10929](<../../public/index.html#L10929>) |
| `putBit` | function | [10929](<../../public/index.html#L10929>) |
| `callback@10929 / callback@10929` | function | [10929](<../../public/index.html#L10929>) |
| `a` | function | [10929](<../../public/index.html#L10929>) |
| `a.prototype.draw` | function | [10929](<../../public/index.html#L10929>) |
| `g` | function | [10929](<../../public/index.html#L10929>) |
| `a.prototype.clear` | function | [10929](<../../public/index.html#L10929>) |
| `callback@10929 / callback@10929` | function | [10929](<../../public/index.html#L10929>) |
| `a` | function | [10929](<../../public/index.html#L10929>) |
| `d` | function | [10929](<../../public/index.html#L10929>) |
| `e` | function | [10929](<../../public/index.html#L10929>) |
| `f` | function | [10929](<../../public/index.html#L10929>) |
| `CanvasRenderingContext2D.prototype.drawImage` | function | [10929](<../../public/index.html#L10929>) |
| `e` | function | [10929](<../../public/index.html#L10929>) |
| `e.prototype.draw` | function | [10929](<../../public/index.html#L10929>) |
| `e.prototype.makeImage` | function | [10929](<../../public/index.html#L10929>) |
| `e.prototype.isPainted` | function | [10929](<../../public/index.html#L10929>) |
| `e.prototype.clear` | function | [10929](<../../public/index.html#L10929>) |
| `e.prototype.round` | function | [10929](<../../public/index.html#L10929>) |
| `callback@10929 / callback@10929` | function | [10929](<../../public/index.html#L10929>) |
| `a` | function | [10929](<../../public/index.html#L10929>) |
| `a.prototype.draw` | function | [10929](<../../public/index.html#L10929>) |
| `a.prototype.clear` | function | [10929](<../../public/index.html#L10929>) |
| `QRCode` | function | [10929](<../../public/index.html#L10929>) |
| `QRCode.prototype.makeCode` | function | [10929](<../../public/index.html#L10929>) |
| `QRCode.prototype.makeImage` | function | [10929](<../../public/index.html#L10929>) |
| `QRCode.prototype.clear` | function | [10929](<../../public/index.html#L10929>) |

## public/intelligence.css

浏览器页面、交互与展示；13 行；[打开文件](<../../public/intelligence.css#L1>)。

## public/intelligence.js

浏览器页面、交互与展示；194 行；[打开文件](<../../public/intelligence.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/intelligence.js#L2>) |
| `escape` | function | [4](<../../public/intelligence.js#L4>) |
| `escape / callback@4` | function | [4](<../../public/intelligence.js#L4>) |
| `topic` | function | [25](<../../public/intelligence.js#L25>) |
| `valid` | function | [26](<../../public/intelligence.js#L26>) |
| `note` | function | [27](<../../public/intelligence.js#L27>) |
| `api` | function | [28](<../../public/intelligence.js#L28>) |
| `shell` | function | [35](<../../public/intelligence.js#L35>) |
| `shell / callback@37` | function | [37](<../../public/intelligence.js#L37>) |
| `dialog.querySelector('#ix-close').onclick` | function | [39](<../../public/intelligence.js#L39>) |
| `shell / callback@40` | function | [40](<../../public/intelligence.js#L40>) |
| `b.onclick` | function | [40](<../../public/intelligence.js#L40>) |
| `refresh` | function | [42](<../../public/intelligence.js#L42>) |
| `action` | function | [51](<../../public/intelligence.js#L51>) |
| `button.onclick` | function | [58](<../../public/intelligence.js#L58>) |
| `callback@2 / callback@63` | function | [63](<../../public/intelligence.js#L63>) |
| `callback@2 / callback@64` | function | [64](<../../public/intelligence.js#L64>) |
| `render` | function | [65](<../../public/intelligence.js#L65>) |
| `render / callback@71` | function | [71](<../../public/intelligence.js#L71>) |
| `render / callback@72` | function | [72](<../../public/intelligence.js#L72>) |
| `render / callback@72 / callback@72` | function | [72](<../../public/intelligence.js#L72>) |
| `render / callback@72 / callback@72 / callback@79` | function | [79](<../../public/intelligence.js#L79>) |
| `render / callback@72 / callback@72 / callback@79` | function | [79](<../../public/intelligence.js#L79>) |
| `render / callback@72 / callback@72 / callback@80` | function | [80](<../../public/intelligence.js#L80>) |
| `render / callback@72 / callback@72 / callback@80` | function | [80](<../../public/intelligence.js#L80>) |
| `render / callback@72 / callback@72 / callback@83` | function | [83](<../../public/intelligence.js#L83>) |
| `render / callback@72 / callback@72 / callback@83 / callback@83` | function | [83](<../../public/intelligence.js#L83>) |
| `render / callback@72 / callback@72 / callback@86` | function | [86](<../../public/intelligence.js#L86>) |
| `render / callback@72 / callback@72 / callback@86` | function | [86](<../../public/intelligence.js#L86>) |
| `render / callback@72 / callback@72 / callback@87` | function | [87](<../../public/intelligence.js#L87>) |
| `render / callback@72 / callback@72 / callback@87 / callback@87` | function | [87](<../../public/intelligence.js#L87>) |
| `render / callback@72 / callback@72 / callback@89` | function | [89](<../../public/intelligence.js#L89>) |
| `render / callback@72 / callback@72 / callback@90` | function | [90](<../../public/intelligence.js#L90>) |
| `render / callback@72 / callback@72 / callback@91` | function | [91](<../../public/intelligence.js#L91>) |
| `render / callback@72 / callback@72 / callback@91` | function | [91](<../../public/intelligence.js#L91>) |
| `render / callback@72 / callback@72 / callback@92` | function | [92](<../../public/intelligence.js#L92>) |
| `input` | function | [96](<../../public/intelligence.js#L96>) |
| `modelFields` | function | [99](<../../public/intelligence.js#L99>) |
| `renderConfig` | function | [113](<../../public/intelligence.js#L113>) |
| `presetButton.onclick` | function | [138](<../../public/intelligence.js#L138>) |
| `form.onsubmit` | function | [146](<../../public/intelligence.js#L146>) |
| `form.onsubmit / callback@146` | function | [146](<../../public/intelligence.js#L146>) |
| `renderNotes` | function | [159](<../../public/intelligence.js#L159>) |
| `renderNotes / callback@160` | function | [160](<../../public/intelligence.js#L160>) |
| `renderNotes / callback@162` | function | [162](<../../public/intelligence.js#L162>) |
| `renderNotes / callback@166` | function | [166](<../../public/intelligence.js#L166>) |
| `renderNotes / callback@166 / callback@168` | function | [168](<../../public/intelligence.js#L168>) |
| `renderNotes / callback@166 / callback@168` | function | [168](<../../public/intelligence.js#L168>) |
| `box.querySelector('form').onsubmit` | function | [170](<../../public/intelligence.js#L170>) |
| `box.querySelector('form').onsubmit / callback@170` | function | [170](<../../public/intelligence.js#L170>) |
| `box.querySelector('form').onsubmit / callback@170 / callback@172` | function | [172](<../../public/intelligence.js#L172>) |
| `renderNotes / callback@173` | function | [173](<../../public/intelligence.js#L173>) |
| `renderNotes / callback@173 / callback@174` | function | [174](<../../public/intelligence.js#L174>) |
| `renderNotes / callback@173 / callback@177` | function | [177](<../../public/intelligence.js#L177>) |
| `b.onclick` | function | [177](<../../public/intelligence.js#L177>) |
| `b.onclick / callback@177` | function | [177](<../../public/intelligence.js#L177>) |
| `el.querySelector('[data-history]').onclick` | function | [181](<../../public/intelligence.js#L181>) |
| `el.querySelector('[data-history]').onclick / callback@183` | function | [183](<../../public/intelligence.js#L183>) |
| `renderPrompts` | function | [188](<../../public/intelligence.js#L188>) |
| `renderPrompts / callback@190` | function | [190](<../../public/intelligence.js#L190>) |
| `box.querySelector('#ix-prompt-reset').onclick` | function | [191](<../../public/intelligence.js#L191>) |
| `box.querySelector('#ix-prompt-reset').onclick / callback@191` | function | [191](<../../public/intelligence.js#L191>) |
| `renderPrompts / callback@192` | function | [192](<../../public/intelligence.js#L192>) |
| `b.onclick` | function | [192](<../../public/intelligence.js#L192>) |
| `b.onclick / callback@192` | function | [192](<../../public/intelligence.js#L192>) |

## public/mindmap.js

浏览器页面、交互与展示；3116 行；[打开文件](<../../public/mindmap.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_setMindMapBtn` | function | [10](<../../public/mindmap.js#L10>) |
| `callback@21` | function | [21](<../../public/mindmap.js#L21>) |
| `callback@21 / callback@24` | function | [24](<../../public/mindmap.js#L24>) |
| `callback@37` | function | [37](<../../public/mindmap.js#L37>) |
| `mmColorName` | function | [119](<../../public/mindmap.js#L119>) |
| `mmWrap` | function | [124](<../../public/mindmap.js#L124>) |
| `showMindMapView` | function | [136](<../../public/mindmap.js#L136>) |
| `showMindMapView / callback@141` | function | [141](<../../public/mindmap.js#L141>) |
| `mmRefreshFromBackend` | function | [208](<../../public/mindmap.js#L208>) |
| `_mmApplyDataIncremental` | function | [253](<../../public/mindmap.js#L253>) |
| `_mmApplyDataIncremental / callback@263` | function | [263](<../../public/mindmap.js#L263>) |
| `_mmApplyDataIncremental / callback@273` | function | [273](<../../public/mindmap.js#L273>) |
| `_mmApplyDataIncremental / callback@276` | function | [276](<../../public/mindmap.js#L276>) |
| `_mmApplyDataIncremental / callback@285` | function | [285](<../../public/mindmap.js#L285>) |
| `_mmApplyDataIncremental / callback@350` | function | [350](<../../public/mindmap.js#L350>) |
| `_mmApplyDataIncremental / callback@357` | function | [357](<../../public/mindmap.js#L357>) |
| `_mmApplyDataIncremental / callback@359` | function | [359](<../../public/mindmap.js#L359>) |
| `_mmApplyDataIncremental / callback@366` | function | [366](<../../public/mindmap.js#L366>) |
| `_mmApplyDataIncremental / callback@389` | function | [389](<../../public/mindmap.js#L389>) |
| `_mmApplyDataIncremental / callback@399` | function | [399](<../../public/mindmap.js#L399>) |
| `_mmApplyDataIncremental / callback@404` | function | [404](<../../public/mindmap.js#L404>) |
| `_mmApplyDataIncremental / callback@412` | function | [412](<../../public/mindmap.js#L412>) |
| `_mmFindExistingAncestor` | function | [427](<../../public/mindmap.js#L427>) |
| `up` | function | [430](<../../public/mindmap.js#L430>) |
| `_mmAddNodeToGraph` | function | [452](<../../public/mindmap.js#L452>) |
| `_mmAddEdgeToGraph` | function | [489](<../../public/mindmap.js#L489>) |
| `_mmSyncEdgeCell` | function | [533](<../../public/mindmap.js#L533>) |
| `showFileView` | function | [594](<../../public/mindmap.js#L594>) |
| `showFileView / callback@615` | function | [615](<../../public/mindmap.js#L615>) |
| `toggleMindMapView` | function | [640](<../../public/mindmap.js#L640>) |
| `_renderMindMapUI` | function | [649](<../../public/mindmap.js#L649>) |
| `mmMarkDirty` | function | [698](<../../public/mindmap.js#L698>) |
| `mmMarkDirty / callback@704` | function | [704](<../../public/mindmap.js#L704>) |
| `mmFlushDirty` | function | [708](<../../public/mindmap.js#L708>) |
| `_mmSyncEdgeField` | function | [717](<../../public/mindmap.js#L717>) |
| `mmCollectData` | function | [732](<../../public/mindmap.js#L732>) |
| `mmCollectData / callback@738` | function | [738](<../../public/mindmap.js#L738>) |
| `mmCollectData / callback@760` | function | [760](<../../public/mindmap.js#L760>) |
| `mmSave` | function | [784](<../../public/mindmap.js#L784>) |
| `mmUndo` | function | [819](<../../public/mindmap.js#L819>) |
| `mmRedo` | function | [850](<../../public/mindmap.js#L850>) |
| `mmApplyHistoryButtonState` | function | [881](<../../public/mindmap.js#L881>) |
| `mmUpdateHistoryButtons` | function | [895](<../../public/mindmap.js#L895>) |
| `callback@906` | function | [906](<../../public/mindmap.js#L906>) |
| `mmSetPortsVisible` | function | [919](<../../public/mindmap.js#L919>) |
| `mmSetPortsVisible / callback@922` | function | [922](<../../public/mindmap.js#L922>) |
| `mmSetPortsVisible / callback@922 / callback@925` | function | [925](<../../public/mindmap.js#L925>) |
| `mmToggleEdit` | function | [936](<../../public/mindmap.js#L936>) |
| `mmZoomToFit` | function | [981](<../../public/mindmap.js#L981>) |
| `mmSaveView` | function | [994](<../../public/mindmap.js#L994>) |
| `mmSaveViewDebounced` | function | [1006](<../../public/mindmap.js#L1006>) |
| `mmRestoreView` | function | [1011](<../../public/mindmap.js#L1011>) |
| `mmApplyRouter` | function | [1029](<../../public/mindmap.js#L1029>) |
| `mmApplyLayout` | function | [1043](<../../public/mindmap.js#L1043>) |
| `mmReRender` | function | [1058](<../../public/mindmap.js#L1058>) |
| `mmAutoLayout` | function | [1087](<../../public/mindmap.js#L1087>) |
| `_mmLayoutTree` | function | [1103](<../../public/mindmap.js#L1103>) |
| `_mmLayoutTree / callback@1107` | function | [1107](<../../public/mindmap.js#L1107>) |
| `_mmLayoutTree / callback@1119` | function | [1119](<../../public/mindmap.js#L1119>) |
| `_mmLayoutTree / callback@1129` | function | [1129](<../../public/mindmap.js#L1129>) |
| `_mmLayoutTree / callback@1131` | function | [1131](<../../public/mindmap.js#L1131>) |
| `_mmLayoutTree / callback@1139` | function | [1139](<../../public/mindmap.js#L1139>) |
| `_mmLayoutTree / callback@1140` | function | [1140](<../../public/mindmap.js#L1140>) |
| `_mmLayoutTree / callback@1140` | function | [1140](<../../public/mindmap.js#L1140>) |
| `subtreeSize` | function | [1150](<../../public/mindmap.js#L1150>) |
| `subtreeSize / callback@1160` | function | [1160](<../../public/mindmap.js#L1160>) |
| `place` | function | [1171](<../../public/mindmap.js#L1171>) |
| `place / callback@1190` | function | [1190](<../../public/mindmap.js#L1190>) |
| `place / callback@1196` | function | [1196](<../../public/mindmap.js#L1196>) |
| `_mmLayoutTree / callback@1205` | function | [1205](<../../public/mindmap.js#L1205>) |
| `_mmLayoutTree / callback@1213` | function | [1213](<../../public/mindmap.js#L1213>) |
| `_mmLayoutDagre` | function | [1220](<../../public/mindmap.js#L1220>) |
| `_mmLayoutDagre / callback@1224` | function | [1224](<../../public/mindmap.js#L1224>) |
| `_mmLayoutDagre / callback@1235` | function | [1235](<../../public/mindmap.js#L1235>) |
| `_mmLayoutDagre / callback@1244` | function | [1244](<../../public/mindmap.js#L1244>) |
| `_mmLayoutDagre / callback@1245` | function | [1245](<../../public/mindmap.js#L1245>) |
| `_mmLayoutDagre / callback@1246` | function | [1246](<../../public/mindmap.js#L1246>) |
| `_mmLayoutDagre / callback@1248` | function | [1248](<../../public/mindmap.js#L1248>) |
| `mmLayoutSubtree` | function | [1257](<../../public/mindmap.js#L1257>) |
| `dfs` | function | [1267](<../../public/mindmap.js#L1267>) |
| `dfs / callback@1269` | function | [1269](<../../public/mindmap.js#L1269>) |
| `mmLayoutSubtree / callback@1288` | function | [1288](<../../public/mindmap.js#L1288>) |
| `mmLayoutSubtree / callback@1297` | function | [1297](<../../public/mindmap.js#L1297>) |
| `mmLayoutSubtree / callback@1297 / callback@1300` | function | [1300](<../../public/mindmap.js#L1300>) |
| `subtreeSize` | function | [1315](<../../public/mindmap.js#L1315>) |
| `subtreeSize / callback@1324` | function | [1324](<../../public/mindmap.js#L1324>) |
| `place` | function | [1336](<../../public/mindmap.js#L1336>) |
| `place / callback@1349` | function | [1349](<../../public/mindmap.js#L1349>) |
| `place / callback@1354` | function | [1354](<../../public/mindmap.js#L1354>) |
| `mmLayoutSubtree / callback@1376` | function | [1376](<../../public/mindmap.js#L1376>) |
| `mmToast` | function | [1393](<../../public/mindmap.js#L1393>) |
| `mmToast / callback@1405` | function | [1405](<../../public/mindmap.js#L1405>) |
| `mmAddNodeBtn` | function | [1409](<../../public/mindmap.js#L1409>) |
| `mmAddNodeAt` | function | [1422](<../../public/mindmap.js#L1422>) |
| `mmShowEditor` | function | [1455](<../../public/mindmap.js#L1455>) |
| `mmShowEditor / callback@1477` | function | [1477](<../../public/mindmap.js#L1477>) |
| `mmShowEditor / callback@1481` | function | [1481](<../../public/mindmap.js#L1481>) |
| `mmShowEditor / callback@1506` | function | [1506](<../../public/mindmap.js#L1506>) |
| `sw.onclick` | function | [1507](<../../public/mindmap.js#L1507>) |
| `sw.onclick / callback@1509` | function | [1509](<../../public/mindmap.js#L1509>) |
| `close` | function | [1518](<../../public/mindmap.js#L1518>) |
| `apply` | function | [1519](<../../public/mindmap.js#L1519>) |
| `document.getElementById('mmEditorDel').onclick` | function | [1541](<../../public/mindmap.js#L1541>) |
| `ta.onkeydown` | function | [1546](<../../public/mindmap.js#L1546>) |
| `_mmInitRubberband` | function | [1556](<../../public/mindmap.js#L1556>) |
| `_mmInitRubberband / callback@1562` | function | [1562](<../../public/mindmap.js#L1562>) |
| `onMove` | function | [1604](<../../public/mindmap.js#L1604>) |
| `onUp` | function | [1618](<../../public/mindmap.js#L1618>) |
| `onUp / callback@1638` | function | [1638](<../../public/mindmap.js#L1638>) |
| `onUp / callback@1652` | function | [1652](<../../public/mindmap.js#L1652>) |
| `_mmInitRightPan` | function | [1671](<../../public/mindmap.js#L1671>) |
| `_mmInitRightPan / callback@1678` | function | [1678](<../../public/mindmap.js#L1678>) |
| `_mmInitRightPan / callback@1686` | function | [1686](<../../public/mindmap.js#L1686>) |
| `mmShowBatchMenu` | function | [1698](<../../public/mindmap.js#L1698>) |
| `action` | function | [1705](<../../public/mindmap.js#L1705>) |
| `action / callback@1708` | function | [1708](<../../public/mindmap.js#L1708>) |
| `mmShowBatchMenu / callback@1713` | function | [1713](<../../public/mindmap.js#L1713>) |
| `action` | function | [1714](<../../public/mindmap.js#L1714>) |
| `action / callback@1716` | function | [1716](<../../public/mindmap.js#L1716>) |
| `mmShowBatchMenu / callback@1720` | function | [1720](<../../public/mindmap.js#L1720>) |
| `action` | function | [1721](<../../public/mindmap.js#L1721>) |
| `action / callback@1723` | function | [1723](<../../public/mindmap.js#L1723>) |
| `action` | function | [1727](<../../public/mindmap.js#L1727>) |
| `action / callback@1730` | function | [1730](<../../public/mindmap.js#L1730>) |
| `action` | function | [1735](<../../public/mindmap.js#L1735>) |
| `mmShowBatchMenu / callback@1745` | function | [1745](<../../public/mindmap.js#L1745>) |
| `el.onmouseenter` | function | [1765](<../../public/mindmap.js#L1765>) |
| `el.onmouseleave` | function | [1766](<../../public/mindmap.js#L1766>) |
| `mmShowMenu` | function | [1779](<../../public/mindmap.js#L1779>) |
| `action` | function | [1787](<../../public/mindmap.js#L1787>) |
| `action` | function | [1788](<../../public/mindmap.js#L1788>) |
| `action` | function | [1789](<../../public/mindmap.js#L1789>) |
| `mmShowMenu / callback@1790` | function | [1790](<../../public/mindmap.js#L1790>) |
| `action` | function | [1791](<../../public/mindmap.js#L1791>) |
| `mmShowMenu / callback@1793` | function | [1793](<../../public/mindmap.js#L1793>) |
| `action` | function | [1794](<../../public/mindmap.js#L1794>) |
| `action` | function | [1796](<../../public/mindmap.js#L1796>) |
| `action` | function | [1798](<../../public/mindmap.js#L1798>) |
| `action` | function | [1799](<../../public/mindmap.js#L1799>) |
| `action` | function | [1800](<../../public/mindmap.js#L1800>) |
| `action` | function | [1802](<../../public/mindmap.js#L1802>) |
| `action` | function | [1803](<../../public/mindmap.js#L1803>) |
| `action` | function | [1809](<../../public/mindmap.js#L1809>) |
| `mmShowMenu / callback@1818` | function | [1818](<../../public/mindmap.js#L1818>) |
| `el.onmouseenter` | function | [1829](<../../public/mindmap.js#L1829>) |
| `el.onmouseleave` | function | [1830](<../../public/mindmap.js#L1830>) |
| `mmShowBlankMenu` | function | [1842](<../../public/mindmap.js#L1842>) |
| `action` | function | [1845](<../../public/mindmap.js#L1845>) |
| `el.onmouseenter` | function | [1858](<../../public/mindmap.js#L1858>) |
| `el.onmouseleave` | function | [1859](<../../public/mindmap.js#L1859>) |
| `el.onclick` | function | [1860](<../../public/mindmap.js#L1860>) |
| `mmHideMenu` | function | [1865](<../../public/mindmap.js#L1865>) |
| `mmShowEdgeMenu` | function | [1871](<../../public/mindmap.js#L1871>) |
| `mmShowEdgeMenu / callback@1888` | function | [1888](<../../public/mindmap.js#L1888>) |
| `action` | function | [1889](<../../public/mindmap.js#L1889>) |
| `action` | function | [1899](<../../public/mindmap.js#L1899>) |
| `mmShowEdgeMenu / callback@1909` | function | [1909](<../../public/mindmap.js#L1909>) |
| `action` | function | [1910](<../../public/mindmap.js#L1910>) |
| `action` | function | [1918](<../../public/mindmap.js#L1918>) |
| `action` | function | [1928](<../../public/mindmap.js#L1928>) |
| `action` | function | [1934](<../../public/mindmap.js#L1934>) |
| `action` | function | [1947](<../../public/mindmap.js#L1947>) |
| `action` | function | [1956](<../../public/mindmap.js#L1956>) |
| `action / callback@1957` | function | [1957](<../../public/mindmap.js#L1957>) |
| `action` | function | [1972](<../../public/mindmap.js#L1972>) |
| `mmShowEdgeMenu / callback@1989` | function | [1989](<../../public/mindmap.js#L1989>) |
| `el.onmouseenter` | function | [2000](<../../public/mindmap.js#L2000>) |
| `el.onmouseleave` | function | [2001](<../../public/mindmap.js#L2001>) |
| `el.onclick` | function | [2002](<../../public/mindmap.js#L2002>) |
| `mmAskMainChat` | function | [2016](<../../public/mindmap.js#L2016>) |
| `buildMindMapX6` | function | [2042](<../../public/mindmap.js#L2042>) |
| `createEdge` | function | [2088](<../../public/mindmap.js#L2088>) |
| `validateConnection` | function | [2099](<../../public/mindmap.js#L2099>) |
| `buildMindMapX6 / callback@2127` | function | [2127](<../../public/mindmap.js#L2127>) |
| `buildMindMapX6 / callback@2161` | function | [2161](<../../public/mindmap.js#L2161>) |
| `buildMindMapX6 / callback@2194` | function | [2194](<../../public/mindmap.js#L2194>) |
| `buildMindMapX6 / callback@2199` | function | [2199](<../../public/mindmap.js#L2199>) |
| `buildMindMapX6 / callback@2203` | function | [2203](<../../public/mindmap.js#L2203>) |
| `doFit` | function | [2220](<../../public/mindmap.js#L2220>) |
| `buildMindMapX6 / callback@2257` | function | [2257](<../../public/mindmap.js#L2257>) |
| `onResize` | function | [2264](<../../public/mindmap.js#L2264>) |
| `syncCanvasSize` | function | [2269](<../../public/mindmap.js#L2269>) |
| `onContainerResize` | function | [2289](<../../public/mindmap.js#L2289>) |
| `onContainerResize / callback@2291` | function | [2291](<../../public/mindmap.js#L2291>) |
| `buildMindMapX6 / callback@2303` | function | [2303](<../../public/mindmap.js#L2303>) |
| `buildMindMapX6 / callback@2313` | function | [2313](<../../public/mindmap.js#L2313>) |
| `buildMindMapX6 / callback@2319` | function | [2319](<../../public/mindmap.js#L2319>) |
| `buildMindMapX6 / callback@2319 / callback@2326` | function | [2326](<../../public/mindmap.js#L2326>) |
| `buildMindMapX6 / callback@2334` | function | [2334](<../../public/mindmap.js#L2334>) |
| `buildMindMapX6 / callback@2339` | function | [2339](<../../public/mindmap.js#L2339>) |
| `buildMindMapX6 / callback@2345` | function | [2345](<../../public/mindmap.js#L2345>) |
| `buildMindMapX6 / callback@2355` | function | [2355](<../../public/mindmap.js#L2355>) |
| `buildMindMapX6 / callback@2363` | function | [2363](<../../public/mindmap.js#L2363>) |
| `buildMindMapX6 / callback@2365` | function | [2365](<../../public/mindmap.js#L2365>) |
| `buildMindMapX6 / callback@2366` | function | [2366](<../../public/mindmap.js#L2366>) |
| `buildMindMapX6 / callback@2368` | function | [2368](<../../public/mindmap.js#L2368>) |
| `buildMindMapX6 / callback@2369` | function | [2369](<../../public/mindmap.js#L2369>) |
| `buildMindMapX6 / callback@2373` | function | [2373](<../../public/mindmap.js#L2373>) |
| `buildMindMapX6 / callback@2380` | function | [2380](<../../public/mindmap.js#L2380>) |
| `buildMindMapX6 / callback@2382` | function | [2382](<../../public/mindmap.js#L2382>) |
| `buildMindMapX6 / callback@2383` | function | [2383](<../../public/mindmap.js#L2383>) |
| `buildMindMapX6 / callback@2385` | function | [2385](<../../public/mindmap.js#L2385>) |
| `_mmStopInertia` | function | [2397](<../../public/mindmap.js#L2397>) |
| `_mmStartInertia` | function | [2398](<../../public/mindmap.js#L2398>) |
| `step` | function | [2401](<../../public/mindmap.js#L2401>) |
| `buildMindMapX6 / callback@2411` | function | [2411](<../../public/mindmap.js#L2411>) |
| `buildMindMapX6 / callback@2411 / callback@2455` | function | [2455](<../../public/mindmap.js#L2455>) |
| `buildMindMapX6 / callback@2411 / callback@2455 / callback@2456` | function | [2456](<../../public/mindmap.js#L2456>) |
| `preventDefault` | function | [2460](<../../public/mindmap.js#L2460>) |
| `buildMindMapX6 / callback@2486` | function | [2486](<../../public/mindmap.js#L2486>) |
| `buildMindMapX6 / callback@2539` | function | [2539](<../../public/mindmap.js#L2539>) |
| `callback@2606` | function | [2606](<../../public/mindmap.js#L2606>) |
| `mmIsMobile` | function | [2617](<../../public/mindmap.js#L2617>) |
| `mmRenderMenuSheet` | function | [2628](<../../public/mindmap.js#L2628>) |
| `renderItems` | function | [2639](<../../public/mindmap.js#L2639>) |
| `renderItems / callback@2640` | function | [2640](<../../public/mindmap.js#L2640>) |
| `el.ontouchstart` | function | [2649](<../../public/mindmap.js#L2649>) |
| `el.ontouchend` | function | [2650](<../../public/mindmap.js#L2650>) |
| `el.onclick` | function | [2682](<../../public/mindmap.js#L2682>) |
| `el.onclick` | function | [2690](<../../public/mindmap.js#L2690>) |
| `mmRenderMenuSheet / callback@2704` | function | [2704](<../../public/mindmap.js#L2704>) |
| `mmAddSubmenuItem` | function | [2708](<../../public/mindmap.js#L2708>) |
| `mmAddSubmenuItem / callback@2714` | function | [2714](<../../public/mindmap.js#L2714>) |
| `el.onmouseenter` | function | [2717](<../../public/mindmap.js#L2717>) |
| `el.onmouseleave` | function | [2718](<../../public/mindmap.js#L2718>) |
| `el.onclick` | function | [2719](<../../public/mindmap.js#L2719>) |
| `wrap.onmouseenter` | function | [2748](<../../public/mindmap.js#L2748>) |
| `wrap.onmouseleave` | function | [2758](<../../public/mindmap.js#L2758>) |
| `mmShowSettingsMenu` | function | [2765](<../../public/mindmap.js#L2765>) |
| `mmShowSettingsMenu / callback@2768` | function | [2768](<../../public/mindmap.js#L2768>) |
| `action` | function | [2769](<../../public/mindmap.js#L2769>) |
| `mmShowSettingsMenu / callback@2772` | function | [2772](<../../public/mindmap.js#L2772>) |
| `action` | function | [2773](<../../public/mindmap.js#L2773>) |
| `action` | function | [2777](<../../public/mindmap.js#L2777>) |
| `action` | function | [2778](<../../public/mindmap.js#L2778>) |
| `mmShowSettingsMenu / callback@2795` | function | [2795](<../../public/mindmap.js#L2795>) |
| `el.onmouseenter` | function | [2806](<../../public/mindmap.js#L2806>) |
| `el.onmouseleave` | function | [2807](<../../public/mindmap.js#L2807>) |
| `el.onclick` | function | [2808](<../../public/mindmap.js#L2808>) |
| `mmSelectCell` | function | [2823](<../../public/mindmap.js#L2823>) |
| `mmClearSelection` | function | [2829](<../../public/mindmap.js#L2829>) |
| `mmUpdateMobileBar` | function | [2836](<../../public/mindmap.js#L2836>) |
| `action` | function | [2862](<../../public/mindmap.js#L2862>) |
| `action` | function | [2863](<../../public/mindmap.js#L2863>) |
| `action` | function | [2864](<../../public/mindmap.js#L2864>) |
| `action` | function | [2865](<../../public/mindmap.js#L2865>) |
| `action` | function | [2866](<../../public/mindmap.js#L2866>) |
| `preventDefault` | function | [2867](<../../public/mindmap.js#L2867>) |
| `action` | function | [2870](<../../public/mindmap.js#L2870>) |
| `action` | function | [2873](<../../public/mindmap.js#L2873>) |
| `preventDefault` | function | [2874](<../../public/mindmap.js#L2874>) |
| `action` | function | [2877](<../../public/mindmap.js#L2877>) |
| `action / callback@2878` | function | [2878](<../../public/mindmap.js#L2878>) |
| `action` | function | [2888](<../../public/mindmap.js#L2888>) |
| `mmUpdateMobileBar / callback@2890` | function | [2890](<../../public/mindmap.js#L2890>) |
| `mmUpdateMobileBar / callback@2894` | function | [2894](<../../public/mindmap.js#L2894>) |
| `mmBarAction` | function | [2898](<../../public/mindmap.js#L2898>) |
| `mmCancelConnect` | function | [2904](<../../public/mindmap.js#L2904>) |
| `mmMobileConnectTo` | function | [2910](<../../public/mindmap.js#L2910>) |
| `mmShowLabelEditor` | function | [2933](<../../public/mindmap.js#L2933>) |
| `close` | function | [2956](<../../public/mindmap.js#L2956>) |
| `apply` | function | [2957](<../../public/mindmap.js#L2957>) |
| `input.onkeydown` | function | [2964](<../../public/mindmap.js#L2964>) |
| `mmAddChildNode` | function | [2975](<../../public/mindmap.js#L2975>) |
| `mmChangeNodeType` | function | [3027](<../../public/mindmap.js#L3027>) |
| `mmChangeNodeColor` | function | [3046](<../../public/mindmap.js#L3046>) |
| `mmToggleCollapse` | function | [3059](<../../public/mindmap.js#L3059>) |
| `mmToggleCollapse / callback@3066` | function | [3066](<../../public/mindmap.js#L3066>) |
| `mmToggleCollapse / callback@3066 / callback@3071` | function | [3071](<../../public/mindmap.js#L3071>) |
| `_mmGetDescendants` | function | [3081](<../../public/mindmap.js#L3081>) |
| `collect` | function | [3086](<../../public/mindmap.js#L3086>) |
| `collect / callback@3088` | function | [3088](<../../public/mindmap.js#L3088>) |
| `mmToast` | function | [3106](<../../public/mindmap.js#L3106>) |
| `mmToast / callback@3115` | function | [3115](<../../public/mindmap.js#L3115>) |

## public/money.js

浏览器页面、交互与展示；20 行；[打开文件](<../../public/money.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/money.js#L2>) |
| `isCny` | function | [4](<../../public/money.js#L4>) |
| `amount` | function | [7](<../../public/money.js#L7>) |
| `format` | function | [13](<../../public/money.js#L13>) |

## public/onboarding.css

浏览器页面、交互与展示；33 行；[打开文件](<../../public/onboarding.css#L1>)。

## public/onboarding.js

浏览器页面、交互与展示；98 行；[打开文件](<../../public/onboarding.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/onboarding.js#L2>) |
| `$` | function | [5](<../../public/onboarding.js#L5>) |
| `steps` | function | [13](<../../public/onboarding.js#L13>) |
| `seen` | function | [31](<../../public/onboarding.js#L31>) |
| `close` | function | [32](<../../public/onboarding.js#L32>) |
| `render` | function | [37](<../../public/onboarding.js#L37>) |
| `$("#lab-guide-prev").onclick` | function | [47](<../../public/onboarding.js#L47>) |
| `$("#lab-guide-next").onclick` | function | [48](<../../public/onboarding.js#L48>) |
| `open` | function | [53](<../../public/onboarding.js#L53>) |
| `callback@2 / callback@60` | function | [60](<../../public/onboarding.js#L60>) |
| `callback@2 / callback@61` | function | [61](<../../public/onboarding.js#L61>) |
| `callback@2 / callback@69` | function | [69](<../../public/onboarding.js#L69>) |
| `callback@2 / callback@72` | function | [72](<../../public/onboarding.js#L72>) |
| `window.pushSettingsView` | function | [86](<../../public/onboarding.js#L86>) |
| `callback@2 / callback@97` | function | [97](<../../public/onboarding.js#L97>) |

## public/personal.css

浏览器页面、交互与展示；188 行；[打开文件](<../../public/personal.css#L1>)。

## public/personal.js

浏览器页面、交互与展示；354 行；[打开文件](<../../public/personal.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@2` | function | [2](<../../public/personal.js#L2>) |
| `$` | function | [4](<../../public/personal.js#L4>) |
| `escape` | function | [5](<../../public/personal.js#L5>) |
| `escape / callback@8` | function | [8](<../../public/personal.js#L8>) |
| `topicId` | function | [40](<../../public/personal.js#L40>) |
| `notice` | function | [41](<../../public/personal.js#L41>) |
| `researchURL` | function | [44](<../../public/personal.js#L44>) |
| `api` | function | [49](<../../public/personal.js#L49>) |
| `ensureTopic` | function | [72](<../../public/personal.js#L72>) |
| `refresh` | function | [76](<../../public/personal.js#L76>) |
| `refresh / callback@96` | function | [96](<../../public/personal.js#L96>) |
| `heading` | function | [108](<../../public/personal.js#L108>) |
| `mount` | function | [111](<../../public/personal.js#L111>) |
| `$("#pa-close").onclick` | function | [114](<../../public/personal.js#L114>) |
| `action` | function | [117](<../../public/personal.js#L117>) |
| `openProject` | function | [129](<../../public/personal.js#L129>) |
| `openProject / callback@141` | function | [141](<../../public/personal.js#L141>) |
| `$("#pa-attach").onclick` | function | [152](<../../public/personal.js#L152>) |
| `$("#pa-attach").onclick / callback@153` | function | [153](<../../public/personal.js#L153>) |
| `$("#pa-new-project").onclick` | function | [160](<../../public/personal.js#L160>) |
| `$("#pa-new-project").onclick / callback@161` | function | [161](<../../public/personal.js#L161>) |
| `$("#pa-project-form").onsubmit` | function | [167](<../../public/personal.js#L167>) |
| `$("#pa-project-form").onsubmit / callback@169` | function | [169](<../../public/personal.js#L169>) |
| `openMemories` | function | [184](<../../public/personal.js#L184>) |
| `scopeKind` | function | [189](<../../public/personal.js#L189>) |
| `scopeLabel` | function | [190](<../../public/personal.js#L190>) |
| `openMemories / callback@192` | function | [192](<../../public/personal.js#L192>) |
| `openMemories / callback@200` | function | [200](<../../public/personal.js#L200>) |
| `$("#pa-memory-filter").onchange` | function | [207](<../../public/personal.js#L207>) |
| `$("#pa-memory-reset").onclick` | function | [212](<../../public/personal.js#L212>) |
| `$("#pa-memory-list").onclick` | function | [219](<../../public/personal.js#L219>) |
| `$("#pa-memory-list").onclick / callback@227` | function | [227](<../../public/personal.js#L227>) |
| `$("#pa-memory-list").onclick / callback@231` | function | [231](<../../public/personal.js#L231>) |
| `$("#pa-memory-list").onclick / callback@243` | function | [243](<../../public/personal.js#L243>) |
| `$("#pa-memory-list").onclick / callback@249` | function | [249](<../../public/personal.js#L249>) |
| `$("#pa-memory-list").onclick / callback@249 / callback@253` | function | [253](<../../public/personal.js#L253>) |
| `$("#pa-memory-form").onsubmit` | function | [260](<../../public/personal.js#L260>) |
| `$("#pa-memory-form").onsubmit / callback@262` | function | [262](<../../public/personal.js#L262>) |
| `openContext` | function | [276](<../../public/personal.js#L276>) |
| `openContext / callback@286` | function | [286](<../../public/personal.js#L286>) |
| `openContext / callback@289` | function | [289](<../../public/personal.js#L289>) |
| `$("#pa-agent-button").onclick` | function | [294](<../../public/personal.js#L294>) |
| `$("#pa-agent-button").onclick / callback@294` | function | [294](<../../public/personal.js#L294>) |
| `$("#pa-handoff-button").onclick` | function | [295](<../../public/personal.js#L295>) |
| `$("#pa-context-button").onclick` | function | [299](<../../public/personal.js#L299>) |
| `$("#pa-context-button").onclick / callback@299` | function | [299](<../../public/personal.js#L299>) |
| `$("#pa-project-button").onclick` | function | [300](<../../public/personal.js#L300>) |
| `$("#pa-project-button").onclick / callback@301` | function | [301](<../../public/personal.js#L301>) |
| `$("#pa-memory-button").onclick` | function | [302](<../../public/personal.js#L302>) |
| `$("#pa-memory-button").onclick / callback@303` | function | [303](<../../public/personal.js#L303>) |
| `$("#pa-research-button").onclick` | function | [304](<../../public/personal.js#L304>) |
| `$("#pa-research-status").onclick` | function | [312](<../../public/personal.js#L312>) |
| `fitSidebar` | function | [318](<../../public/personal.js#L318>) |
| `init` | function | [323](<../../public/personal.js#L323>) |
| `callback@2 / callback@332` | function | [332](<../../public/personal.js#L332>) |
| `callback@2 / callback@333` | function | [333](<../../public/personal.js#L333>) |
| `callback@2 / callback@334` | function | [334](<../../public/personal.js#L334>) |
| `callback@2 / callback@335` | function | [335](<../../public/personal.js#L335>) |
| `callback@2 / callback@351` | function | [351](<../../public/personal.js#L351>) |

## public/research.css

浏览器页面、交互与展示；823 行；[打开文件](<../../public/research.css#L1>)。

## public/research.html

浏览器页面、交互与展示；247 行；[打开文件](<../../public/research.html#L1>)。

## public/research.js

浏览器页面、交互与展示；465 行；[打开文件](<../../public/research.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `$` | function | [2](<../../public/research.js#L2>) |
| `escapeHTML` | function | [3](<../../public/research.js#L3>) |
| `escapeHTML / callback@6` | function | [6](<../../public/research.js#L6>) |
| `badge` | function | [41](<../../public/research.js#L41>) |
| `api` | function | [44](<../../public/research.js#L44>) |
| `notice` | function | [59](<../../public/research.js#L59>) |
| `action` | function | [63](<../../public/research.js#L63>) |
| `selectionCount` | function | [73](<../../public/research.js#L73>) |
| `refreshSources` | function | [77](<../../public/research.js#L77>) |
| `refreshSources / callback@78` | function | [78](<../../public/research.js#L78>) |
| `refreshSources / callback@80` | function | [80](<../../public/research.js#L80>) |
| `refreshSources / callback@81` | function | [81](<../../public/research.js#L81>) |
| `refreshSources / callback@83` | function | [83](<../../public/research.js#L83>) |
| `refreshSources / callback@87` | function | [87](<../../public/research.js#L87>) |
| `refreshSources / callback@88` | function | [88](<../../public/research.js#L88>) |
| `refreshSources / callback@93` | function | [93](<../../public/research.js#L93>) |
| `refreshTasks` | function | [100](<../../public/research.js#L100>) |
| `refreshTasks / callback@105` | function | [105](<../../public/research.js#L105>) |
| `loadTask` | function | [111](<../../public/research.js#L111>) |
| `renderTask` | function | [130](<../../public/research.js#L130>) |
| `renderTask / callback@165` | function | [165](<../../public/research.js#L165>) |
| `renderTask / callback@170` | function | [170](<../../public/research.js#L170>) |
| `renderTask / callback@175` | function | [175](<../../public/research.js#L175>) |
| `renderTask / callback@181` | function | [181](<../../public/research.js#L181>) |
| `renderTask / callback@186` | function | [186](<../../public/research.js#L186>) |
| `renderTask / callback@186 / callback@187` | function | [187](<../../public/research.js#L187>) |
| `renderTask / callback@193` | function | [193](<../../public/research.js#L193>) |
| `renderTask / callback@216` | function | [216](<../../public/research.js#L216>) |
| `editSource` | function | [222](<../../public/research.js#L222>) |
| `inspectMemory` | function | [234](<../../public/research.js#L234>) |
| `inspectMemory / callback@235` | function | [235](<../../public/research.js#L235>) |
| `inspectMemory / callback@242` | function | [242](<../../public/research.js#L242>) |
| `inspectEvidence` | function | [248](<../../public/research.js#L248>) |
| `inspectEvidence / callback@253` | function | [253](<../../public/research.js#L253>) |
| `refreshStatus` | function | [256](<../../public/research.js#L256>) |
| `callback@263` | function | [263](<../../public/research.js#L263>) |
| `callback@263 / callback@271` | function | [271](<../../public/research.js#L271>) |
| `callback@263 / callback@273` | function | [273](<../../public/research.js#L273>) |
| `callback@263 / callback@275` | function | [275](<../../public/research.js#L275>) |
| `callback@263 / callback@277` | function | [277](<../../public/research.js#L277>) |
| `callback@263 / callback@282` | function | [282](<../../public/research.js#L282>) |
| `callback@292` | function | [292](<../../public/research.js#L292>) |
| `$("#upload-button").onclick` | function | [299](<../../public/research.js#L299>) |
| `$("#paste-button").onclick` | function | [300](<../../public/research.js#L300>) |
| `$("#paste-button").onclick / callback@301` | function | [301](<../../public/research.js#L301>) |
| `$("#file-input").onchange` | function | [302](<../../public/research.js#L302>) |
| `$("#file-input").onchange / callback@303` | function | [303](<../../public/research.js#L303>) |
| `$("#demo-button").onclick` | function | [319](<../../public/research.js#L319>) |
| `$("#demo-button").onclick / callback@320` | function | [320](<../../public/research.js#L320>) |
| `$("#demo-button").onclick / callback@320 / callback@324` | function | [324](<../../public/research.js#L324>) |
| `$("#demo-button").onclick / callback@320 / callback@325` | function | [325](<../../public/research.js#L325>) |
| `$("#editor-form").onsubmit` | function | [331](<../../public/research.js#L331>) |
| `$("#editor-form").onsubmit / callback@333` | function | [333](<../../public/research.js#L333>) |
| `$("#delete-source").onclick` | function | [352](<../../public/research.js#L352>) |
| `$("#delete-source").onclick / callback@353` | function | [353](<../../public/research.js#L353>) |
| `$("#run-button").onclick` | function | [361](<../../public/research.js#L361>) |
| `$("#run-button").onclick / callback@362` | function | [362](<../../public/research.js#L362>) |
| `$("#refresh-button").onclick` | function | [375](<../../public/research.js#L375>) |
| `$("#refresh-button").onclick / callback@376` | function | [376](<../../public/research.js#L376>) |
| `$("#cancel-button").onclick` | function | [381](<../../public/research.js#L381>) |
| `$("#cancel-button").onclick / callback@382` | function | [382](<../../public/research.js#L382>) |
| `$("#resume-button").onclick` | function | [386](<../../public/research.js#L386>) |
| `$("#resume-button").onclick / callback@387` | function | [387](<../../public/research.js#L387>) |
| `$("#export-button").onclick` | function | [391](<../../public/research.js#L391>) |
| `$("#settings-button").onclick` | function | [404](<../../public/research.js#L404>) |
| `$("#settings-button").onclick / callback@405` | function | [405](<../../public/research.js#L405>) |
| `$("#settings-form").onsubmit` | function | [417](<../../public/research.js#L417>) |
| `$("#settings-form").onsubmit / callback@419` | function | [419](<../../public/research.js#L419>) |
| `$("#docs-button").onclick` | function | [426](<../../public/research.js#L426>) |
| `$("#docs-button").onclick / callback@427` | function | [427](<../../public/research.js#L427>) |
| `init` | function | [434](<../../public/research.js#L434>) |
| `callback@452` | function | [452](<../../public/research.js#L452>) |
| `callback@453` | function | [453](<../../public/research.js#L453>) |

## public/workspace.css

浏览器页面、交互与展示；136 行；[打开文件](<../../public/workspace.css#L1>)。

## public_access.py

启动、HTTP、模型和外围基础设施；280 行；[打开文件](<../../public_access.py#L1>)。

依赖：`base64`, `contextlib`, `datetime`, `db`, `file_delivery`, `json`, `llm`, `os`, `pathlib`, `project_identity`, `re`, `sqlite3`, `threading`, `tools.task_context`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `enabled` | function | [24](<../../public_access.py#L24>) |
| `app_info` | function | [28](<../../public_access.py#L28>) |
| `tool_allowed` | function | [69](<../../public_access.py#L69>) |
| `contained` | function | [73](<../../public_access.py#L73>) |
| `workspace` | function | [78](<../../public_access.py#L78>) |
| `resolve_file` | function | [88](<../../public_access.py#L88>) |
| `check_tool` | function | [97](<../../public_access.py#L97>) |
| `reserve_model_call` | function | [121](<../../public_access.py#L121>) |
| `_error` | function | [143](<../../public_access.py#L143>) |
| `guard` | function | [148](<../../public_access.py#L148>) |
| `files` | function | [201](<../../public_access.py#L201>) |
| `handle_body` | function | [238](<../../public_access.py#L238>) |

## reminder_worker.py

启动、HTTP、模型和外围基础设施；68 行；[打开文件](<../../reminder_worker.py#L1>)。

依赖：`json`, `os`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `init` | function | [11](<../../reminder_worker.py#L11>) |
| `_load` | function | [19](<../../reminder_worker.py#L19>) |
| `_save` | function | [27](<../../reminder_worker.py#L27>) |
| `add_reminder` | function | [34](<../../reminder_worker.py#L34>) |
| `start_worker` | function | [46](<../../reminder_worker.py#L46>) |
| `start_worker._loop` | function | [48](<../../reminder_worker.py#L48>) |

## research/__init__.py

研究工作流、资料、证据与版本；1 行；[打开文件](<../../research/__init__.py#L1>)。

## research/api.py

研究工作流、资料、证据与版本；105 行；[打开文件](<../../research/api.py#L1>)。

依赖：`base64`, `io`, `json`, `llm`, `pathlib`, `personal.store`, `pypdf`, `research.engine`, `research.settings`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_one` | function | [12](<../../research/api.py#L12>) |
| `handle` | function | [16](<../../research/api.py#L16>) |

## research/context.py

研究工作流、资料、证据与版本；59 行；[打开文件](<../../research/context.py#L1>)。

依赖：`json`, `research.model`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ToolHistory` | class | [7](<../../research/context.py#L7>) |
| `ToolHistory.__init__` | function | [8](<../../research/context.py#L8>) |
| `ToolHistory.append` | function | [13](<../../research/context.py#L13>) |
| `ToolHistory.restore` | function | [20](<../../research/context.py#L20>) |
| `ToolHistory.compact` | function | [27](<../../research/context.py#L27>) |
| `ToolHistory.prepare` | function | [42](<../../research/context.py#L42>) |

## research/engine.py

研究工作流、资料、证据与版本；387 行；[打开文件](<../../research/engine.py#L1>)。

依赖：`concurrent.futures`, `intelligence.runtime`, `json`, `pathlib`, `re`, `research.context`, `research.evidence`, `research.model`, `research.settings`, `research.store`, `task.dag`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `schema` | function | [20](<../../research/engine.py#L20>) |
| `ResearchEngine` | class | [46](<../../research/engine.py#L46>) |
| `ResearchEngine.__init__` | function | [47](<../../research/engine.py#L47>) |
| `ResearchEngine.dag` | function | [53](<../../research/engine.py#L53>) |
| `ResearchEngine._settings` | function | [56](<../../research/engine.py#L56>) |
| `ResearchEngine._plan` | function | [65](<../../research/engine.py#L65>) |
| `ResearchEngine._resume_nodes` | function | [96](<../../research/engine.py#L96>) |
| `ResearchEngine._node` | function | [115](<../../research/engine.py#L115>) |
| `ResearchEngine.run` | function | [191](<../../research/engine.py#L191>) |
| `ResearchEngine.run.collect` | function | [233](<../../research/engine.py#L233>) |
| `ResearchService` | class | [309](<../../research/engine.py#L309>) |
| `ResearchService.__init__` | function | [310](<../../research/engine.py#L310>) |
| `ResearchService.start` | function | [318](<../../research/engine.py#L318>) |
| `ResearchService.resume` | function | [327](<../../research/engine.py#L327>) |
| `ResearchService.resume.execute` | function | [337](<../../research/engine.py#L337>) |
| `ResearchService.cancel` | function | [356](<../../research/engine.py#L356>) |
| `ResearchService.close` | function | [364](<../../research/engine.py#L364>) |
| `close_services` | function | [375](<../../research/engine.py#L375>) |
| `get_service` | function | [382](<../../research/engine.py#L382>) |

## research/evaluate.py

研究工作流、资料、证据与版本；156 行；[打开文件](<../../research/evaluate.py#L1>)。

依赖：`argparse`, `datetime`, `hashlib`, `json`, `pathlib`, `platform`, `re`, `research.context`, `research.engine`, `research.model`, `research.store`, `tempfile`, `time`, `tools.order_memory_core`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fixtures` | function | [22](<../../research/evaluate.py#L22>) |
| `score` | function | [38](<../../research/evaluate.py#L38>) |
| `live` | function | [54](<../../research/evaluate.py#L54>) |
| `offline` | function | [79](<../../research/evaluate.py#L79>) |
| `main` | function | [134](<../../research/evaluate.py#L134>) |

## research/evidence.py

研究工作流、资料、证据与版本；86 行；[打开文件](<../../research/evidence.py#L1>)。

依赖：`hashlib`, `json`, `re`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `locate_quote` | function | [7](<../../research/evidence.py#L7>) |
| `verify_claims` | function | [22](<../../research/evidence.py#L22>) |
| `render_report` | function | [72](<../../research/evidence.py#L72>) |

## research/legacy.py

研究工作流、资料、证据与版本；31 行；[打开文件](<../../research/legacy.py#L1>)。

依赖：`json`, `pathlib`, `research.model`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `task_callback` | function | [8](<../../research/legacy.py#L8>) |
| `task_callback.prompt` | function | [16](<../../research/legacy.py#L16>) |

## research/model.py

研究工作流、资料、证据与版本；180 行；[打开文件](<../../research/model.py#L1>)。

依赖：`dataclasses`, `json`, `llm`, `public_access`, `re`, `threading`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `BudgetExceeded` | class | [14](<../../research/model.py#L14>) |
| `Cancelled` | class | [18](<../../research/model.py#L18>) |
| `parse_json` | function | [22](<../../research/model.py#L22>) |
| `estimate_tokens` | function | [33](<../../research/model.py#L33>) |
| `Budget` | class | [39](<../../research/model.py#L39>) |
| `Budget.check` | function | [50](<../../research/model.py#L50>) |
| `Budget.reserve` | function | [58](<../../research/model.py#L58>) |
| `Budget.record` | function | [66](<../../research/model.py#L66>) |
| `Budget.metrics` | function | [70](<../../research/model.py#L70>) |
| `ModelClient` | class | [77](<../../research/model.py#L77>) |
| `ModelClient.__init__` | function | [78](<../../research/model.py#L78>) |
| `ModelClient.complete` | function | [81](<../../research/model.py#L81>) |
| `ModelClient.json` | function | [176](<../../research/model.py#L176>) |

## research/settings.py

研究工作流、资料、证据与版本；47 行；[打开文件](<../../research/settings.py#L1>)。

依赖：`config_files`, `json`, `re`, `server`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `save_settings` | function | [13](<../../research/settings.py#L13>) |

## research/store.py

研究工作流、资料、证据与版本；411 行；[打开文件](<../../research/store.py#L1>)。

依赖：`collections`, `contextlib`, `hashlib`, `json`, `math`, `memory.file_slicer`, `pathlib`, `re`, `sqlite3`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `encode` | function | [16](<../../research/store.py#L16>) |
| `terms` | function | [20](<../../research/store.py#L20>) |
| `excerpt` | function | [31](<../../research/store.py#L31>) |
| `Store` | class | [72](<../../research/store.py#L72>) |
| `Store.__init__` | function | [73](<../../research/store.py#L73>) |
| `Store.connect` | function | [80](<../../research/store.py#L80>) |
| `Store.sources` | function | [94](<../../research/store.py#L94>) |
| `Store.source` | function | [100](<../../research/store.py#L100>) |
| `Store.upsert_source` | function | [114](<../../research/store.py#L114>) |
| `Store._invalidate` | function | [152](<../../research/store.py#L152>) |
| `Store.delete_source` | function | [166](<../../research/store.py#L166>) |
| `Store.ensure_summaries` | function | [175](<../../research/store.py#L175>) |
| `Store.memory` | function | [204](<../../research/store.py#L204>) |
| `Store.read_memory` | function | [211](<../../research/store.py#L211>) |
| `Store.retrieve` | function | [227](<../../research/store.py#L227>) |
| `Store.create_task` | function | [271](<../../research/store.py#L271>) |
| `Store.task` | function | [290](<../../research/store.py#L290>) |
| `Store.tasks` | function | [302](<../../research/store.py#L302>) |
| `Store.update_task` | function | [307](<../../research/store.py#L307>) |
| `Store.request_cancel` | function | [317](<../../research/store.py#L317>) |
| `Store.fail_active_task` | function | [329](<../../research/store.py#L329>) |
| `Store.finish_task` | function | [334](<../../research/store.py#L334>) |
| `Store._event` | function | [360](<../../research/store.py#L360>) |
| `Store.event` | function | [364](<../../research/store.py#L364>) |
| `Store.events` | function | [368](<../../research/store.py#L368>) |
| `Store.save_output` | function | [373](<../../research/store.py#L373>) |
| `Store.read_output` | function | [380](<../../research/store.py#L380>) |
| `Store.track_sources` | function | [387](<../../research/store.py#L387>) |
| `Store.changed_nodes` | function | [393](<../../research/store.py#L393>) |
| `Store.save_claims` | function | [399](<../../research/store.py#L399>) |
| `Store.recover_interrupted` | function | [406](<../../research/store.py#L406>) |

## restart.bat

启动、HTTP、模型和外围基础设施；8 行；[打开文件](<../../restart.bat#L1>)。

## rpc_server.py

启动、HTTP、模型和外围基础设施；19 行；[打开文件](<../../rpc_server.py#L1>)。

依赖：`os`, `server`, `sys`。

## rules_engine/rule_worker.py

独立规则与自动执行服务；198 行；[打开文件](<../../rules_engine/rule_worker.py#L1>)。

依赖：`argparse`, `json`, `os`, `run_rules`, `state_probe`, `sys`, `threading`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_json` | function | [43](<../../rules_engine/rule_worker.py#L43>) |
| `save_json` | function | [51](<../../rules_engine/rule_worker.py#L51>) |
| `fetch_msg_count` | function | [58](<../../rules_engine/rule_worker.py#L58>) |
| `fire_reminder` | function | [75](<../../rules_engine/rule_worker.py#L75>) |
| `check_once` | function | [88](<../../rules_engine/rule_worker.py#L88>) |
| `check_rules_for_topic` | function | [131](<../../rules_engine/rule_worker.py#L131>) |
| `start_in_thread` | function | [154](<../../rules_engine/rule_worker.py#L154>) |
| `start_in_thread._loop` | function | [162](<../../rules_engine/rule_worker.py#L162>) |
| `main` | function | [176](<../../rules_engine/rule_worker.py#L176>) |

## rules_engine/run_rules.py

独立规则与自动执行服务；213 行；[打开文件](<../../rules_engine/run_rules.py#L1>)。

依赖：`argparse`, `ast`, `json`, `os`, `re`, `state_probe`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `load_rules` | function | [24](<../../rules_engine/run_rules.py#L24>) |
| `safe_eval` | function | [29](<../../rules_engine/run_rules.py#L29>) |
| `build_env` | function | [52](<../../rules_engine/run_rules.py#L52>) |
| `format_hint` | function | [148](<../../rules_engine/run_rules.py#L148>) |
| `main` | function | [157](<../../rules_engine/run_rules.py#L157>) |

## rules_engine/state_probe.py

独立规则与自动执行服务；143 行；[打开文件](<../../rules_engine/state_probe.py#L1>)。

依赖：`argparse`, `json`, `os`, `sys`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fetch_json` | function | [23](<../../rules_engine/state_probe.py#L23>) |
| `probe` | function | [32](<../../rules_engine/state_probe.py#L32>) |
| `summarize` | function | [89](<../../rules_engine/state_probe.py#L89>) |
| `main` | function | [123](<../../rules_engine/state_probe.py#L123>) |

## scripts/audit_evidence_semantics.py

开发、验收与文档脚本；102 行；[打开文件](<../../scripts/audit_evidence_semantics.py#L1>)。

依赖：`argparse`, `hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [32](<../../scripts/audit_evidence_semantics.py#L32>) |
| `main.review` | function | [81](<../../scripts/audit_evidence_semantics.py#L81>) |

## scripts/audit_live_writing.py

开发、验收与文档脚本；245 行；[打开文件](<../../scripts/audit_live_writing.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `docx`, `hashlib`, `json`, `os`, `pathlib`, `re`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [57](<../../scripts/audit_live_writing.py#L57>) |
| `documents` | function | [61](<../../scripts/audit_live_writing.py#L61>) |
| `run` | function | [83](<../../scripts/audit_live_writing.py#L83>) |
| `run.request` | function | [89](<../../scripts/audit_live_writing.py#L89>) |
| `run.execute` | function | [113](<../../scripts/audit_live_writing.py#L113>) |
| `main` | function | [219](<../../scripts/audit_live_writing.py#L219>) |

## scripts/check_homework_review.py

开发、验收与文档脚本；90 行；[打开文件](<../../scripts/check_homework_review.py#L1>)。

依赖：`argparse`, `hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sqlite3`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PermissiveReviewer` | class | [25](<../../scripts/check_homework_review.py#L25>) |
| `PermissiveReviewer.json` | function | [26](<../../scripts/check_homework_review.py#L26>) |
| `main` | function | [33](<../../scripts/check_homework_review.py#L33>) |

## scripts/check_jev.py

开发、验收与文档脚本；56 行；[打开文件](<../../scripts/check_jev.py#L1>)。

依赖：`getpass`, `intelligence.config`, `intelligence.jev`, `json`, `pathlib`, `sys`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `NoRedirect` | class | [15](<../../scripts/check_jev.py#L15>) |
| `NoRedirect.redirect_request` | function | [16](<../../scripts/check_jev.py#L16>) |
| `main` | function | [20](<../../scripts/check_jev.py#L20>) |

## scripts/check_terminal_review.py

开发、验收与文档脚本；49 行；[打开文件](<../../scripts/check_terminal_review.py#L1>)。

依赖：`hashlib`, `intelligence.config`, `intelligence.runtime`, `json`, `llm`, `pathlib`, `personal.budget`, `shutil`, `sys`, `tempfile`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [21](<../../scripts/check_terminal_review.py#L21>) |

## scripts/eval_campaign_report.py

开发、验收与文档脚本；122 行；[打开文件](<../../scripts/eval_campaign_report.py#L1>)。

依赖：`argparse`, `json`, `math`, `pathlib`, `random`, `scripts.eval_feature_matrix`, `scripts.eval_live_matrix`, `statistics`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `percentile` | function | [16](<../../scripts/eval_campaign_report.py#L16>) |
| `describe` | function | [21](<../../scripts/eval_campaign_report.py#L21>) |
| `paired` | function | [44](<../../scripts/eval_campaign_report.py#L44>) |
| `paired.compare` | function | [52](<../../scripts/eval_campaign_report.py#L52>) |
| `main` | function | [65](<../../scripts/eval_campaign_report.py#L65>) |
| `main.read` | function | [67](<../../scripts/eval_campaign_report.py#L67>) |

## scripts/eval_feature_matrix.py

开发、验收与文档脚本；295 行；[打开文件](<../../scripts/eval_feature_matrix.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `datetime`, `docx`, `hashlib`, `intelligence.requirements`, `intelligence.router`, `intelligence.text_requirements`, `intelligence.verification`, `itertools`, `json`, `math`, `os`, `pathlib`, `personal.context`, `personal.store`, `platform`, `research.context`, `research.store`, `shutil`, `statistics`, `sys`, `tempfile`, `time`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [60](<../../scripts/eval_feature_matrix.py#L60>) |
| `sha` | function | [65](<../../scripts/eval_feature_matrix.py#L65>) |
| `manifest` | function | [69](<../../scripts/eval_feature_matrix.py#L69>) |
| `wilson` | function | [84](<../../scripts/eval_feature_matrix.py#L84>) |
| `confusion` | function | [92](<../../scripts/eval_feature_matrix.py#L92>) |
| `context_matrix` | function | [103](<../../scripts/eval_feature_matrix.py#L103>) |
| `contract_matrix` | function | [157](<../../scripts/eval_feature_matrix.py#L157>) |
| `memory_matrix` | function | [203](<../../scripts/eval_feature_matrix.py#L203>) |
| `memory_matrix.put` | function | [215](<../../scripts/eval_feature_matrix.py#L215>) |
| `memory_matrix.write` | function | [236](<../../scripts/eval_feature_matrix.py#L236>) |
| `freshness_matrix` | function | [249](<../../scripts/eval_feature_matrix.py#L249>) |
| `main` | function | [268](<../../scripts/eval_feature_matrix.py#L268>) |
| `main.emit` | function | [276](<../../scripts/eval_feature_matrix.py#L276>) |

## scripts/eval_live_matrix.py

开发、验收与文档脚本；274 行；[打开文件](<../../scripts/eval_live_matrix.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `contextlib`, `docx`, `intelligence.config`, `json`, `os`, `pathlib`, `random`, `re`, `research.engine`, `research.evaluate`, `research.model`, `research.store`, `scripts.eval_feature_matrix`, `scripts.smoke_live_delivery`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `research_cases` | function | [50](<../../scripts/eval_live_matrix.py#L50>) |
| `LiveMeter` | class | [67](<../../scripts/eval_live_matrix.py#L67>) |
| `LiveMeter.__init__` | function | [68](<../../scripts/eval_live_matrix.py#L68>) |
| `LiveMeter.can_start` | function | [69](<../../scripts/eval_live_matrix.py#L69>) |
| `LiveMeter.charge` | function | [70](<../../scripts/eval_live_matrix.py#L70>) |
| `safe_config` | function | [73](<../../scripts/eval_live_matrix.py#L73>) |
| `isolated_app` | function | [84](<../../scripts/eval_live_matrix.py#L84>) |
| `isolated_app.request` | function | [96](<../../scripts/eval_live_matrix.py#L96>) |
| `three_observable_items` | function | [119](<../../scripts/eval_live_matrix.py#L119>) |
| `judge_chat` | function | [136](<../../scripts/eval_live_matrix.py#L136>) |
| `usage_accounting` | function | [161](<../../scripts/eval_live_matrix.py#L161>) |
| `run_chat` | function | [175](<../../scripts/eval_live_matrix.py#L175>) |
| `RecordingModel` | class | [197](<../../scripts/eval_live_matrix.py#L197>) |
| `RecordingModel.__init__` | function | [198](<../../scripts/eval_live_matrix.py#L198>) |
| `RecordingModel.complete` | function | [199](<../../scripts/eval_live_matrix.py#L199>) |
| `run_research` | function | [212](<../../scripts/eval_live_matrix.py#L212>) |
| `main` | function | [230](<../../scripts/eval_live_matrix.py#L230>) |

## scripts/eval_regression_round.py

开发、验收与文档脚本；45 行；[打开文件](<../../scripts/eval_regression_round.py#L1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `scripts.eval_feature_matrix`, `shutil`, `subprocess`, `sys`, `tempfile`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [17](<../../scripts/eval_regression_round.py#L17>) |

## scripts/optimize_intelligence.py

开发、验收与文档脚本；38 行；[打开文件](<../../scripts/optimize_intelligence.py#L1>)。

依赖：`argparse`, `intelligence.optimizer`, `json`, `pathlib`, `personal.store`, `sys`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<../../scripts/optimize_intelligence.py#L12>) |

## scripts/replay_task_completion.py

开发、验收与文档脚本；44 行；[打开文件](<../../scripts/replay_task_completion.py#L1>)。

依赖：`argparse`, `json`, `pathlib`, `sys`, `task.dag`, `task.executor`, `tempfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [14](<../../scripts/replay_task_completion.py#L14>) |

## scripts/rescore_eval_chat.py

开发、验收与文档脚本；45 行；[打开文件](<../../scripts/rescore_eval_chat.py#L1>)。

依赖：`argparse`, `copy`, `json`, `pathlib`, `scripts.eval_feature_matrix`, `scripts.eval_live_matrix`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [14](<../../scripts/rescore_eval_chat.py#L14>) |

## scripts/smoke_agents.py

开发、验收与文档脚本；247 行；[打开文件](<../../scripts/smoke_agents.py#L1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [45](<../../scripts/smoke_agents.py#L45>) |
| `run.request` | function | [54](<../../scripts/smoke_agents.py#L54>) |
| `run.state` | function | [60](<../../scripts/smoke_agents.py#L60>) |
| `run.checked` | function | [63](<../../scripts/smoke_agents.py#L63>) |
| `run.chat` | function | [68](<../../scripts/smoke_agents.py#L68>) |
| `run.choose` | function | [113](<../../scripts/smoke_agents.py#L113>) |
| `main` | function | [233](<../../scripts/smoke_agents.py#L233>) |

## scripts/smoke_browser.py

开发、验收与文档脚本；85 行；[打开文件](<../../scripts/smoke_browser.py#L1>)。

依赖：`argparse`, `json`, `pathlib`, `playwright.sync_api`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [12](<../../scripts/smoke_browser.py#L12>) |

## scripts/smoke_chat_delivery.py

开发、验收与文档脚本；256 行；[打开文件](<../../scripts/smoke_chat_delivery.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [43](<../../scripts/smoke_chat_delivery.py#L43>) |
| `run.checked` | function | [53](<../../scripts/smoke_chat_delivery.py#L53>) |
| `run.request` | function | [58](<../../scripts/smoke_chat_delivery.py#L58>) |
| `run.rows` | function | [68](<../../scripts/smoke_chat_delivery.py#L68>) |
| `run.calls` | function | [73](<../../scripts/smoke_chat_delivery.py#L73>) |
| `run.assert_visible` | function | [110](<../../scripts/smoke_chat_delivery.py#L110>) |
| `run.lose_completed_response` | function | [157](<../../scripts/smoke_chat_delivery.py#L157>) |
| `main` | function | [239](<../../scripts/smoke_chat_delivery.py#L239>) |

## scripts/smoke_collaboration.py

开发、验收与文档脚本；393 行；[打开文件](<../../scripts/smoke_collaboration.py#L1>)。

依赖：`argparse`, `asyncio`, `json`, `os`, `pathlib`, `playwright.async_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [112](<../../scripts/smoke_collaboration.py#L112>) |
| `run.checked` | function | [118](<../../scripts/smoke_collaboration.py#L118>) |
| `run.sync_request` | function | [122](<../../scripts/smoke_collaboration.py#L122>) |
| `run.request` | function | [133](<../../scripts/smoke_collaboration.py#L133>) |
| `run.until` | function | [135](<../../scripts/smoke_collaboration.py#L135>) |
| `run.chat` | function | [142](<../../scripts/smoke_collaboration.py#L142>) |
| `run.new` | function | [144](<../../scripts/smoke_collaboration.py#L144>) |
| `run.collaboration` | function | [146](<../../scripts/smoke_collaboration.py#L146>) |
| `run.rows` | function | [148](<../../scripts/smoke_collaboration.py#L148>) |
| `run.offer` | function | [150](<../../scripts/smoke_collaboration.py#L150>) |
| `run.view` | function | [198](<../../scripts/smoke_collaboration.py#L198>) |
| `run.gate` | function | [254](<../../scripts/smoke_collaboration.py#L254>) |
| `run.switch_to` | function | [268](<../../scripts/smoke_collaboration.py#L268>) |
| `run.release_gate` | function | [271](<../../scripts/smoke_collaboration.py#L271>) |
| `main` | function | [377](<../../scripts/smoke_collaboration.py#L377>) |

## scripts/smoke_companion_ui.py

开发、验收与文档脚本；301 行；[打开文件](<../../scripts/smoke_companion_ui.py#L1>)。

依赖：`json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [47](<../../scripts/smoke_companion_ui.py#L47>) |
| `run.request` | function | [55](<../../scripts/smoke_companion_ui.py#L55>) |
| `run.checked` | function | [61](<../../scripts/smoke_companion_ui.py#L61>) |
| `main` | function | [289](<../../scripts/smoke_companion_ui.py#L289>) |

## scripts/smoke_delivery_guards.py

开发、验收与文档脚本；214 行；[打开文件](<../../scripts/smoke_delivery_guards.py#L1>)。

依赖：`contextlib`, `io`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [112](<../../scripts/smoke_delivery_guards.py#L112>) |
| `run.request` | function | [118](<../../scripts/smoke_delivery_guards.py#L118>) |
| `run.checked` | function | [121](<../../scripts/smoke_delivery_guards.py#L121>) |
| `run.chat` | function | [125](<../../scripts/smoke_delivery_guards.py#L125>) |
| `main` | function | [205](<../../scripts/smoke_delivery_guards.py#L205>) |

## scripts/smoke_execution_contract.py

开发、验收与文档脚本；249 行；[打开文件](<../../scripts/smoke_execution_contract.py#L1>)。

依赖：`argparse`, `collections`, `contextlib`, `csv`, `json`, `os`, `pathlib`, `re`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `verify_students` | function | [74](<../../scripts/smoke_execution_contract.py#L74>) |
| `verify_students.numbers` | function | [84](<../../scripts/smoke_execution_contract.py#L84>) |
| `verify_students.contains` | function | [86](<../../scripts/smoke_execution_contract.py#L86>) |
| `main` | function | [99](<../../scripts/smoke_execution_contract.py#L99>) |
| `main.save` | function | [109](<../../scripts/smoke_execution_contract.py#L109>) |
| `main.check` | function | [111](<../../scripts/smoke_execution_contract.py#L111>) |
| `main.request` | function | [135](<../../scripts/smoke_execution_contract.py#L135>) |
| `main.start` | function | [140](<../../scripts/smoke_execution_contract.py#L140>) |
| `main.stop` | function | [153](<../../scripts/smoke_execution_contract.py#L153>) |
| `main.chat` | function | [161](<../../scripts/smoke_execution_contract.py#L161>) |

## scripts/smoke_intelligence.py

开发、验收与文档脚本；261 行；[打开文件](<../../scripts/smoke_intelligence.py#L1>)。

依赖：`concurrent.futures`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [87](<../../scripts/smoke_intelligence.py#L87>) |
| `run.request` | function | [93](<../../scripts/smoke_intelligence.py#L93>) |
| `run.checked` | function | [96](<../../scripts/smoke_intelligence.py#L96>) |
| `run.state` | function | [100](<../../scripts/smoke_intelligence.py#L100>) |
| `run.chat` | function | [101](<../../scripts/smoke_intelligence.py#L101>) |
| `main` | function | [252](<../../scripts/smoke_intelligence.py#L252>) |

## scripts/smoke_live_delivery.py

开发、验收与文档脚本；112 行；[打开文件](<../../scripts/smoke_live_delivery.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `intelligence.config`, `json`, `os`, `pathlib`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [39](<../../scripts/smoke_live_delivery.py#L39>) |
| `main.request` | function | [61](<../../scripts/smoke_live_delivery.py#L61>) |

## scripts/smoke_live_routing.py

开发、验收与文档脚本；144 行；[打开文件](<../../scripts/smoke_live_routing.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `docx`, `intelligence.config`, `json`, `os`, `pathlib`, `re`, `scripts.smoke_live_delivery`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `dump` | function | [24](<../../scripts/smoke_live_routing.py#L24>) |
| `main` | function | [28](<../../scripts/smoke_live_routing.py#L28>) |
| `main.request` | function | [58](<../../scripts/smoke_live_routing.py#L58>) |

## scripts/smoke_personal.py

开发、验收与文档脚本；255 行；[打开文件](<../../scripts/smoke_personal.py#L1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [24](<../../scripts/smoke_personal.py#L24>) |
| `run.request` | function | [31](<../../scripts/smoke_personal.py#L31>) |
| `run.checked` | function | [37](<../../scripts/smoke_personal.py#L37>) |
| `run.chat` | function | [43](<../../scripts/smoke_personal.py#L43>) |
| `run.wait_task` | function | [51](<../../scripts/smoke_personal.py#L51>) |
| `main` | function | [235](<../../scripts/smoke_personal.py#L235>) |

## scripts/smoke_public_live.py

开发、验收与文档脚本；77 行；[打开文件](<../../scripts/smoke_public_live.py#L1>)。

依赖：`argparse`, `json`, `pathlib`, `time`, `urllib.request`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [10](<../../scripts/smoke_public_live.py#L10>) |
| `main.request` | function | [18](<../../scripts/smoke_public_live.py#L18>) |
| `main.checked` | function | [24](<../../scripts/smoke_public_live.py#L24>) |
| `main.chat` | function | [32](<../../scripts/smoke_public_live.py#L32>) |

## scripts/smoke_runtime_boundaries.py

开发、验收与文档脚本；292 行；[打开文件](<../../scripts/smoke_runtime_boundaries.py#L1>)。

依赖：`argparse`, `concurrent.futures`, `http.client`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [68](<../../scripts/smoke_runtime_boundaries.py#L68>) |
| `run.request` | function | [73](<../../scripts/smoke_runtime_boundaries.py#L73>) |
| `run.check` | function | [82](<../../scripts/smoke_runtime_boundaries.py#L82>) |
| `run.malformed` | function | [110](<../../scripts/smoke_runtime_boundaries.py#L110>) |
| `run.framing` | function | [118](<../../scripts/smoke_runtime_boundaries.py#L118>) |
| `run.settings` | function | [125](<../../scripts/smoke_runtime_boundaries.py#L125>) |
| `run.concurrent_settings` | function | [132](<../../scripts/smoke_runtime_boundaries.py#L132>) |
| `run.navigation` | function | [141](<../../scripts/smoke_runtime_boundaries.py#L141>) |
| `run.navigation.route_messages` | function | [150](<../../scripts/smoke_runtime_boundaries.py#L150>) |
| `run.research_ui` | function | [178](<../../scripts/smoke_runtime_boundaries.py#L178>) |
| `run.switch_after_settings` | function | [243](<../../scripts/smoke_runtime_boundaries.py#L243>) |
| `run.delete_key` | function | [249](<../../scripts/smoke_runtime_boundaries.py#L249>) |
| `main` | function | [276](<../../scripts/smoke_runtime_boundaries.py#L276>) |

## scripts/smoke_shared.py

开发、验收与文档脚本；142 行；[打开文件](<../../scripts/smoke_shared.py#L1>)。

依赖：`argparse`, `base64`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `inspect` | function | [33](<../../scripts/smoke_shared.py#L33>) |
| `inspect.checked` | function | [35](<../../scripts/smoke_shared.py#L35>) |
| `main` | function | [109](<../../scripts/smoke_shared.py#L109>) |

## scripts/smoke_task_quality.py

开发、验收与文档脚本；222 行；[打开文件](<../../scripts/smoke_task_quality.py#L1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [78](<../../scripts/smoke_task_quality.py#L78>) |
| `main.request` | function | [101](<../../scripts/smoke_task_quality.py#L101>) |
| `main.late_reply` | function | [126](<../../scripts/smoke_task_quality.py#L126>) |

## scripts/smoke_thinking_copy.py

开发、验收与文档脚本；112 行；[打开文件](<../../scripts/smoke_thinking_copy.py#L1>)。

依赖：`json`, `pathlib`, `playwright.sync_api`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `api` | function | [20](<../../scripts/smoke_thinking_copy.py#L20>) |

## scripts/smoke_tool_capabilities.py

开发、验收与文档脚本；189 行；[打开文件](<../../scripts/smoke_tool_capabilities.py#L1>)。

依赖：`argparse`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [96](<../../scripts/smoke_tool_capabilities.py#L96>) |
| `main.save` | function | [104](<../../scripts/smoke_tool_capabilities.py#L104>) |
| `main.checked` | function | [106](<../../scripts/smoke_tool_capabilities.py#L106>) |
| `main.request` | function | [126](<../../scripts/smoke_tool_capabilities.py#L126>) |

## scripts/smoke_turn_completion.py

开发、验收与文档脚本；239 行；[打开文件](<../../scripts/smoke_turn_completion.py#L1>)。

依赖：`contextlib`, `json`, `os`, `pathlib`, `playwright.sync_api`, `shutil`, `socket`, `sqlite3`, `subprocess`, `sys`, `tempfile`, `time`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `run` | function | [99](<../../scripts/smoke_turn_completion.py#L99>) |
| `run.checked` | function | [107](<../../scripts/smoke_turn_completion.py#L107>) |
| `run.request` | function | [112](<../../scripts/smoke_turn_completion.py#L112>) |
| `run.until` | function | [119](<../../scripts/smoke_turn_completion.py#L119>) |
| `run.delegate` | function | [128](<../../scripts/smoke_turn_completion.py#L128>) |
| `run.delegate.state` | function | [134](<../../scripts/smoke_turn_completion.py#L134>) |
| `main` | function | [225](<../../scripts/smoke_turn_completion.py#L225>) |

## scripts/smoke_update.py

开发、验收与文档脚本；73 行；[打开文件](<../../scripts/smoke_update.py#L1>)。

依赖：`json`, `pathlib`, `playwright.sync_api`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `main` | function | [11](<../../scripts/smoke_update.py#L11>) |

## scripts/stop_local.ps1

开发、验收与文档脚本；46 行；[打开文件](<../../scripts/stop_local.ps1#L1>)。

## scripts/vendor_frontend.py

开发、验收与文档脚本；60 行；[打开文件](<../../scripts/vendor_frontend.py#L1>)。

依赖：`base64`, `hashlib`, `io`, `json`, `pathlib`, `tarfile`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `fetch` | function | [25](<../../scripts/vendor_frontend.py#L25>) |
| `main` | function | [30](<../../scripts/vendor_frontend.py#L30>) |

## server.py

启动、HTTP、模型和外围基础设施；7025 行；[打开文件](<../../server.py#L1>)。

依赖：`api_logger`, `argparse`, `attention_metrics`, `base64`, `collections`, `config`, `config_files`, `context_focus`, `copy`, `custom_providers`, `datetime`, `db`, `file_delivery`, `glob`, `hashlib`, `http.server`, `image_gen`, `importlib`, `intelligence.api`, `intelligence.delivery_feedback`, `intelligence.runtime`, `ipaddress`, `itertools`, `json`, `llm`, `llm_cache`, `local_llm`, `loop_detector`, `math`, `mcp_client`, `memory.cmn_retriever`, `memory.cmn_viz`, `memory.embedder`, `memory.entity_store`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.msg_vectors`, `memory.reflection`, `memory.reflection_loop`, `memory.relation_store`, `memory.summary_tree`, `os`, `personal.api`, `personal.budget`, `personal.chat_requests`, `personal.context`, `personal.delegation`, `personal.memory_decisions`, `personal.policy`, `personal.response_guard`, `personal.store`, `personal.turn_outcome`, `platform`, `public_access`, `queue`, `random`, `re`, `reminder_worker`, `research.api`, `rule_worker`, `shutil`, `signal`, `skills_scanner`, `socket`, `sqlite3`, `ssl`, `string`, `subprocess`, `sys`, `task.attention_focus`, `task.dag`, `task.executor`, `task.reflection`, `task.thought_chain`, `task.work_memory`, `threading`, `time`, `tools`, `tools.ask_user`, `tools.audit_guard`, `tools.bash`, `tools.capabilities`, `tools.check_python`, `tools.code_ast`, `tools.delegation_tools`, `tools.discover`, `tools.document_tools`, `tools.domain_book_tools`, `tools.edit_tool`, `tools.execution`, `tools.file_search`, `tools.file_tools`, `tools.focus_tools`, `tools.image_gen_tool`, `tools.important_matters`, `tools.intelligence_tools`, `tools.memory_tools`, `tools.meta_tools`, `tools.mindmap_tools`, `tools.mission_overlay`, `tools.order_memory_tools`, `tools.personal_tools`, `tools.perspective`, `tools.registry`, `tools.research_tools`, `tools.rules_engine_tools`, `tools.spawn_agent`, `tools.task_context`, `tools.task_tools`, `tools.task_v4_tools`, `tools.template_engine`, `tools.tool_router`, `tools.web_fetch`, `tools.web_search`, `traceback`, `urllib.error`, `urllib.parse`, `urllib.request`, `uuid`, `webbrowser`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_matters` | function | [91](<../../server.py#L91>) |
| `_get_matter_items` | function | [104](<../../server.py#L104>) |
| `_set_matters` | function | [117](<../../server.py#L117>) |
| `_init_all_memory_stores` | function | [127](<../../server.py#L127>) |
| `_get_memory_store` | function | [174](<../../server.py#L174>) |
| `_select_stories` | function | [178](<../../server.py#L178>) |
| `_append_intermediate` | function | [215](<../../server.py#L215>) |
| `_resolve_workspace` | function | [228](<../../server.py#L228>) |
| `_effective_limit` | function | [261](<../../server.py#L261>) |
| `_model_context_window` | function | [279](<../../server.py#L279>) |
| `_effective_token_limit` | function | [309](<../../server.py#L309>) |
| `_wm_min_token_limit` | function | [327](<../../server.py#L327>) |
| `_runtime_switch` | function | [340](<../../server.py#L340>) |
| `_load_compress_config` | function | [354](<../../server.py#L354>) |
| `_refresh_compress_config` | function | [386](<../../server.py#L386>) |
| `_get_enabled_tool_names` | function | [397](<../../server.py#L397>) |
| `_get_scene_tools` | function | [416](<../../server.py#L416>) |
| `_get_dynamic_tool_names` | function | [456](<../../server.py#L456>) |
| `_record_tool_usage` | function | [492](<../../server.py#L492>) |
| `_estimate_task_complexity` | function | [507](<../../server.py#L507>) |
| `_get_enabled_tool_defs` | function | [530](<../../server.py#L530>) |
| `_refresh_tools_enabled` | function | [576](<../../server.py#L576>) |
| `_is_流水账` | function | [588](<../../server.py#L588>) |
| `_llm_summarize` | function | [613](<../../server.py#L613>) |
| `_suggestion_cfg` | function | [654](<../../server.py#L654>) |
| `_suggestion_pool` | function | [667](<../../server.py#L667>) |
| `_suggestion_template` | function | [674](<../../server.py#L674>) |
| `_suggestion_context` | function | [694](<../../server.py#L694>) |
| `generate_suggestions_now` | function | [722](<../../server.py#L722>) |
| `_suggestion_refresh_loop` | function | [767](<../../server.py#L767>) |
| `_auto_compress` | function | [784](<../../server.py#L784>) |
| `_store_compressed_original` | function | [837](<../../server.py#L837>) |
| `_load_compressed_originals` | function | [863](<../../server.py#L863>) |
| `get_compressed_original` | function | [902](<../../server.py#L902>) |
| `_attach_compressed_originals` | function | [922](<../../server.py#L922>) |
| `_build_clipboard_recovery` | function | [952](<../../server.py#L952>) |
| `_estimate_tokens` | function | [1008](<../../server.py#L1008>) |
| `_estimate_tokens._count_text` | function | [1013](<../../server.py#L1013>) |
| `_image_size_from_bytes` | function | [1054](<../../server.py#L1054>) |
| `_tokens_from_size` | function | [1106](<../../server.py#L1106>) |
| `_image_tokens_from_path` | function | [1120](<../../server.py#L1120>) |
| `_image_tokens_from_data_url` | function | [1130](<../../server.py#L1130>) |
| `_estimate_tools_tokens` | function | [1144](<../../server.py#L1144>) |
| `_lookup_first_user_msg` | function | [1162](<../../server.py#L1162>) |
| `_strip_orphaned_tool_messages` | function | [1178](<../../server.py#L1178>) |
| `_apply_context_wall` | function | [1206](<../../server.py#L1206>) |
| `_trim_context_to_budget` | function | [1241](<../../server.py#L1241>) |
| `_compress_context` | function | [1303](<../../server.py#L1303>) |
| `_is_hanging_announcement` | function | [1354](<../../server.py#L1354>) |
| `_inject_context_hints` | function | [1359](<../../server.py#L1359>) |
| `TopicManager` | class | [1468](<../../server.py#L1468>) |
| `TopicManager.__init__` | function | [1469](<../../server.py#L1469>) |
| `TopicManager.list_topics` | function | [1472](<../../server.py#L1472>) |
| `TopicManager.create_topic` | function | [1475](<../../server.py#L1475>) |
| `TopicManager.delete_topic` | function | [1485](<../../server.py#L1485>) |
| `TopicManager.rename_topic` | function | [1488](<../../server.py#L1488>) |
| `TopicManager.get_topic` | function | [1491](<../../server.py#L1491>) |
| `TopicManager.get_or_create` | function | [1494](<../../server.py#L1494>) |
| `_bootstrap_data` | function | [1502](<../../server.py#L1502>) |
| `get_model_config` | function | [1572](<../../server.py#L1572>) |
| `_save_model_config` | function | [1582](<../../server.py#L1582>) |
| `_persist_model_config_locked` | function | [1588](<../../server.py#L1588>) |
| `_fetch_provider_models` | function | [1631](<../../server.py#L1631>) |
| `_get_provider_key` | function | [1676](<../../server.py#L1676>) |
| `_custom_provider` | function | [1692](<../../server.py#L1692>) |
| `_vision_capable` | function | [1702](<../../server.py#L1702>) |
| `_vision_fallback_config` | function | [1729](<../../server.py#L1729>) |
| `_model_vision_flag` | function | [1761](<../../server.py#L1761>) |
| `_vision_fallback_enabled` | function | [1774](<../../server.py#L1774>) |
| `_prepare_vision_request` | function | [1788](<../../server.py#L1788>) |
| `_build_model_list` | function | [1828](<../../server.py#L1828>) |
| `_build_model_list._row` | function | [1970](<../../server.py#L1970>) |
| `get_ips` | function | [1996](<../../server.py#L1996>) |
| `_drain_injections` | function | [2043](<../../server.py#L2043>) |
| `set_working` | function | [2054](<../../server.py#L2054>) |
| `_purge_expired_locked` | function | [2073](<../../server.py#L2073>) |
| `finish_working` | function | [2081](<../../server.py#L2081>) |
| `get_working_all` | function | [2100](<../../server.py#L2100>) |
| `get_working` | function | [2106](<../../server.py#L2106>) |
| `clear_working` | function | [2115](<../../server.py#L2115>) |
| `_is_peak_hour` | function | [2156](<../../server.py#L2156>) |
| `_cost_cny` | function | [2161](<../../server.py#L2161>) |
| `_accumulate_cost` | function | [2184](<../../server.py#L2184>) |
| `_balance_now` | function | [2213](<../../server.py#L2213>) |
| `_query_balance` | function | [2243](<../../server.py#L2243>) |
| `_invalidate_balance` | function | [2296](<../../server.py#L2296>) |
| `_pip_host_is_internal` | function | [2322](<../../server.py#L2322>) |
| `_pip_safe_url` | function | [2333](<../../server.py#L2333>) |
| `_PipRedirectHandler` | class | [2362](<../../server.py#L2362>) |
| `_PipRedirectHandler.redirect_request` | function | [2365](<../../server.py#L2365>) |
| `_pip_frame_policy` | function | [2375](<../../server.py#L2375>) |
| `_pip_proxy_build` | function | [2416](<../../server.py#L2416>) |
| `RequestBodyError` | class | [2471](<../../server.py#L2471>) |
| `RequestBodyError.__init__` | function | [2472](<../../server.py#L2472>) |
| `Handler` | class | [2477](<../../server.py#L2477>) |
| `Handler.log_message` | function | [2482](<../../server.py#L2482>) |
| `Handler._json` | function | [2494](<../../server.py#L2494>) |
| `Handler._read_body` | function | [2511](<../../server.py#L2511>) |
| `Handler._read_json_body` | function | [2541](<../../server.py#L2541>) |
| `Handler._parse_query` | function | [2552](<../../server.py#L2552>) |
| `Handler._sse_send` | function | [2556](<../../server.py#L2556>) |
| `Handler._check_auth` | function | [2563](<../../server.py#L2563>) |
| `Handler.do_GET` | function | [2567](<../../server.py#L2567>) |
| `Handler.do_GET.cat_of` | function | [3378](<../../server.py#L3378>) |
| `Handler._serve_static` | function | [3636](<../../server.py#L3636>) |
| `Handler.do_POST` | function | [3687](<../../server.py#L3687>) |
| `Handler.do_POST._in_dir` | function | [4410](<../../server.py#L4410>) |
| `Handler.do_DELETE` | function | [5023](<../../server.py#L5023>) |
| `Handler._handle_chat` | function | [5083](<../../server.py#L5083>) |
| `Handler._chat_json` | function | [5152](<../../server.py#L5152>) |
| `Handler._run_chat` | function | [5164](<../../server.py#L5164>) |
| `Handler._run_chat._story_et_key` | function | [5528](<../../server.py#L5528>) |
| `Handler._run_chat._score` | function | [5574](<../../server.py#L5574>) |
| `Handler._run_chat._block_group_key` | function | [5759](<../../server.py#L5759>) |
| `Handler._run_chat._compose_system` | function | [5766](<../../server.py#L5766>) |
| `Handler._run_chat._flush_stream_output` | function | [6408](<../../server.py#L6408>) |
| `Handler._run_chat._on_tool_output` | function | [6435](<../../server.py#L6435>) |
| `create_server` | function | [6703](<../../server.py#L6703>) |
| `create_server.create_child` | function | [6723](<../../server.py#L6723>) |
| `create_server.run_child` | function | [6732](<../../server.py#L6732>) |
| `create_server.cancel_child` | function | [6741](<../../server.py#L6741>) |
| `main` | function | [6755](<../../server.py#L6755>) |
| `main._system_status` | function | [6855](<../../server.py#L6855>) |
| `main._reflect` | function | [6867](<../../server.py#L6867>) |
| `main._write_draft` | function | [6887](<../../server.py#L6887>) |
| `main._update_task_brief` | function | [6919](<../../server.py#L6919>) |
| `main._hot_reload` | function | [6945](<../../server.py#L6945>) |

## setup.bat

启动、HTTP、模型和外围基础设施；14 行；[打开文件](<../../setup.bat#L1>)。

## skills_scanner.py

启动、HTTP、模型和外围基础设施；155 行；[打开文件](<../../skills_scanner.py#L1>)。

依赖：`os`, `re`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_parse_frontmatter` | function | [39](<../../skills_scanner.py#L39>) |
| `scan_skills` | function | [60](<../../skills_scanner.py#L60>) |
| `build_skill_index` | function | [106](<../../skills_scanner.py#L106>) |
| `list_templates` | function | [118](<../../skills_scanner.py#L118>) |
| `create_skill_from_template` | function | [138](<../../skills_scanner.py#L138>) |

## start.bat

启动、HTTP、模型和外围基础设施；10 行；[打开文件](<../../start.bat#L1>)。

## state_manager.py

启动、HTTP、模型和外围基础设施；106 行；[打开文件](<../../state_manager.py#L1>)。

依赖：`json`, `os`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_data_dir` | function | [21](<../../state_manager.py#L21>) |
| `load_guardian_state` | function | [28](<../../state_manager.py#L28>) |
| `save_guardian_state` | function | [40](<../../state_manager.py#L40>) |
| `load_server_state` | function | [50](<../../state_manager.py#L50>) |
| `save_server_state` | function | [62](<../../state_manager.py#L62>) |
| `log_progress` | function | [72](<../../state_manager.py#L72>) |
| `read_progress` | function | [87](<../../state_manager.py#L87>) |

## stop.bat

启动、HTTP、模型和外围基础设施；3 行；[打开文件](<../../stop.bat#L1>)。

## sync/__init__.py

独立设备同步服务；23 行；[打开文件](<../../sync/__init__.py#L1>)。

## sync/sync_client.py

独立设备同步服务；283 行；[打开文件](<../../sync/sync_client.py#L1>)。

依赖：`argparse`, `hashlib`, `json`, `os`, `sqlite3`, `sync.sync_protocol`, `sys`, `time`, `urllib.error`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SyncClient` | class | [38](<../../sync/sync_client.py#L38>) |
| `SyncClient.__init__` | function | [41](<../../sync/sync_client.py#L41>) |
| `SyncClient._api_post` | function | [50](<../../sync/sync_client.py#L50>) |
| `SyncClient._api_get` | function | [68](<../../sync/sync_client.py#L68>) |
| `SyncClient._open_db` | function | [85](<../../sync/sync_client.py#L85>) |
| `SyncClient.sync_all` | function | [91](<../../sync/sync_client.py#L91>) |
| `SyncClient._resolve_local_conflicts` | function | [165](<../../sync/sync_client.py#L165>) |
| `SyncClient._apply_remote_rows` | function | [200](<../../sync/sync_client.py#L200>) |
| `SyncClient._upsert_local` | function | [209](<../../sync/sync_client.py#L209>) |
| `SyncClient._server_available` | function | [216](<../../sync/sync_client.py#L216>) |
| `SyncClient.sync_loop` | function | [221](<../../sync/sync_client.py#L221>) |
| `SyncClient.run_once` | function | [241](<../../sync/sync_client.py#L241>) |
| `main` | function | [252](<../../sync/sync_client.py#L252>) |

## sync/sync_protocol.py

独立设备同步服务；166 行；[打开文件](<../../sync/sync_protocol.py#L1>)。

依赖：`hashlib`, `json`, `sqlite3`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `row_hash` | function | [33](<../../sync/sync_protocol.py#L33>) |
| `compute_hash_tree` | function | [45](<../../sync/sync_protocol.py#L45>) |
| `compute_hash_tree_batch` | function | [60](<../../sync/sync_protocol.py#L60>) |
| `diff_trees` | function | [70](<../../sync/sync_protocol.py#L70>) |
| `resolve_conflicts` | function | [96](<../../sync/sync_protocol.py#L96>) |
| `_upsert_row` | function | [133](<../../sync/sync_protocol.py#L133>) |
| `fetch_rows` | function | [142](<../../sync/sync_protocol.py#L142>) |
| `fetch_all_rows_since` | function | [159](<../../sync/sync_protocol.py#L159>) |

## sync/sync_server.py

独立设备同步服务；444 行；[打开文件](<../../sync/sync_server.py#L1>)。

依赖：`argparse`, `flask`, `hashlib`, `http.server`, `json`, `os`, `sqlite3`, `sync.sync_protocol`, `sys`, `time`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SyncMasterDB` | class | [53](<../../sync/sync_server.py#L53>) |
| `SyncMasterDB.__init__` | function | [56](<../../sync/sync_server.py#L56>) |
| `SyncMasterDB._ensure_schema` | function | [63](<../../sync/sync_server.py#L63>) |
| `SyncMasterDB.register_device` | function | [85](<../../sync/sync_server.py#L85>) |
| `SyncMasterDB.update_hash_tree` | function | [94](<../../sync/sync_server.py#L94>) |
| `SyncMasterDB.get_remote_hash_tree` | function | [110](<../../sync/sync_server.py#L110>) |
| `SyncMasterDB.list_devices` | function | [118](<../../sync/sync_server.py#L118>) |
| `SyncMasterDB.store_canonical_rows` | function | [125](<../../sync/sync_server.py#L125>) |
| `SyncMasterDB._upsert` | function | [133](<../../sync/sync_server.py#L133>) |
| `SyncMasterDB.get_canonical_rows` | function | [140](<../../sync/sync_server.py#L140>) |
| `SyncMasterDB.get_changes_since` | function | [153](<../../sync/sync_server.py#L153>) |
| `SyncMasterDB._columns` | function | [166](<../../sync/sync_server.py#L166>) |
| `SyncMasterDB.close` | function | [174](<../../sync/sync_server.py#L174>) |
| `create_app` | function | [180](<../../sync/sync_server.py#L180>) |
| `create_app.health` | function | [185](<../../sync/sync_server.py#L185>) |
| `create_app.handle_hash_tree` | function | [193](<../../sync/sync_server.py#L193>) |
| `create_app.handle_push` | function | [229](<../../sync/sync_server.py#L229>) |
| `create_app.handle_pull` | function | [272](<../../sync/sync_server.py#L272>) |
| `create_app.list_devices_api` | function | [297](<../../sync/sync_server.py#L297>) |
| `SyncHTTPHandler` | class | [305](<../../sync/sync_server.py#L305>) |
| `SyncHTTPHandler._json` | function | [308](<../../sync/sync_server.py#L308>) |
| `SyncHTTPHandler._read_body` | function | [315](<../../sync/sync_server.py#L315>) |
| `SyncHTTPHandler.do_OPTIONS` | function | [322](<../../sync/sync_server.py#L322>) |
| `SyncHTTPHandler.do_GET` | function | [329](<../../sync/sync_server.py#L329>) |
| `SyncHTTPHandler.do_POST` | function | [349](<../../sync/sync_server.py#L349>) |
| `main` | function | [416](<../../sync/sync_server.py#L416>) |

## task/__init__.py

通用 DAG、执行器与任务工作记忆；10 行；[打开文件](<../../task/__init__.py#L1>)。

## task/attention_focus.py

通用 DAG、执行器与任务工作记忆；268 行；[打开文件](<../../task/attention_focus.py#L1>)。

依赖：`json`, `memory.entity_store`, `memory.relation_store`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AttentionFocus` | class | [22](<../../task/attention_focus.py#L22>) |
| `AttentionFocus.__init__` | function | [30](<../../task/attention_focus.py#L30>) |
| `AttentionFocus.is_empty` | function | [40](<../../task/attention_focus.py#L40>) |
| `AttentionFocus.set_blocks` | function | [43](<../../task/attention_focus.py#L43>) |
| `AttentionFocus.get_block_text` | function | [47](<../../task/attention_focus.py#L47>) |
| `AttentionFocus.get_all_blocks_text` | function | [60](<../../task/attention_focus.py#L60>) |
| `AttentionFocus.clear` | function | [81](<../../task/attention_focus.py#L81>) |
| `slide_out` | function | [90](<../../task/attention_focus.py#L90>) |
| `slide_in` | function | [143](<../../task/attention_focus.py#L143>) |

## task/dag.py

通用 DAG、执行器与任务工作记忆；1222 行；[打开文件](<../../task/dag.py#L1>)。

依赖：`executor`, `hashlib`, `json`, `os`, `sqlite3`, `sys`, `threading`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [25](<../../task/dag.py#L25>) |
| `NodeStatus` | class | [31](<../../task/dag.py#L31>) |
| `_make_hash` | function | [51](<../../task/dag.py#L51>) |
| `DAG` | class | [109](<../../task/dag.py#L109>) |
| `DAG.__init__` | function | [112](<../../task/dag.py#L112>) |
| `DAG._ensure_schema` | function | [118](<../../task/dag.py#L118>) |
| `DAG._conn` | function | [159](<../../task/dag.py#L159>) |
| `DAG.create_task` | function | [170](<../../task/dag.py#L170>) |
| `DAG._get_task` | function | [185](<../../task/dag.py#L185>) |
| `DAG.get_task` | function | [198](<../../task/dag.py#L198>) |
| `DAG.set_topic_id` | function | [201](<../../task/dag.py#L201>) |
| `DAG.get_task_by_topic` | function | [217](<../../task/dag.py#L217>) |
| `DAG.save_to_file` | function | [243](<../../task/dag.py#L243>) |
| `DAG.load_from_file` | function | [264](<../../task/dag.py#L264>) |
| `DAG._mark_structural_change` | function | [314](<../../task/dag.py#L314>) |
| `DAG.complete_task` | function | [324](<../../task/dag.py#L324>) |
| `DAG.update_task_status` | function | [364](<../../task/dag.py#L364>) |
| `DAG._save_snapshot` | function | [387](<../../task/dag.py#L387>) |
| `DAG._save_snapshot._build_tree` | function | [407](<../../task/dag.py#L407>) |
| `DAG.set_root_node` | function | [438](<../../task/dag.py#L438>) |
| `DAG.create_node` | function | [449](<../../task/dag.py#L449>) |
| `DAG.get_node` | function | [470](<../../task/dag.py#L470>) |
| `DAG.get_nodes` | function | [478](<../../task/dag.py#L478>) |
| `DAG.get_children` | function | [496](<../../task/dag.py#L496>) |
| `DAG.get_parent` | function | [507](<../../task/dag.py#L507>) |
| `DAG.get_sibling_status` | function | [513](<../../task/dag.py#L513>) |
| `DAG.get_root` | function | [521](<../../task/dag.py#L521>) |
| `DAG.get_runnable_nodes` | function | [532](<../../task/dag.py#L532>) |
| `DAG.get_blocked_nodes` | function | [558](<../../task/dag.py#L558>) |
| `DAG.get_parent_summary` | function | [569](<../../task/dag.py#L569>) |
| `DAG.set_status` | function | [585](<../../task/dag.py#L585>) |
| `DAG.update_context` | function | [623](<../../task/dag.py#L623>) |
| `DAG.get_tree` | function | [644](<../../task/dag.py#L644>) |
| `DAG.get_tree._build` | function | [655](<../../task/dag.py#L655>) |
| `DAG.insert_node` | function | [670](<../../task/dag.py#L670>) |
| `DAG.remove_node` | function | [699](<../../task/dag.py#L699>) |
| `DAG.update_dependencies` | function | [756](<../../task/dag.py#L756>) |
| `DAG.get_execution_trace` | function | [778](<../../task/dag.py#L778>) |
| `DAG.has_failed_nodes` | function | [797](<../../task/dag.py#L797>) |
| `DAG.get_failed_nodes` | function | [802](<../../task/dag.py#L802>) |
| `DAG.create_edge` | function | [808](<../../task/dag.py#L808>) |
| `DAG.get_edges` | function | [824](<../../task/dag.py#L824>) |
| `DAG.remove_edge` | function | [836](<../../task/dag.py#L836>) |
| `DAG.clear_edges` | function | [846](<../../task/dag.py#L846>) |
| `DAG.clear_all` | function | [856](<../../task/dag.py#L856>) |
| `DAG.archive_all` | function | [877](<../../task/dag.py#L877>) |
| `DAG.get_x6_json` | function | [919](<../../task/dag.py#L919>) |
| `DAG.save_x6_json` | function | [1006](<../../task/dag.py#L1006>) |
| `DAG._derive_edges_from_legacy` | function | [1184](<../../task/dag.py#L1184>) |

## task/executor.py

通用 DAG、执行器与任务工作记忆；614 行；[打开文件](<../../task/executor.py#L1>)。

依赖：`attention_focus`, `dag`, `json`, `planner`, `re`, `reflection`, `threading`, `time`, `traceback`, `work_memory`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TaskExecutor` | class | [31](<../../task/executor.py#L31>) |
| `TaskExecutor.__init__` | function | [41](<../../task/executor.py#L41>) |
| `TaskExecutor.init_task` | function | [53](<../../task/executor.py#L53>) |
| `TaskExecutor.validate_edges` | function | [124](<../../task/executor.py#L124>) |
| `TaskExecutor._auto_fix_edges` | function | [191](<../../task/executor.py#L191>) |
| `TaskExecutor.get_next_node` | function | [221](<../../task/executor.py#L221>) |
| `TaskExecutor.slide_to_node` | function | [232](<../../task/executor.py#L232>) |
| `TaskExecutor.record_issues` | function | [251](<../../task/executor.py#L251>) |
| `TaskExecutor.check_roundtrip` | function | [270](<../../task/executor.py#L270>) |
| `TaskExecutor._check_uncertain_timeout` | function | [296](<../../task/executor.py#L296>) |
| `TaskExecutor.finish_task` | function | [305](<../../task/executor.py#L305>) |
| `TaskExecutor.fail_task` | function | [309](<../../task/executor.py#L309>) |
| `TaskExecutor.get_task_context_for_model` | function | [313](<../../task/executor.py#L313>) |
| `TaskExecutor.parse_model_output` | function | [327](<../../task/executor.py#L327>) |
| `TaskExecutor.extract_sub_tasks` | function | [394](<../../task/executor.py#L394>) |
| `TaskExecutor.no_runnable_nodes` | function | [419](<../../task/executor.py#L419>) |
| `TaskExecutor.is_complete` | function | [424](<../../task/executor.py#L424>) |
| `TaskExecutor.set_memory_store` | function | [432](<../../task/executor.py#L432>) |
| `TaskExecutor.run` | function | [438](<../../task/executor.py#L438>) |

## task/planner.py

通用 DAG、执行器与任务工作记忆；334 行；[打开文件](<../../task/planner.py#L1>)。

依赖：`executor`, `json`, `re`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `structured_plan` | function | [46](<../../task/planner.py#L46>) |
| `coarse_plan` | function | [76](<../../task/planner.py#L76>) |
| `coarse_plan_with_feedback` | function | [94](<../../task/planner.py#L94>) |
| `_format_error_report` | function | [151](<../../task/planner.py#L151>) |
| `_parse_plan` | function | [159](<../../task/planner.py#L159>) |
| `_derive_edges_from_dependencies` | function | [195](<../../task/planner.py#L195>) |
| `_fallback_plan` | function | [209](<../../task/planner.py#L209>) |
| `dynamic_split` | function | [224](<../../task/planner.py#L224>) |
| `template_load` | function | [249](<../../task/planner.py#L249>) |
| `_template_tree_to_plan` | function | [311](<../../task/planner.py#L311>) |
| `_template_tree_to_plan._walk` | function | [317](<../../task/planner.py#L317>) |

## task/prompts.py

通用 DAG、执行器与任务工作记忆；73 行；[打开文件](<../../task/prompts.py#L1>)。

## task/reflection.py

通用 DAG、执行器与任务工作记忆；701 行；[打开文件](<../../task/reflection.py#L1>)。

依赖：`datetime`, `db`, `difflib`, `json`, `memory.entity_store`, `memory.extractor`, `memory.reflection`, `memory.relation_store`, `memory.summary_tree`, `os`, `re`, `skills_scanner`, `sys`, `time`, `tools.important_matters`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `reflect_and_sediment` | function | [83](<../../task/reflection.py#L83>) |
| `_task_already_deep_reflected` | function | [286](<../../task/reflection.py#L286>) |
| `_extract_entity_ids_from_text` | function | [311](<../../task/reflection.py#L311>) |
| `_extract_entities_and_relations` | function | [332](<../../task/reflection.py#L332>) |
| `_build_narrative` | function | [390](<../../task/reflection.py#L390>) |
| `_build_daily_summary` | function | [427](<../../task/reflection.py#L427>) |
| `_gather_entity_ids` | function | [452](<../../task/reflection.py#L452>) |
| `_get_solved_entries` | function | [474](<../../task/reflection.py#L474>) |
| `_worth_remembering` | function | [489](<../../task/reflection.py#L489>) |
| `_task_brief_for_lessons` | function | [498](<../../task/reflection.py#L498>) |
| `_call_llm` | function | [512](<../../task/reflection.py#L512>) |
| `_extract_section` | function | [526](<../../task/reflection.py#L526>) |
| `_sediment_matter` | function | [538](<../../task/reflection.py#L538>) |
| `_sediment_skill` | function | [578](<../../task/reflection.py#L578>) |
| `_sediment_behavior_lessons` | function | [675](<../../task/reflection.py#L675>) |

## task/thought_chain.py

通用 DAG、执行器与任务工作记忆；154 行；[打开文件](<../../task/thought_chain.py#L1>)。

依赖：`dataclasses`, `json`, `os`, `time`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ThoughtStep` | class | [15](<../../task/thought_chain.py#L15>) |
| `ThoughtStep.to_line` | function | [26](<../../task/thought_chain.py#L26>) |
| `ThoughtStep.from_line` | function | [30](<../../task/thought_chain.py#L30>) |
| `ThoughtChain` | class | [37](<../../task/thought_chain.py#L37>) |
| `ThoughtChain.__init__` | function | [40](<../../task/thought_chain.py#L40>) |
| `ThoughtChain._ensure_dir` | function | [47](<../../task/thought_chain.py#L47>) |
| `ThoughtChain.file_path` | function | [51](<../../task/thought_chain.py#L51>) |
| `ThoughtChain._sync_next_id` | function | [57](<../../task/thought_chain.py#L57>) |
| `ThoughtChain.append` | function | [73](<../../task/thought_chain.py#L73>) |
| `ThoughtChain.get_recent` | function | [94](<../../task/thought_chain.py#L94>) |
| `ThoughtChain.get_history` | function | [99](<../../task/thought_chain.py#L99>) |
| `ThoughtChain.get_all` | function | [105](<../../task/thought_chain.py#L105>) |
| `ThoughtChain._read_all` | function | [108](<../../task/thought_chain.py#L108>) |
| `ThoughtChain.format_hot_layer` | function | [123](<../../task/thought_chain.py#L123>) |
| `ThoughtChain.format_warm_layer` | function | [135](<../../task/thought_chain.py#L135>) |
| `ThoughtChain.last_step` | function | [146](<../../task/thought_chain.py#L146>) |
| `ThoughtChain.step_count` | function | [151](<../../task/thought_chain.py#L151>) |

## task/work_memory.py

通用 DAG、执行器与任务工作记忆；381 行；[打开文件](<../../task/work_memory.py#L1>)。

依赖：`json`, `memory.fragment_store`, `os`, `sqlite3`, `sys`, `threading`, `time`, `tools.registry`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_db_path` | function | [26](<../../task/work_memory.py#L26>) |
| `WorkMemory` | class | [53](<../../task/work_memory.py#L53>) |
| `WorkMemory.__init__` | function | [56](<../../task/work_memory.py#L56>) |
| `WorkMemory._ensure_schema` | function | [62](<../../task/work_memory.py#L62>) |
| `WorkMemory._conn` | function | [75](<../../task/work_memory.py#L75>) |
| `WorkMemory.add_entry` | function | [86](<../../task/work_memory.py#L86>) |
| `WorkMemory.resolve_entry` | function | [107](<../../task/work_memory.py#L107>) |
| `WorkMemory.escalate_entry` | function | [123](<../../task/work_memory.py#L123>) |
| `WorkMemory.close_entry` | function | [138](<../../task/work_memory.py#L138>) |
| `WorkMemory.get_open_entries` | function | [153](<../../task/work_memory.py#L153>) |
| `WorkMemory.count_questions` | function | [172](<../../task/work_memory.py#L172>) |
| `WorkMemory.has_blocker` | function | [184](<../../task/work_memory.py#L184>) |
| `WorkMemory.get_questions` | function | [195](<../../task/work_memory.py#L195>) |
| `WorkMemory.get_blockers` | function | [198](<../../task/work_memory.py#L198>) |
| `WorkMemory.get_solved_blockers` | function | [201](<../../task/work_memory.py#L201>) |
| `WorkMemory.get_uncertains` | function | [218](<../../task/work_memory.py#L218>) |
| `WorkMemory.get_node_entries` | function | [221](<../../task/work_memory.py#L221>) |
| `WorkMemory.save_roundtrip_result` | function | [226](<../../task/work_memory.py#L226>) |
| `WorkMemory.get_last_roundtrip_result` | function | [242](<../../task/work_memory.py#L242>) |
| `WorkMemory.clear` | function | [256](<../../task/work_memory.py#L256>) |
| `roundtrip_solve` | function | [269](<../../task/work_memory.py#L269>) |

## tests/chat_identity.test.js

离线回归测试；165 行；[打开文件](<../../tests/chat_identity.test.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `processGrouping` | function | [7](<../../tests/chat_identity.test.js#L7>) |
| `callback@17` | function | [17](<../../tests/chat_identity.test.js#L17>) |
| `callback@17 / callback@26` | function | [26](<../../tests/chat_identity.test.js#L26>) |
| `callback@31` | function | [31](<../../tests/chat_identity.test.js#L31>) |
| `callback@31 / callback@41` | function | [41](<../../tests/chat_identity.test.js#L41>) |
| `callback@45` | function | [45](<../../tests/chat_identity.test.js#L45>) |
| `callback@52` | function | [52](<../../tests/chat_identity.test.js#L52>) |
| `callback@62` | function | [62](<../../tests/chat_identity.test.js#L62>) |
| `callback@70` | function | [70](<../../tests/chat_identity.test.js#L70>) |
| `callback@82` | function | [82](<../../tests/chat_identity.test.js#L82>) |
| `callback@90` | function | [90](<../../tests/chat_identity.test.js#L90>) |
| `callback@99` | function | [99](<../../tests/chat_identity.test.js#L99>) |
| `callback@99 / callback@100` | function | [100](<../../tests/chat_identity.test.js#L100>) |
| `callback@99 / callback@102` | function | [102](<../../tests/chat_identity.test.js#L102>) |
| `callback@105` | function | [105](<../../tests/chat_identity.test.js#L105>) |
| `callback@113` | function | [113](<../../tests/chat_identity.test.js#L113>) |
| `callback@113 / callback@126` | function | [126](<../../tests/chat_identity.test.js#L126>) |
| `callback@113 / callback@126` | function | [126](<../../tests/chat_identity.test.js#L126>) |
| `callback@113 / callback@126` | function | [126](<../../tests/chat_identity.test.js#L126>) |
| `callback@113 / callback@128` | function | [128](<../../tests/chat_identity.test.js#L128>) |
| `callback@113 / callback@129` | function | [129](<../../tests/chat_identity.test.js#L129>) |
| `callback@132` | function | [132](<../../tests/chat_identity.test.js#L132>) |
| `callback@132 / callback@140` | function | [140](<../../tests/chat_identity.test.js#L140>) |
| `callback@132 / callback@140` | function | [140](<../../tests/chat_identity.test.js#L140>) |
| `callback@132 / callback@140` | function | [140](<../../tests/chat_identity.test.js#L140>) |
| `callback@143` | function | [143](<../../tests/chat_identity.test.js#L143>) |
| `callback@143 / callback@149` | function | [149](<../../tests/chat_identity.test.js#L149>) |
| `callback@143 / callback@151` | function | [151](<../../tests/chat_identity.test.js#L151>) |
| `callback@143 / callback@151` | function | [151](<../../tests/chat_identity.test.js#L151>) |
| `callback@154` | function | [154](<../../tests/chat_identity.test.js#L154>) |
| `callback@154 / callback@159` | function | [159](<../../tests/chat_identity.test.js#L159>) |
| `callback@154 / callback@161` | function | [161](<../../tests/chat_identity.test.js#L161>) |

## tests/money.test.js

离线回归测试；22 行；[打开文件](<../../tests/money.test.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@5` | function | [5](<../../tests/money.test.js#L5>) |
| `callback@11` | function | [11](<../../tests/money.test.js#L11>) |
| `callback@18` | function | [18](<../../tests/money.test.js#L18>) |

## tests/test_agents.py

离线回归测试；264 行；[打开文件](<../../tests/test_agents.py#L1>)。

依赖：`concurrent.futures`, `json`, `pathlib`, `personal.api`, `personal.context`, `personal.policy`, `personal.store`, `research.store`, `tempfile`, `tools.important_matters`, `tools.memory_tools`, `tools.meta_tools`, `tools.personal_tools`, `tools.task_context`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `AgentTests` | class | [19](<../../tests/test_agents.py#L19>) |
| `AgentTests.setUp` | function | [20](<../../tests/test_agents.py#L20>) |
| `AgentTests.memory` | function | [29](<../../tests/test_agents.py#L29>) |
| `AgentTests.edit` | function | [32](<../../tests/test_agents.py#L32>) |
| `AgentTests.test_old_conversations_and_public_memory_remain_compatible` | function | [37](<../../tests/test_agents.py#L37>) |
| `AgentTests.test_private_memory_is_persistent_and_inaccessible_to_other_roles` | function | [47](<../../tests/test_agents.py#L47>) |
| `AgentTests.test_main_default_name_migration_preserves_ownership_and_is_idempotent` | function | [59](<../../tests/test_agents.py#L59>) |
| `AgentTests.test_main_name_migration_keeps_user_customization` | function | [72](<../../tests/test_agents.py#L72>) |
| `AgentTests.test_main_name_migration_does_not_overwrite_an_existing_name` | function | [77](<../../tests/test_agents.py#L77>) |
| `AgentTests.test_scope_priority_is_not_recency_and_context_is_explainable` | function | [84](<../../tests/test_agents.py#L84>) |
| `AgentTests.test_role_revision_is_pinned_while_memory_refreshes_each_tool_turn` | function | [101](<../../tests/test_agents.py#L101>) |
| `AgentTests.test_same_keys_in_two_roles_update_independently` | function | [113](<../../tests/test_agents.py#L113>) |
| `AgentTests.test_same_keys_in_two_roles_update_independently.write` | function | [114](<../../tests/test_agents.py#L114>) |
| `AgentTests.test_concurrent_role_edit_rejects_stale_writer` | function | [124](<../../tests/test_agents.py#L124>) |
| `AgentTests.test_concurrent_role_edit_rejects_stale_writer.update` | function | [126](<../../tests/test_agents.py#L126>) |
| `AgentTests.test_custom_profile_validation_and_normalized_duplicate_name` | function | [136](<../../tests/test_agents.py#L136>) |
| `AgentTests.test_archiving_preserves_existing_chat_and_memory_but_blocks_new_chat` | function | [144](<../../tests/test_agents.py#L144>) |
| `AgentTests.test_handoff_copies_only_explicit_brief_and_optional_project` | function | [158](<../../tests/test_agents.py#L158>) |
| `AgentTests.test_handoff_validation_does_not_leave_partial_binding` | function | [175](<../../tests/test_agents.py#L175>) |
| `AgentTests.test_legacy_recall_never_injects_foreign_or_unowned_conversations` | function | [182](<../../tests/test_agents.py#L182>) |
| `AgentTests.test_model_role_memory_is_private_and_still_requires_user_evidence` | function | [187](<../../tests/test_agents.py#L187>) |
| `AgentTests.test_roles_api_before_first_conversation_and_origin_validation` | function | [202](<../../tests/test_agents.py#L202>) |
| `AgentTests.test_interaction_tone_does_not_leak_between_roles` | function | [212](<../../tests/test_agents.py#L212>) |
| `AgentTests.test_folded_tools_cannot_bypass_role_memory_guard` | function | [227](<../../tests/test_agents.py#L227>) |
| `AgentTests.test_crystal_browse_is_filtered_even_when_called_directly` | function | [234](<../../tests/test_agents.py#L234>) |
| `AgentTests.test_invalid_role_rejected_before_creating_topic_and_failed_bind_rolls_back` | function | [248](<../../tests/test_agents.py#L248>) |

## tests/test_chat_requests.py

离线回归测试；84 行；[打开文件](<../../tests/test_chat_requests.py#L1>)。

依赖：`concurrent.futures`, `contextlib`, `pathlib`, `personal.chat_requests`, `sqlite3`, `tempfile`, `unittest`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ChatRequestTests` | class | [11](<../../tests/test_chat_requests.py#L11>) |
| `ChatRequestTests.setUp` | function | [12](<../../tests/test_chat_requests.py#L12>) |
| `ChatRequestTests.test_equal_messages_are_new_turns_with_different_ids` | function | [21](<../../tests/test_chat_requests.py#L21>) |
| `ChatRequestTests.test_same_id_replays_its_own_reply_not_a_later_turn` | function | [28](<../../tests/test_chat_requests.py#L28>) |
| `ChatRequestTests.test_running_request_has_explicit_processing_state` | function | [36](<../../tests/test_chat_requests.py#L36>) |
| `ChatRequestTests.test_same_id_with_changed_text_or_attachment_is_rejected` | function | [43](<../../tests/test_chat_requests.py#L43>) |
| `ChatRequestTests.test_concurrent_retries_claim_exactly_one_execution` | function | [49](<../../tests/test_chat_requests.py#L49>) |
| `ChatRequestTests.test_request_ids_are_scoped_to_topic` | function | [55](<../../tests/test_chat_requests.py#L55>) |
| `ChatRequestTests.test_restart_marks_incomplete_requests_but_preserves_completed_reply` | function | [59](<../../tests/test_chat_requests.py#L59>) |
| `ChatRequestTests.test_legacy_clients_get_new_ids_and_invalid_ids_are_rejected` | function | [70](<../../tests/test_chat_requests.py#L70>) |
| `ChatRequestTests.test_deleting_topic_removes_delivery_records` | function | [76](<../../tests/test_chat_requests.py#L76>) |

## tests/test_collaboration.py

离线回归测试；371 行；[打开文件](<../../tests/test_collaboration.py#L1>)。

依赖：`concurrent.futures`, `db`, `json`, `pathlib`, `personal.agents`, `personal.chat_requests`, `personal.delegation`, `personal.memory_decisions`, `personal.store`, `research.store`, `sqlite3`, `tempfile`, `threading`, `time`, `tools.personal_tools`, `tools.task_context`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `CollaborationTests` | class | [23](<../../tests/test_collaboration.py#L23>) |
| `CollaborationTests.setUp` | function | [24](<../../tests/test_collaboration.py#L24>) |
| `CollaborationTests.cleanup` | function | [44](<../../tests/test_collaboration.py#L44>) |
| `CollaborationTests.create_child` | function | [50](<../../tests/test_collaboration.py#L50>) |
| `CollaborationTests.run_child` | function | [57](<../../tests/test_collaboration.py#L57>) |
| `CollaborationTests.offer` | function | [64](<../../tests/test_collaboration.py#L64>) |
| `CollaborationTests.complete` | function | [67](<../../tests/test_collaboration.py#L67>) |
| `CollaborationTests.evidence` | function | [74](<../../tests/test_collaboration.py#L74>) |
| `CollaborationTests.save` | function | [84](<../../tests/test_collaboration.py#L84>) |
| `CollaborationTests.test_name_auto_shares_and_later_confirmation_uses_original_user_row` | function | [88](<../../tests/test_collaboration.py#L88>) |
| `CollaborationTests.test_explicit_private_request_overrides_model_public_guess` | function | [95](<../../tests/test_collaboration.py#L95>) |
| `CollaborationTests.test_role_and_project_auto_scope_are_distinct` | function | [101](<../../tests/test_collaboration.py#L101>) |
| `CollaborationTests.test_assistant_tool_other_topic_and_synthetic_rows_cannot_be_evidence` | function | [110](<../../tests/test_collaboration.py#L110>) |
| `CollaborationTests.test_future_unconsumed_user_messages_do_not_enter_evidence_snapshot` | function | [123](<../../tests/test_collaboration.py#L123>) |
| `CollaborationTests.test_uncertain_scope_is_durable_and_not_saved_until_user_selects` | function | [128](<../../tests/test_collaboration.py#L128>) |
| `CollaborationTests.test_sensitive_info_requires_choice_even_if_model_predicts_profile` | function | [144](<../../tests/test_collaboration.py#L144>) |
| `CollaborationTests.test_skip_never_saves_and_concurrent_scope_choices_only_write_once` | function | [148](<../../tests/test_collaboration.py#L148>) |
| `CollaborationTests.test_skip_never_saves_and_concurrent_scope_choices_only_write_once.select` | function | [151](<../../tests/test_collaboration.py#L151>) |
| `CollaborationTests.test_scope_card_rejects_stale_memory_revision` | function | [162](<../../tests/test_collaboration.py#L162>) |
| `CollaborationTests.test_offer_is_nonblocking_and_repeat_offer_is_idempotent` | function | [169](<../../tests/test_collaboration.py#L169>) |
| `CollaborationTests.test_two_concurrent_confirmations_start_one_child_without_switching_parent` | function | [176](<../../tests/test_collaboration.py#L176>) |
| `CollaborationTests.test_main_busy_defers_delivery_and_idle_delivers_once_only_to_origin` | function | [187](<../../tests/test_collaboration.py#L187>) |
| `CollaborationTests.test_restart_replays_undelivered_result_but_not_execution_or_notification` | function | [205](<../../tests/test_collaboration.py#L205>) |
| `CollaborationTests.test_restart_marks_active_interrupted_and_preserves_queued_work` | function | [215](<../../tests/test_collaboration.py#L215>) |
| `CollaborationTests.test_recovery_adopts_completed_request_before_job_commit` | function | [226](<../../tests/test_collaboration.py#L226>) |
| `CollaborationTests.test_cancel_queued_never_starts_and_cancel_running_wins_finish_race` | function | [240](<../../tests/test_collaboration.py#L240>) |
| `CollaborationTests.test_deleted_origin_never_retargets_completion_to_active_topic` | function | [256](<../../tests/test_collaboration.py#L256>) |
| `CollaborationTests.test_cancellation_during_child_creation_prevents_first_model_call` | function | [265](<../../tests/test_collaboration.py#L265>) |
| `CollaborationTests.test_cancellation_during_child_creation_prevents_first_model_call.cancel_before_return` | function | [268](<../../tests/test_collaboration.py#L268>) |
| `CollaborationTests.test_outbox_failure_rolls_back_message_and_delivery_marker_together` | function | [279](<../../tests/test_collaboration.py#L279>) |
| `CollaborationTests.test_budget_exhaustion_is_partial_not_success` | function | [293](<../../tests/test_collaboration.py#L293>) |
| `CollaborationTests.test_long_child_report_retains_download_links_in_parent_delivery` | function | [303](<../../tests/test_collaboration.py#L303>) |
| `CollaborationTests.test_long_child_report_retains_download_links_in_parent_delivery.run` | function | [304](<../../tests/test_collaboration.py#L304>) |
| `CollaborationTests.test_nickname_schema_migration_preserves_custom_profile_and_adds_history` | function | [323](<../../tests/test_collaboration.py#L323>) |
| `CollaborationTests.test_only_main_can_offer_and_child_or_foreign_topic_cannot_confirm` | function | [334](<../../tests/test_collaboration.py#L334>) |
| `CollaborationTests.test_worker_bound_and_failure_are_persisted` | function | [345](<../../tests/test_collaboration.py#L345>) |
| `CollaborationTests.test_nickname_edit_preserves_role_identity_memory_and_history` | function | [360](<../../tests/test_collaboration.py#L360>) |

## tests/test_context_focus.py

离线回归测试；151 行；[打开文件](<../../tests/test_context_focus.py#L1>)。

依赖：`ast`, `context_focus`, `contextlib`, `io`, `pathlib`, `tools.focus_tools`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FocusSelectionTests` | class | [13](<../../tests/test_context_focus.py#L13>) |
| `FocusSelectionTests.setUp` | function | [14](<../../tests/test_context_focus.py#L14>) |
| `FocusSelectionTests.test_default_keeps_all_blocks_without_mutating_input` | function | [23](<../../tests/test_context_focus.py#L23>) |
| `FocusSelectionTests.test_focused_context_keeps_task_plan_and_tools` | function | [31](<../../tests/test_context_focus.py#L31>) |
| `FocusSelectionTests.test_pressure_never_reintroduces_removed_blocks` | function | [36](<../../tests/test_context_focus.py#L36>) |
| `FocusSelectionTests.test_pressure_at_level_13_reduces_selected_blocks` | function | [49](<../../tests/test_context_focus.py#L49>) |
| `FocusSelectionTests.test_strictest_threshold_does_not_restore_full_context` | function | [54](<../../tests/test_context_focus.py#L54>) |
| `FocusSelectionTests.test_explicit_and_custom_choices_are_not_automatically_changed` | function | [57](<../../tests/test_context_focus.py#L57>) |
| `FocusSelectionTests.test_custom_selection_overrides_the_default_full_context` | function | [61](<../../tests/test_context_focus.py#L61>) |
| `FocusToolTests` | class | [66](<../../tests/test_context_focus.py#L66>) |
| `FocusToolTests.setUp` | function | [67](<../../tests/test_context_focus.py#L67>) |
| `FocusToolTests.test_manual_focus_does_not_import_the_server` | function | [73](<../../tests/test_context_focus.py#L73>) |
| `FocusToolTests.test_no_topic_does_not_write_state` | function | [82](<../../tests/test_context_focus.py#L82>) |
| `ServerPressureTests` | class | [90](<../../tests/test_context_focus.py#L90>) |
| `ServerPressureTests.setUpClass` | function | [92](<../../tests/test_context_focus.py#L92>) |
| `ServerPressureTests.run_pressure` | function | [108](<../../tests/test_context_focus.py#L108>) |
| `ServerPressureTests.test_recomposition_preserves_rule_reminders` | function | [132](<../../tests/test_context_focus.py#L132>) |
| `ServerPressureTests.test_larger_recomposition_is_rejected` | function | [138](<../../tests/test_context_focus.py#L138>) |
| `ServerPressureTests.test_explicit_focus_is_preserved_by_server` | function | [144](<../../tests/test_context_focus.py#L144>) |

## tests/test_currency.py

离线回归测试；43 行；[打开文件](<../../tests/test_currency.py#L1>)。

依赖：`copy`, `custom_providers`, `intelligence.config`, `intelligence.router`, `io`, `json`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RenminbiTests` | class | [12](<../../tests/test_currency.py#L12>) |
| `RenminbiTests.balance` | function | [13](<../../tests/test_currency.py#L13>) |
| `RenminbiTests.test_provider_prefers_actual_cny_and_exposes_expected_balance_field` | function | [18](<../../tests/test_currency.py#L18>) |
| `RenminbiTests.test_foreign_balance_keeps_units_and_absent_balance_is_not_zero` | function | [25](<../../tests/test_currency.py#L25>) |
| `RenminbiTests.test_legacy_foreign_prices_cannot_become_cny_costs` | function | [30](<../../tests/test_currency.py#L30>) |

## tests/test_delivery_contracts.py

离线回归测试；187 行；[打开文件](<../../tests/test_delivery_contracts.py#L1>)。

依赖：`concurrent.futures`, `intelligence.contracts`, `intelligence.runtime`, `intelligence.verification`, `io`, `json`, `openpyxl`, `pathlib`, `personal.budget`, `personal.response_guard`, `queue`, `tempfile`, `threading`, `tools.bash`, `unittest`, `unittest.mock`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DeliveryContracts` | class | [20](<../../tests/test_delivery_contracts.py#L20>) |
| `DeliveryContracts.setUp` | function | [21](<../../tests/test_delivery_contracts.py#L21>) |
| `DeliveryContracts.docx` | function | [29](<../../tests/test_delivery_contracts.py#L29>) |
| `DeliveryContracts.legacy` | function | [36](<../../tests/test_delivery_contracts.py#L36>) |
| `DeliveryContracts.test_wrong_file_type_rejected_before_lock_and_valid_registration_still_works` | function | [40](<../../tests/test_delivery_contracts.py#L40>) |
| `DeliveryContracts.test_real_docx_text_counts_and_failed_content` | function | [46](<../../tests/test_delivery_contracts.py#L46>) |
| `DeliveryContracts.test_ignored_rejected_contract_cannot_silently_become_basic_success` | function | [56](<../../tests/test_delivery_contracts.py#L56>) |
| `DeliveryContracts.test_legacy_invalid_checklist_is_correctable_without_weakening_effective_rules` | function | [67](<../../tests/test_delivery_contracts.py#L67>) |
| `DeliveryContracts.test_valid_requirements_cannot_be_rewritten_even_with_correction_reason` | function | [87](<../../tests/test_delivery_contracts.py#L87>) |
| `DeliveryContracts.test_concurrent_identical_corrections_are_idempotent` | function | [95](<../../tests/test_delivery_contracts.py#L95>) |
| `DeliveryContracts.test_resource_limits_and_entity_xml_are_unverified_not_repairable_files` | function | [102](<../../tests/test_delivery_contracts.py#L102>) |
| `DeliveryContracts.test_formula_range_unknown_does_not_claim_success_or_trigger_repair` | function | [111](<../../tests/test_delivery_contracts.py#L111>) |
| `DeliveryContracts.test_auxiliary_unverified_is_labeled_separately_from_file_failure` | function | [120](<../../tests/test_delivery_contracts.py#L120>) |
| `DeliveryContracts.test_malformed_ranges_empty_requirements_and_path_escape_rejected` | function | [127](<../../tests/test_delivery_contracts.py#L127>) |
| `CompletionAndDecoding` | class | [135](<../../tests/test_delivery_contracts.py#L135>) |
| `CompletionAndDecoding.test_real_delivered_answer_and_optional_offer_do_not_force_tools` | function | [136](<../../tests/test_delivery_contracts.py#L136>) |
| `CompletionAndDecoding.test_dsml_is_never_visible_across_any_chunk_boundary` | function | [144](<../../tests/test_delivery_contracts.py#L144>) |
| `CompletionAndDecoding.test_normal_code_html_math_preserved_and_partial_markup_quarantined` | function | [154](<../../tests/test_delivery_contracts.py#L154>) |
| `CompletionAndDecoding.test_utf8_and_windows_output_are_decoded_before_streaming` | function | [162](<../../tests/test_delivery_contracts.py#L162>) |
| `CompletionAndDecoding.test_actual_hidden_cmd_chinese_filename` | function | [174](<../../tests/test_delivery_contracts.py#L174>) |

## tests/test_delivery_debug.py

离线回归测试；188 行；[打开文件](<../../tests/test_delivery_debug.py#L1>)。

依赖：`intelligence.contracts`, `intelligence.text_requirements`, `intelligence.verification`, `io`, `json`, `llm`, `pathlib`, `personal.response_guard`, `tempfile`, `tools.edit_tool`, `tools.registry`, `unittest`, `unittest.mock`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `RequirementGroundingTests` | class | [17](<../../tests/test_delivery_debug.py#L17>) |
| `RequirementGroundingTests.test_actual_ambiguous_request_cannot_invent_hard_tolerance_or_paragraphs` | function | [18](<../../tests/test_delivery_debug.py#L18>) |
| `RequirementGroundingTests.test_explicit_limits_are_derived_not_weakened_by_model` | function | [34](<../../tests/test_delivery_debug.py#L34>) |
| `RequirementGroundingTests.test_goals_have_no_made_up_range_but_exact_and_range_requests_do` | function | [43](<../../tests/test_delivery_debug.py#L43>) |
| `RequirementGroundingTests.test_old_inferred_limits_can_be_corrected_but_explicit_ones_cannot` | function | [50](<../../tests/test_delivery_debug.py#L50>) |
| `ExactEditingTests` | class | [58](<../../tests/test_delivery_debug.py#L58>) |
| `ExactEditingTests.test_sentence_edit_preserves_entire_surrounding_paragraph` | function | [59](<../../tests/test_delivery_debug.py#L59>) |
| `ExactEditingTests.test_exact_match_wins_over_similar_longer_line` | function | [65](<../../tests/test_delivery_debug.py#L65>) |
| `ExactEditingTests.test_partial_batch_never_writes_and_whitespace_only_matching_works` | function | [71](<../../tests/test_delivery_debug.py#L71>) |
| `WireAndFinalizationTests` | class | [78](<../../tests/test_delivery_debug.py#L78>) |
| `WireAndFinalizationTests.test_thinking_mode_switch_preserves_tool_history_without_fabricating_reasoning` | function | [79](<../../tests/test_delivery_debug.py#L79>) |
| `WireAndFinalizationTests.test_malformed_json_never_executes_partial_arguments_or_defaults` | function | [94](<../../tests/test_delivery_debug.py#L94>) |
| `WireAndFinalizationTests.test_bad_wire_arguments_keep_usage_and_tool_pair_with_explicit_error` | function | [108](<../../tests/test_delivery_debug.py#L108>) |
| `WireAndFinalizationTests.test_finalization_is_grounded_snapshot_not_unfinished_tool_history` | function | [122](<../../tests/test_delivery_debug.py#L122>) |
| `WireAndFinalizationTests.test_reasoning_and_explicit_no_tools_wire` | function | [128](<../../tests/test_delivery_debug.py#L128>) |
| `WireAndFinalizationTests.test_tool_call_finish_reason_and_trailing_usage_are_preserved` | function | [140](<../../tests/test_delivery_debug.py#L140>) |
| `WireAndFinalizationTests.test_text_finish_waits_for_trailing_usage_and_emits_done_once` | function | [156](<../../tests/test_delivery_debug.py#L156>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage` | function | [169](<../../tests/test_delivery_debug.py#L169>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail` | class | [170](<../../tests/test_delivery_debug.py#L170>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail.__iter__` | function | [172](<../../tests/test_delivery_debug.py#L172>) |
| `WireAndFinalizationTests.test_usage_drain_failure_preserves_completed_text_and_unknown_usage.BrokenTail.close` | function | [175](<../../tests/test_delivery_debug.py#L175>) |

## tests/test_document_tools.py

离线回归测试；79 行；[打开文件](<../../tests/test_document_tools.py#L1>)。

依赖：`docx`, `intelligence.verification`, `pathlib`, `tempfile`, `tools.document_tools`, `tools.file_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `DocumentToolTests` | class | [11](<../../tests/test_document_tools.py#L11>) |
| `DocumentToolTests.test_retitle_preserves_body_tables_styles_and_original_when_saving_as` | function | [12](<../../tests/test_document_tools.py#L12>) |
| `DocumentToolTests.setUp` | function | [27](<../../tests/test_document_tools.py#L27>) |
| `DocumentToolTests.test_quotes_multiline_and_code_text_stay_exact_data` | function | [34](<../../tests/test_document_tools.py#L34>) |
| `DocumentToolTests.test_failed_replace_keeps_previous_document_and_cleans_staging_file` | function | [49](<../../tests/test_document_tools.py#L49>) |
| `DocumentToolTests.test_invalid_input_and_paths_never_write` | function | [58](<../../tests/test_document_tools.py#L58>) |
| `DocumentToolTests.test_revision_replaces_the_actual_word_and_uses_no_script` | function | [70](<../../tests/test_document_tools.py#L70>) |

## tests/test_evaluation_bounds.py

离线回归测试；41 行；[打开文件](<../../tests/test_evaluation_bounds.py#L1>)。

依赖：`docx`, `intelligence.requirements`, `intelligence.text_requirements`, `intelligence.verification`, `json`, `pathlib`, `tempfile`, `unittest`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ExplicitBoundaryRegression` | class | [12](<../../tests/test_evaluation_bounds.py#L12>) |
| `ExplicitBoundaryRegression.test_named_and_prohibitive_bounds_keep_their_direction` | function | [13](<../../tests/test_evaluation_bounds.py#L13>) |
| `ExplicitBoundaryRegression.test_distant_or_approximate_bound_is_not_an_exact_limit` | function | [23](<../../tests/test_evaluation_bounds.py#L23>) |
| `ExplicitBoundaryRegression.test_real_word_is_rejected_when_named_limit_is_exceeded` | function | [27](<../../tests/test_evaluation_bounds.py#L27>) |
| `ExplicitBoundaryRegression.test_cancelled_conditions_differ_from_prohibitive_bounds` | function | [35](<../../tests/test_evaluation_bounds.py#L35>) |

## tests/test_execution_contract.py

离线回归测试；274 行；[打开文件](<../../tests/test_execution_contract.py#L1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `loop_detector`, `mcp_client`, `pathlib`, `tempfile`, `threading`, `tools`, `tools.meta_tools`, `tools.progress`, `tools.task_context`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ExecutionContractTests` | class | [19](<../../tests/test_execution_contract.py#L19>) |
| `ExecutionContractTests.setUp` | function | [20](<../../tests/test_execution_contract.py#L20>) |
| `ExecutionContractTests.turn` | function | [32](<../../tests/test_execution_contract.py#L32>) |
| `ExecutionContractTests.install` | function | [36](<../../tests/test_execution_contract.py#L36>) |
| `ExecutionContractTests.forms` | function | [44](<../../tests/test_execution_contract.py#L44>) |
| `ExecutionContractTests.test_disabled_tool_cannot_execute_directly` | function | [50](<../../tests/test_execution_contract.py#L50>) |
| `ExecutionContractTests.test_all_call_forms_share_policy_and_one_result_envelope` | function | [58](<../../tests/test_execution_contract.py#L58>) |
| `ExecutionContractTests.test_gateway_cannot_bypass_fetch_policy_with_flat_or_json_args` | function | [73](<../../tests/test_execution_contract.py#L73>) |
| `ExecutionContractTests.test_failed_execution_and_bookkeeping_do_not_reset_discovery` | function | [83](<../../tests/test_execution_contract.py#L83>) |
| `ExecutionContractTests.test_planning_phase_is_enforced_at_execution_and_survives_new_turn` | function | [94](<../../tests/test_execution_contract.py#L94>) |
| `ExecutionContractTests.test_quoted_or_negated_confirmation_does_not_release_planning` | function | [111](<../../tests/test_execution_contract.py#L111>) |
| `ExecutionContractTests.test_actual_gateway_sources_are_observed_once_with_the_right_url` | function | [120](<../../tests/test_execution_contract.py#L120>) |
| `ExecutionContractTests.test_failed_tool_cannot_keep_running_or_clear_stop_with_a_later_success` | function | [134](<../../tests/test_execution_contract.py#L134>) |
| `ExecutionContractTests.test_new_read_results_allow_long_research_but_identical_reads_are_bounded` | function | [146](<../../tests/test_execution_contract.py#L146>) |
| `ExecutionContractTests.test_real_different_writes_are_progress_but_repeated_checkpoints_are_not` | function | [156](<../../tests/test_execution_contract.py#L156>) |
| `ExecutionContractTests.test_memory_reads_allowed_while_planning_but_writes_and_extensions_are_not` | function | [165](<../../tests/test_execution_contract.py#L165>) |
| `ExecutionContractTests.test_mcp_tools_use_the_same_capability_snapshot_and_preserve_error_flag` | function | [179](<../../tests/test_execution_contract.py#L179>) |
| `ExecutionContractTests.test_two_topics_have_independent_planning_gates_and_cancel_is_explicit` | function | [195](<../../tests/test_execution_contract.py#L195>) |
| `ExecutionContractTests.test_visibility_and_execution_use_the_same_frozen_enabled_snapshot` | function | [201](<../../tests/test_execution_contract.py#L201>) |
| `ExecutionContractTests.test_latest_requirements_survive_planning_revisions_and_confirmation` | function | [208](<../../tests/test_execution_contract.py#L208>) |
| `ExecutionContractTests.test_repair_then_retry_is_not_mistaken_for_an_identical_failure_loop` | function | [220](<../../tests/test_execution_contract.py#L220>) |
| `ExecutionContractTests.test_archive_pagination_is_progress_but_cannot_reset_discovery` | function | [228](<../../tests/test_execution_contract.py#L228>) |
| `ExecutionContractTests.test_multiaction_reads_do_not_reset_failed_execution_or_count_changed_arguments` | function | [244](<../../tests/test_execution_contract.py#L244>) |
| `ExecutionContractTests.test_legacy_loop_warnings_do_not_leak_into_the_next_request` | function | [263](<../../tests/test_execution_contract.py#L263>) |

## tests/test_file_delivery.py

离线回归测试；30 行；[打开文件](<../../tests/test_file_delivery.py#L1>)。

依赖：`file_delivery`, `unittest`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FileDeliveryTests` | class | [7](<../../tests/test_file_delivery.py#L7>) |
| `FileDeliveryTests.test_chinese_excel_download_has_real_name_and_type` | function | [8](<../../tests/test_file_delivery.py#L8>) |
| `FileDeliveryTests.test_preview_media_stays_inline_but_html_is_downloaded` | function | [16](<../../tests/test_file_delivery.py#L16>) |
| `FileDeliveryTests.test_header_never_contains_raw_control_characters` | function | [21](<../../tests/test_file_delivery.py#L21>) |

## tests/test_intelligence.py

离线回归测试；373 行；[打开文件](<../../tests/test_intelligence.py#L1>)。

依赖：`copy`, `intelligence`, `intelligence.api`, `intelligence.experience`, `intelligence.jev`, `intelligence.optimizer`, `intelligence.router`, `intelligence.runtime`, `intelligence.store`, `intelligence.verification`, `io`, `json`, `llm`, `llm_cache`, `openpyxl`, `pathlib`, `personal.budget`, `research.model`, `tempfile`, `threading`, `time`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `IntelligenceCase` | class | [25](<../../tests/test_intelligence.py#L25>) |
| `IntelligenceCase.setUp` | function | [26](<../../tests/test_intelligence.py#L26>) |
| `IntelligenceCase.turn` | function | [34](<../../tests/test_intelligence.py#L34>) |
| `ConfigurationTests` | class | [38](<../../tests/test_intelligence.py#L38>) |
| `ConfigurationTests.test_default_does_not_require_or_disclose_keys` | function | [39](<../../tests/test_intelligence.py#L39>) |
| `ConfigurationTests.test_revisions_and_invalid_values_do_not_overwrite` | function | [51](<../../tests/test_intelligence.py#L51>) |
| `RouterTests` | class | [63](<../../tests/test_intelligence.py#L63>) |
| `RouterTests.setUp` | function | [64](<../../tests/test_intelligence.py#L64>) |
| `RouterTests.route` | function | [73](<../../tests/test_intelligence.py#L73>) |
| `RouterTests.test_simple_escalation_and_original_config_immutability` | function | [77](<../../tests/test_intelligence.py#L77>) |
| `RouterTests.test_finalization_uses_fast_slot_after_complex_work_or_tool_failure` | function | [84](<../../tests/test_intelligence.py#L84>) |
| `RouterTests.test_shadow_missing_model_and_context_keep_original` | function | [89](<../../tests/test_intelligence.py#L89>) |
| `RouterTests.test_tool_images_json_and_incomplete_pairs_gate_switch` | function | [97](<../../tests/test_intelligence.py#L97>) |
| `RouterTests.test_credentials_never_cross_endpoints` | function | [106](<../../tests/test_intelligence.py#L106>) |
| `RouterTests.test_cache_namespaces_provider_protocol_and_thinking` | function | [115](<../../tests/test_intelligence.py#L115>) |
| `RouterTests.test_failed_optional_models_fall_back_without_changing_budget` | function | [123](<../../tests/test_intelligence.py#L123>) |
| `RouterTests.test_missing_usage_or_prices_are_unknown_not_free` | function | [132](<../../tests/test_intelligence.py#L132>) |
| `JevTests` | class | [141](<../../tests/test_intelligence.py#L141>) |
| `JevTests.response` | function | [142](<../../tests/test_intelligence.py#L142>) |
| `JevTests.response.answer` | function | [143](<../../tests/test_intelligence.py#L143>) |
| `JevTests.test_wire_contract_and_shared_budget` | function | [149](<../../tests/test_intelligence.py#L149>) |
| `JevTests.test_wire_contract_and_shared_budget.transport` | function | [152](<../../tests/test_intelligence.py#L152>) |
| `JevTests.test_malformed_low_confidence_timeout_and_cancel` | function | [164](<../../tests/test_intelligence.py#L164>) |
| `JevTests.test_secret_requests_skip_new_provider` | function | [182](<../../tests/test_intelligence.py#L182>) |
| `JevTests.test_jev_leaves_last_generation_call_available` | function | [188](<../../tests/test_intelligence.py#L188>) |
| `VerificationTests` | class | [197](<../../tests/test_intelligence.py#L197>) |
| `VerificationTests.workbook` | function | [198](<../../tests/test_intelligence.py#L198>) |
| `VerificationTests.test_workbook_checks_and_formula_limit_are_honest` | function | [205](<../../tests/test_intelligence.py#L205>) |
| `VerificationTests.test_modified_file_revalidated_and_missing_extension_detected` | function | [215](<../../tests/test_intelligence.py#L215>) |
| `VerificationTests.test_csv_json_missing_files_and_path_boundaries` | function | [225](<../../tests/test_intelligence.py#L225>) |
| `VerificationTests.test_contract_cannot_drop_requirements_after_failure` | function | [233](<../../tests/test_intelligence.py#L233>) |
| `VerificationTests.test_auxiliary_source_does_not_disqualify_checked_deliverable` | function | [245](<../../tests/test_intelligence.py#L245>) |
| `VerificationTests.test_cancel_and_budget_never_allow_repair` | function | [251](<../../tests/test_intelligence.py#L251>) |
| `VerificationTests.test_optional_store_failure_preserves_answer_without_claiming_verification` | function | [257](<../../tests/test_intelligence.py#L257>) |
| `ExperienceTests` | class | [272](<../../tests/test_intelligence.py#L272>) |
| `ExperienceTests.propose` | function | [273](<../../tests/test_intelligence.py#L273>) |
| `ExperienceTests.test_candidates_not_in_context_and_other_roles_cannot_see` | function | [276](<../../tests/test_intelligence.py#L276>) |
| `ExperienceTests.test_version_conflict_expiration_links_and_replacement_cycle` | function | [284](<../../tests/test_intelligence.py#L284>) |
| `ExperienceTests.test_cross_scope_links_and_unverified_learning_rejected` | function | [296](<../../tests/test_intelligence.py#L296>) |
| `ExperienceTests.test_prompt_activation_is_scoped_and_pinned_per_turn` | function | [301](<../../tests/test_intelligence.py#L301>) |
| `ApiAndResearchTests` | class | [314](<../../tests/test_intelligence.py#L314>) |
| `ApiAndResearchTests.test_management_origin_and_topic_isolation` | function | [315](<../../tests/test_intelligence.py#L315>) |
| `ApiAndResearchTests.test_research_uses_same_router_and_counts_retries` | function | [327](<../../tests/test_intelligence.py#L327>) |
| `OptimizerTests` | class | [342](<../../tests/test_intelligence.py#L342>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection` | function | [343](<../../tests/test_intelligence.py#L343>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture` | class | [348](<../../tests/test_intelligence.py#L348>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture.complete` | function | [349](<../../tests/test_intelligence.py#L349>) |
| `OptimizerTests.test_gepa_runs_and_keeps_holdout_out_of_reflection.Fixture.json` | function | [353](<../../tests/test_intelligence.py#L353>) |
| `OptimizerTests.test_duplicate_split_groups_rejected` | function | [364](<../../tests/test_intelligence.py#L364>) |

## tests/test_legacy_repairs.py

离线回归测试；149 行；[打开文件](<../../tests/test_legacy_repairs.py#L1>)。

依赖：`context_focus`, `custom_providers`, `memory.file_crystal_store`, `memory.file_slicer`, `pathlib`, `sqlite3`, `task.executor`, `tempfile`, `tools.focus_tools`, `tools.order_memory_core`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FocusLifetimeTests` | class | [17](<../../tests/test_legacy_repairs.py#L17>) |
| `FocusLifetimeTests.setUp` | function | [18](<../../tests/test_legacy_repairs.py#L18>) |
| `FocusLifetimeTests.configure` | function | [24](<../../tests/test_legacy_repairs.py#L24>) |
| `FocusLifetimeTests.test_countdown_survives_separate_request_reads` | function | [29](<../../tests/test_legacy_repairs.py#L29>) |
| `FocusLifetimeTests.test_new_setting_is_not_consumed_by_previous_call` | function | [41](<../../tests/test_legacy_repairs.py#L41>) |
| `CrystalInvalidationTests` | class | [49](<../../tests/test_legacy_repairs.py#L49>) |
| `CrystalInvalidationTests.setUp` | function | [50](<../../tests/test_legacy_repairs.py#L50>) |
| `CrystalInvalidationTests.states` | function | [64](<../../tests/test_legacy_repairs.py#L64>) |
| `CrystalInvalidationTests.test_changed_leaf_invalidates_all_ancestors` | function | [71](<../../tests/test_legacy_repairs.py#L71>) |
| `CrystalInvalidationTests.test_append_invalidates_summaries_but_keeps_original_leaf` | function | [76](<../../tests/test_legacy_repairs.py#L76>) |
| `CrystalInvalidationTests.test_file_deletion_invalidates_old_tree` | function | [81](<../../tests/test_legacy_repairs.py#L81>) |
| `OrderMemoryTests` | class | [89](<../../tests/test_legacy_repairs.py#L89>) |
| `OrderMemoryTests.setUp` | function | [90](<../../tests/test_legacy_repairs.py#L90>) |
| `OrderMemoryTests.test_unknown_is_not_arbitrarily_ordered` | function | [96](<../../tests/test_legacy_repairs.py#L96>) |
| `OrderMemoryTests.test_normalization_and_persistence` | function | [101](<../../tests/test_legacy_repairs.py#L101>) |
| `OrderMemoryTests.test_repetition_reduces_updates_but_not_event_writes` | function | [107](<../../tests/test_legacy_repairs.py#L107>) |
| `OrderMemoryTests.test_cycle_is_recorded_without_overwriting_weights` | function | [113](<../../tests/test_legacy_repairs.py#L113>) |
| `OrderMemoryTests.test_contexts_allow_opposite_preferences` | function | [121](<../../tests/test_legacy_repairs.py#L121>) |
| `LegacyExecutionTests` | class | [130](<../../tests/test_legacy_repairs.py#L130>) |
| `LegacyExecutionTests.test_missing_model_cannot_mark_nodes_done` | function | [131](<../../tests/test_legacy_repairs.py#L131>) |
| `LegacyExecutionTests.test_provider_update_preserves_models_and_redacts_key` | function | [138](<../../tests/test_legacy_repairs.py#L138>) |

## tests/test_model_routing.py

离线回归测试；184 行；[打开文件](<../../tests/test_model_routing.py#L1>)。

依赖：`copy`, `intelligence`, `intelligence.router`, `io`, `json`, `llm`, `personal.budget`, `research.model`, `tests.test_intelligence`, `threading`, `unittest.mock`, `urllib.error`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ModelRoutingTests` | class | [17](<../../tests/test_model_routing.py#L17>) |
| `ModelRoutingTests.setUp` | function | [18](<../../tests/test_model_routing.py#L18>) |
| `ModelRoutingTests.route` | function | [30](<../../tests/test_model_routing.py#L30>) |
| `ModelRoutingTests.turn_with_routes` | function | [34](<../../tests/test_model_routing.py#L34>) |
| `ModelRoutingTests.test_legacy_config_load_and_secret_round_trip` | function | [38](<../../tests/test_model_routing.py#L38>) |
| `ModelRoutingTests.test_low_cost_key_and_latency_are_independent_of_main` | function | [52](<../../tests/test_model_routing.py#L52>) |
| `ModelRoutingTests.test_missing_credentials_fall_back_before_network` | function | [59](<../../tests/test_model_routing.py#L59>) |
| `ModelRoutingTests.test_capability_and_context_fallback_preserve_messages` | function | [68](<../../tests/test_model_routing.py#L68>) |
| `ModelRoutingTests.test_sensitive_context_and_authoritative_stages_avoid_economy` | function | [80](<../../tests/test_model_routing.py#L80>) |
| `ModelRoutingTests.test_request_escalates_without_repeating_failed_tier` | function | [89](<../../tests/test_model_routing.py#L89>) |
| `ModelRoutingTests.test_tool_failure_after_economy_failure_escalates_to_strong` | function | [100](<../../tests/test_model_routing.py#L100>) |
| `ModelRoutingTests.test_document_writer_uses_ordinary_tier_even_with_simple_prediction` | function | [107](<../../tests/test_model_routing.py#L107>) |
| `ModelRoutingTests.test_jev_is_skipped_when_rules_are_clear_but_used_for_uncertainty` | function | [113](<../../tests/test_model_routing.py#L113>) |
| `ModelRoutingTests.test_price_estimate_does_not_apply_short_input_price_to_large_input` | function | [124](<../../tests/test_model_routing.py#L124>) |
| `ModelRoutingTests.test_qwen_stream_body_has_provider_specific_options_and_preserves_tool_pairs` | function | [129](<../../tests/test_model_routing.py#L129>) |
| `ModelRoutingTests.test_optional_connection_timeout_has_no_same_model_retry` | function | [148](<../../tests/test_model_routing.py#L148>) |
| `ModelRoutingTests.test_http_json_and_timeout_failures_change_provider_without_key_leak` | function | [155](<../../tests/test_model_routing.py#L155>) |
| `ModelRoutingTests.test_summary_can_recover_from_two_failed_tiers` | function | [176](<../../tests/test_model_routing.py#L176>) |

## tests/test_personal.py

离线回归测试；223 行；[打开文件](<../../tests/test_personal.py#L1>)。

依赖：`json`, `pathlib`, `personal.api`, `personal.budget`, `personal.context`, `personal.store`, `research.store`, `tempfile`, `tools.personal_tools`, `tools.research_tools`, `tools.task_context`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PersonalTests` | class | [18](<../../tests/test_personal.py#L18>) |
| `PersonalTests.setUp` | function | [19](<../../tests/test_personal.py#L19>) |
| `PersonalTests.memory` | function | [25](<../../tests/test_personal.py#L25>) |
| `PersonalTests.project` | function | [28](<../../tests/test_personal.py#L28>) |
| `PersonalTests.test_global_memory_survives_reopen_and_new_conversation` | function | [31](<../../tests/test_personal.py#L31>) |
| `PersonalTests.test_project_scope_and_checkpoint_follow_explicit_attachment` | function | [36](<../../tests/test_personal.py#L36>) |
| `PersonalTests.test_correction_forgetting_and_audit` | function | [47](<../../tests/test_personal.py#L47>) |
| `PersonalTests.test_foreign_project_memory_cannot_be_changed_or_read` | function | [59](<../../tests/test_personal.py#L59>) |
| `PersonalTests.test_project_stale_revision_rejected` | function | [67](<../../tests/test_personal.py#L67>) |
| `PersonalTests.test_project_override_and_context_refresh_do_not_accumulate` | function | [74](<../../tests/test_personal.py#L74>) |
| `PersonalTests.test_bounded_context_advertises_omitted_memories` | function | [90](<../../tests/test_personal.py#L90>) |
| `PersonalTests.test_chat_archives_round_trip_and_cannot_cross_topics` | function | [98](<../../tests/test_personal.py#L98>) |
| `PersonalTests.test_research_staleness_and_project_link_are_visible` | function | [114](<../../tests/test_personal.py#L114>) |
| `PersonalTests.test_tool_memory_requires_user_quote_and_explicit_topic` | function | [127](<../../tests/test_personal.py#L127>) |
| `PersonalTests.test_project_create_will_not_overwrite_existing_project` | function | [140](<../../tests/test_personal.py#L140>) |
| `PersonalTests.test_research_tool_binds_request_topic_and_selected_sources` | function | [148](<../../tests/test_personal.py#L148>) |
| `PersonalTests.test_personal_api_validation_and_explicit_ui_edit` | function | [162](<../../tests/test_personal.py#L162>) |
| `PersonalTests.test_budget_counts_failed_calls_and_refuses_reset_by_continuation` | function | [175](<../../tests/test_personal.py#L175>) |
| `PersonalTests.test_budget_enforces_time_and_output_allowance` | function | [185](<../../tests/test_personal.py#L185>) |
| `PersonalTests.test_budget_settles_actual_usage_without_refunding_a_failed_attempt` | function | [192](<../../tests/test_personal.py#L192>) |
| `PersonalTests.test_budget_unknown_usage_remains_charged_and_high_actual_is_settled` | function | [201](<../../tests/test_personal.py#L201>) |
| `PersonalTests.test_budget_uses_last_call_to_finalize_without_raising_limits` | function | [210](<../../tests/test_personal.py#L210>) |

## tests/test_phase_transition.py

离线回归测试；129 行；[打开文件](<../../tests/test_phase_transition.py#L1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `pathlib`, `personal.context`, `personal.response_guard`, `tempfile`, `threading`, `tools`, `tools.discover`, `tools.execution`, `tools.file_tools`, `tools.meta_tools`, `tools.task_context`, `tools.task_v4_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PhaseTransitionTests` | class | [26](<../../tests/test_phase_transition.py#L26>) |
| `PhaseTransitionTests.setUp` | function | [27](<../../tests/test_phase_transition.py#L27>) |
| `PhaseTransitionTests.turn` | function | [39](<../../tests/test_phase_transition.py#L39>) |
| `PhaseTransitionTests.test_confirmation_accepts_objects_and_normal_imperatives` | function | [43](<../../tests/test_phase_transition.py#L43>) |
| `PhaseTransitionTests.test_questions_quotes_conditions_and_negation_do_not_authorize` | function | [52](<../../tests/test_phase_transition.py#L52>) |
| `PhaseTransitionTests.test_persisted_plan_accepts_original_user_confirmation_and_opens_tools` | function | [67](<../../tests/test_phase_transition.py#L67>) |
| `PhaseTransitionTests.test_discovery_reports_existing_tools_restricted_by_phase` | function | [77](<../../tests/test_phase_transition.py#L77>) |
| `PhaseTransitionTests.test_inventory_uses_request_authorization_and_actual_schema_visibility` | function | [95](<../../tests/test_phase_transition.py#L95>) |
| `PhaseTransitionTests.test_tool_inventory_is_not_split_into_archive_pages` | function | [108](<../../tests/test_phase_transition.py#L108>) |
| `PhaseTransitionTests.test_finalization_preserves_actual_stop_code_and_known_restriction` | function | [115](<../../tests/test_phase_transition.py#L115>) |

## tests/test_public_access.py

离线回归测试；126 行；[打开文件](<../../tests/test_public_access.py#L1>)。

依赖：`concurrent.futures`, `db`, `io`, `json`, `os`, `pathlib`, `public_access`, `tempfile`, `tools.meta_tools`, `tools.registry`, `types`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `PublicAccessTests` | class | [15](<../../tests/test_public_access.py#L15>) |
| `PublicAccessTests.setUp` | function | [16](<../../tests/test_public_access.py#L16>) |
| `PublicAccessTests.test_admin_apis_closed_for_all_methods` | function | [30](<../../tests/test_public_access.py#L30>) |
| `PublicAccessTests.test_origin_and_body_length` | function | [40](<../../tests/test_public_access.py#L40>) |
| `PublicAccessTests.test_friends_can_follow_external_links_but_cross_site_api_is_rejected` | function | [51](<../../tests/test_public_access.py#L51>) |
| `PublicAccessTests.test_workspace_boundary_traversal_prefix_and_symlink` | function | [60](<../../tests/test_public_access.py#L60>) |
| `PublicAccessTests.test_upload_download_and_escape_do_not_touch_secret` | function | [72](<../../tests/test_public_access.py#L72>) |
| `PublicAccessTests.test_attachment_paths_and_arbitrary_json_rejected` | function | [91](<../../tests/test_public_access.py#L91>) |
| `PublicAccessTests.test_tool_guard_applies_even_without_role_context_and_to_nested_calls` | function | [97](<../../tests/test_public_access.py#L97>) |
| `PublicAccessTests.test_daily_allowance_atomic_persistent_and_shared` | function | [105](<../../tests/test_public_access.py#L105>) |
| `PublicAccessTests.test_daily_allowance_atomic_persistent_and_shared.reserve` | function | [106](<../../tests/test_public_access.py#L106>) |
| `PublicAccessTests.test_local_edition_not_restricted` | function | [117](<../../tests/test_public_access.py#L117>) |

## tests/test_research.py

离线回归测试；330 行；[打开文件](<../../tests/test_research.py#L1>)。

依赖：`json`, `pathlib`, `research.context`, `research.engine`, `research.evidence`, `research.model`, `research.store`, `task.dag`, `tempfile`, `threading`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `FixtureModel` | class | [16](<../../tests/test_research.py#L16>) |
| `FixtureModel.__init__` | function | [18](<../../tests/test_research.py#L18>) |
| `FixtureModel.charge` | function | [22](<../../tests/test_research.py#L22>) |
| `FixtureModel.json` | function | [26](<../../tests/test_research.py#L26>) |
| `FixtureModel.complete` | function | [33](<../../tests/test_research.py#L33>) |
| `StoreFixture` | class | [56](<../../tests/test_research.py#L56>) |
| `StoreFixture.setUp` | function | [57](<../../tests/test_research.py#L57>) |
| `StoreFixture.task` | function | [65](<../../tests/test_research.py#L65>) |
| `StoreFixture.engine` | function | [68](<../../tests/test_research.py#L68>) |
| `SourceTests` | class | [73](<../../tests/test_research.py#L73>) |
| `SourceTests.test_identical_content_does_not_invalidate` | function | [74](<../../tests/test_research.py#L74>) |
| `SourceTests.test_update_invalidates_tree_and_preserves_snapshot` | function | [80](<../../tests/test_research.py#L80>) |
| `SourceTests.test_deleted_source_cannot_be_read_as_current` | function | [92](<../../tests/test_research.py#L92>) |
| `SourceTests.test_summary_baseline_can_cite_visible_extracts` | function | [101](<../../tests/test_research.py#L101>) |
| `SourceTests.test_tool_outputs_are_scoped_to_task_and_survive_reopen` | function | [107](<../../tests/test_research.py#L107>) |
| `SourceTests.test_finish_cannot_clear_a_concurrent_source_update` | function | [114](<../../tests/test_research.py#L114>) |
| `SourceTests.test_failed_resume_keeps_old_report_stale` | function | [121](<../../tests/test_research.py#L121>) |
| `SourceTests.test_recovery_requires_explicit_resume` | function | [128](<../../tests/test_research.py#L128>) |
| `EvidenceTests` | class | [135](<../../tests/test_research.py#L135>) |
| `EvidenceTests.test_whitespace_normalization_maps_to_exact_original` | function | [136](<../../tests/test_research.py#L136>) |
| `EvidenceTests.test_fabricated_quote_cannot_be_upgraded_by_model` | function | [141](<../../tests/test_research.py#L141>) |
| `EvidenceTests.test_unselected_source_is_rejected` | function | [150](<../../tests/test_research.py#L150>) |
| `EvidenceTests.test_stale_evidence_is_rejected` | function | [157](<../../tests/test_research.py#L157>) |
| `EngineTests` | class | [165](<../../tests/test_research.py#L165>) |
| `EngineTests.test_interrupted_partial_plan_is_rebuilt` | function | [166](<../../tests/test_research.py#L166>) |
| `EngineTests.test_invalid_evidence_triggers_bounded_rework` | function | [175](<../../tests/test_research.py#L175>) |
| `EngineTests.test_invalid_evidence_triggers_bounded_rework.complete` | function | [179](<../../tests/test_research.py#L179>) |
| `EngineTests.test_real_dag_tool_loop_review_and_checkpoint` | function | [193](<../../tests/test_research.py#L193>) |
| `EngineTests.test_failure_is_not_fake_completion_and_can_resume` | function | [207](<../../tests/test_research.py#L207>) |
| `EngineTests.test_cancellation_does_not_commit_a_node` | function | [214](<../../tests/test_research.py#L214>) |
| `EngineTests.test_budget_stops_without_fake_answer` | function | [221](<../../tests/test_research.py#L221>) |
| `EngineTests.test_source_change_resets_only_affected_branch` | function | [228](<../../tests/test_research.py#L228>) |
| `EngineTests.test_initial_context_dependencies_are_tracked_even_without_citation` | function | [246](<../../tests/test_research.py#L246>) |
| `ContextTests` | class | [253](<../../tests/test_research.py#L253>) |
| `ContextTests.messages` | function | [254](<../../tests/test_research.py#L254>) |
| `ContextTests.assert_protocol` | function | [263](<../../tests/test_research.py#L263>) |
| `ContextTests.test_offload_can_restore_exact_result_after_restart` | function | [277](<../../tests/test_research.py#L277>) |
| `ContextTests.test_summary_preserves_task_and_complete_tool_pairs` | function | [288](<../../tests/test_research.py#L288>) |
| `BudgetTests` | class | [299](<../../tests/test_research.py#L299>) |
| `BudgetTests.test_cancel_and_call_limit` | function | [300](<../../tests/test_research.py#L300>) |
| `BudgetTests.test_token_reservation_leaves_room_for_response` | function | [309](<../../tests/test_research.py#L309>) |
| `DagTests` | class | [316](<../../tests/test_research.py#L316>) |
| `DagTests.test_missing_and_cross_task_dependencies_are_blocked` | function | [317](<../../tests/test_research.py#L317>) |

## tests/test_research_api.py

离线回归测试；215 行；[打开文件](<../../tests/test_research_api.py#L1>)。

依赖：`concurrent.futures`, `io`, `json`, `pathlib`, `research.api`, `research.engine`, `research.model`, `research.store`, `sys`, `tempfile`, `threading`, `types`, `unittest`, `unittest.mock`, `urllib.error`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ApiTests` | class | [18](<../../tests/test_research_api.py#L18>) |
| `ApiTests.setUp` | function | [19](<../../tests/test_research_api.py#L19>) |
| `ApiTests.invoke` | function | [33](<../../tests/test_research_api.py#L33>) |
| `ApiTests.test_cross_origin_mutation_rejected` | function | [38](<../../tests/test_research_api.py#L38>) |
| `ApiTests.test_import_memory_source_and_output_roundtrip` | function | [43](<../../tests/test_research_api.py#L43>) |
| `ApiTests.test_configuration_status_does_not_disclose_secret` | function | [53](<../../tests/test_research_api.py#L53>) |
| `ApiTests.test_invalid_budget_does_not_partially_save_model` | function | [62](<../../tests/test_research_api.py#L62>) |
| `ApiTests.test_settings_validate_save_and_reload_without_echoing_key` | function | [71](<../../tests/test_research_api.py#L71>) |
| `ApiTests.test_write_failure_rolls_back_config_and_preserves_cache` | function | [88](<../../tests/test_research_api.py#L88>) |
| `ApiTests.test_write_failure_rolls_back_config_and_preserves_cache.fail_settings` | function | [96](<../../tests/test_research_api.py#L96>) |
| `QueueTests` | class | [108](<../../tests/test_research_api.py#L108>) |
| `QueueTests.test_failure_before_engine_loop_has_terminal_status` | function | [109](<../../tests/test_research_api.py#L109>) |
| `QueueTests.test_cancelled_queue_does_not_start_model_work` | function | [122](<../../tests/test_research_api.py#L122>) |
| `QueueTests.test_cancel_during_completion_cannot_revert_terminal_state` | function | [144](<../../tests/test_research_api.py#L144>) |
| `QueueTests.test_cancel_during_completion_cannot_revert_terminal_state.complete` | function | [152](<../../tests/test_research_api.py#L152>) |
| `QueueTests.test_duplicate_resume_and_queue_limit` | function | [168](<../../tests/test_research_api.py#L168>) |
| `ModelTransportTests` | class | [187](<../../tests/test_research_api.py#L187>) |
| `ModelTransportTests.setUp` | function | [188](<../../tests/test_research_api.py#L188>) |
| `ModelTransportTests.test_transient_retry_consumes_shared_budget` | function | [193](<../../tests/test_research_api.py#L193>) |
| `ModelTransportTests.test_authentication_error_is_not_retried_or_echoed` | function | [203](<../../tests/test_research_api.py#L203>) |

## tests/test_review_protocol.py

离线回归测试；89 行；[打开文件](<../../tests/test_review_protocol.py#L1>)。

依赖：`docx`, `hashlib`, `intelligence.evidence_review`, `intelligence.review_client`, `json`, `pathlib`, `scripts.eval_live_matrix`, `tempfile`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ReviewProtocolTests` | class | [14](<../../tests/test_review_protocol.py#L14>) |
| `ReviewProtocolTests.setUp` | function | [15](<../../tests/test_review_protocol.py#L15>) |
| `ReviewProtocolTests.answer` | function | [20](<../../tests/test_review_protocol.py#L20>) |
| `ReviewProtocolTests.test_protocol_error_repairs_critic_without_mutating_document` | function | [25](<../../tests/test_review_protocol.py#L25>) |
| `ReviewProtocolTests.test_protocol_error_repairs_critic_without_mutating_document.answer` | function | [27](<../../tests/test_review_protocol.py#L27>) |
| `ReviewProtocolTests.test_repeated_bad_verdict_is_bounded_and_never_content_failure` | function | [35](<../../tests/test_review_protocol.py#L35>) |
| `ReviewProtocolTests.test_protocol_retry_deferral_does_not_spend_a_provider_attempt` | function | [42](<../../tests/test_review_protocol.py#L42>) |
| `ReviewProtocolTests.test_protocol_retry_deferral_does_not_spend_a_provider_attempt.answer` | function | [44](<../../tests/test_review_protocol.py#L44>) |
| `ReviewProtocolTests.test_inline_numbering_is_accepted_by_independent_evaluator` | function | [55](<../../tests/test_review_protocol.py#L55>) |
| `ReviewProtocolTests.test_common_numbering_layouts_and_counterexamples` | function | [62](<../../tests/test_review_protocol.py#L62>) |
| `ReviewProtocolTests.test_evaluation_keeps_unknown_usage_out_of_measured_totals` | function | [79](<../../tests/test_review_protocol.py#L79>) |

## tests/test_shell_contract.py

离线回归测试；60 行；[打开文件](<../../tests/test_shell_contract.py#L1>)。

依赖：`json`, `os`, `pathlib`, `sys`, `tempfile`, `tools`, `tools.bash`, `tools.check_python`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ShellContractTests` | class | [12](<../../tests/test_shell_contract.py#L12>) |
| `ShellContractTests.test_python_tool_uses_app_environment_for_office_files` | function | [13](<../../tests/test_shell_contract.py#L13>) |
| `ShellContractTests.test_shell_python_uses_app_environment` | function | [32](<../../tests/test_shell_contract.py#L32>) |
| `ShellContractTests.test_null_redirection_does_not_count_as_writing_a_device` | function | [37](<../../tests/test_shell_contract.py#L37>) |
| `ShellContractTests.test_multiline_python_is_rejected_before_a_process_can_falsely_succeed` | function | [43](<../../tests/test_shell_contract.py#L43>) |
| `ShellContractTests.test_single_line_command_still_returns_output` | function | [53](<../../tests/test_shell_contract.py#L53>) |

## tests/test_source_workflow.py

离线回归测试；262 行；[打开文件](<../../tests/test_source_workflow.py#L1>)。

依赖：`concurrent.futures`, `copy`, `http.server`, `intelligence.document_edit`, `intelligence.evidence_review`, `intelligence.runtime`, `intelligence.source_ledger`, `json`, `os`, `pathlib`, `personal.context`, `research.store`, `tempfile`, `tests.test_task_quality`, `threading`, `time`, `tools`, `tools.registry`, `tools.research_tools`, `unittest`, `unittest.mock`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `SourceWorkflowTests` | class | [17](<../../tests/test_source_workflow.py#L17>) |
| `SourceWorkflowTests.test_newly_located_evidence_invalidates_review_but_repeated_reads_reuse_it` | function | [18](<../../tests/test_source_workflow.py#L18>) |
| `SourceWorkflowTests.test_newly_located_evidence_invalidates_review_but_repeated_reads_reuse_it.answer` | function | [30](<../../tests/test_source_workflow.py#L30>) |
| `SourceWorkflowTests.test_review_reuses_english_evidence_focused_by_chinese_writer` | function | [49](<../../tests/test_source_workflow.py#L49>) |
| `SourceWorkflowTests.test_source_version_lookup_outage_never_turns_stale_cached_success_into_pass` | function | [58](<../../tests/test_source_workflow.py#L58>) |
| `SourceWorkflowTests.test_title_only_edits_compare_actual_body_and_do_not_ask_critic_to_guess` | function | [71](<../../tests/test_source_workflow.py#L71>) |
| `SourceWorkflowTests.test_title_edit_uses_the_named_original_instead_of_a_newer_unrelated_file` | function | [87](<../../tests/test_source_workflow.py#L87>) |
| `SourceWorkflowTests.test_source_tools_are_in_the_real_always_on_and_discovery_manifests` | function | [103](<../../tests/test_source_workflow.py#L103>) |
| `SourceWorkflowTests.test_targeted_evidence_read_is_bound_to_current_turn` | function | [112](<../../tests/test_source_workflow.py#L112>) |
| `SourceWorkflowTests.test_redirect_provenance_and_text_beyond_old_8000_limit_survive` | function | [126](<../../tests/test_source_workflow.py#L126>) |
| `SourceWorkflowTests.test_redirect_to_search_is_not_an_article` | function | [138](<../../tests/test_source_workflow.py#L138>) |
| `SourceWorkflowTests.test_source_library_original_is_readable_but_summary_and_stale_are_not` | function | [144](<../../tests/test_source_workflow.py#L144>) |
| `SourceWorkflowTests.test_archived_article_preserves_relevant_excerpt_and_full_restore` | function | [164](<../../tests/test_source_workflow.py#L164>) |
| `SourceWorkflowTests.test_search_failures_are_shared_by_concurrent_callers` | function | [174](<../../tests/test_source_workflow.py#L174>) |
| `SourceWorkflowTests.test_search_failures_are_shared_by_concurrent_callers.work` | function | [177](<../../tests/test_source_workflow.py#L177>) |
| `SourceWorkflowTests.test_different_queries_do_not_repeat_known_challenge_until_cooldown_expires` | function | [190](<../../tests/test_source_workflow.py#L190>) |
| `SourceWorkflowTests.test_optional_api_failure_falls_back_and_configuration_scopes_cache` | function | [203](<../../tests/test_source_workflow.py#L203>) |
| `SourceWorkflowTests.test_generic_navigation_links_cannot_be_parsed_as_search_results` | function | [216](<../../tests/test_source_workflow.py#L216>) |
| `SourceWorkflowTests.test_search_uses_remaining_deadline_for_last_provider` | function | [223](<../../tests/test_source_workflow.py#L223>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials` | function | [231](<../../tests/test_source_workflow.py#L231>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler` | class | [235](<../../tests/test_source_workflow.py#L235>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.log_message` | function | [236](<../../tests/test_source_workflow.py#L236>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.respond` | function | [237](<../../tests/test_source_workflow.py#L237>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.do_GET` | function | [240](<../../tests/test_source_workflow.py#L240>) |
| `SourceWorkflowTests.test_structured_provider_http_contracts_without_external_credentials.Handler.do_POST` | function | [243](<../../tests/test_source_workflow.py#L243>) |

## tests/test_task_completion.py

离线回归测试；87 行；[打开文件](<../../tests/test_task_completion.py#L1>)。

依赖：`json`, `pathlib`, `task.dag`, `task.executor`, `tempfile`, `tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TaskCompletionTests` | class | [12](<../../tests/test_task_completion.py#L12>) |
| `TaskCompletionTests.setUp` | function | [13](<../../tests/test_task_completion.py#L13>) |
| `TaskCompletionTests.set_leaf_done` | function | [22](<../../tests/test_task_completion.py#L22>) |
| `TaskCompletionTests.test_finish_aggregates_root_and_snapshot_and_is_idempotent` | function | [27](<../../tests/test_task_completion.py#L27>) |
| `TaskCompletionTests.test_pending_or_failed_leaf_cannot_mark_task_finished` | function | [36](<../../tests/test_task_completion.py#L36>) |
| `TaskCompletionTests.test_snapshot_failure_rolls_back_all_state_changes` | function | [47](<../../tests/test_task_completion.py#L47>) |
| `TaskCompletionTests.test_legacy_done_task_with_pending_root_is_reconciled_without_reflection` | function | [55](<../../tests/test_task_completion.py#L55>) |
| `TaskCompletionTests.test_repeated_finish_refreshes_legacy_file_without_repeating_reflection` | function | [62](<../../tests/test_task_completion.py#L62>) |

## tests/test_task_quality.py

离线回归测试；505 行；[打开文件](<../../tests/test_task_quality.py#L1>)。

依赖：`copy`, `intelligence.config`, `intelligence.contracts`, `intelligence.delivery_feedback`, `intelligence.evidence_review`, `intelligence.requirements`, `intelligence.review_client`, `intelligence.runtime`, `intelligence.search_quality`, `json`, `llm`, `pathlib`, `personal.budget`, `personal.context`, `tempfile`, `threading`, `tools.intelligence_tools`, `tools.registry`, `tools.web_search`, `unittest`, `unittest.mock`, `xml.sax.saxutils`, `zipfile`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `docx` | function | [19](<../../tests/test_task_quality.py#L19>) |
| `review_answer` | function | [25](<../../tests/test_task_quality.py#L25>) |
| `TaskQualityTests` | class | [33](<../../tests/test_task_quality.py#L33>) |
| `TaskQualityTests.setUp` | function | [34](<../../tests/test_task_quality.py#L34>) |
| `TaskQualityTests.turn` | function | [39](<../../tests/test_task_quality.py#L39>) |
| `TaskQualityTests.test_explicit_requirements_checked_even_without_declare` | function | [42](<../../tests/test_task_quality.py#L42>) |
| `TaskQualityTests.test_upper_bound_does_not_invent_minimum_and_checks_title` | function | [51](<../../tests/test_task_quality.py#L51>) |
| `TaskQualityTests.test_missing_requested_word_file_never_passes_as_markdown_or_empty` | function | [59](<../../tests/test_task_quality.py#L59>) |
| `TaskQualityTests.test_consumed_user_change_updates_bounds_without_model_weakening` | function | [71](<../../tests/test_task_quality.py#L71>) |
| `TaskQualityTests.test_ambiguous_and_multiple_documents_never_get_arbitrary_bounds` | function | [83](<../../tests/test_task_quality.py#L83>) |
| `TaskQualityTests.test_homework_wording_activates_requirements_and_document_action` | function | [92](<../../tests/test_task_quality.py#L92>) |
| `TaskQualityTests.test_actual_document_cannot_bypass_review_when_intent_classifier_misses` | function | [109](<../../tests/test_task_quality.py#L109>) |
| `TaskQualityTests.test_actual_document_binds_explicit_constraints_after_intent_miss` | function | [123](<../../tests/test_task_quality.py#L123>) |
| `TaskQualityTests.test_no_progress_blocks_more_network_searches_without_counting_as_provider_failure` | function | [131](<../../tests/test_task_quality.py#L131>) |
| `TaskQualityTests.test_only_verified_document_skips_more_reasoning` | function | [144](<../../tests/test_task_quality.py#L144>) |
| `TaskQualityTests.test_writing_cannot_evade_search_stop_by_fetching_index_or_repeating_failed_urls` | function | [156](<../../tests/test_task_quality.py#L156>) |
| `TaskQualityTests.test_exhausted_semantic_reviews_do_not_request_an_unverifiable_extra_rewrite` | function | [172](<../../tests/test_task_quality.py#L172>) |
| `TaskQualityTests.test_unsourced_draft_is_retained_but_cannot_be_declared_a_completed_report` | function | [185](<../../tests/test_task_quality.py#L185>) |
| `TaskQualityTests.test_document_tool_scope_keeps_writing_and_discovery_without_changing_other_chats` | function | [196](<../../tests/test_task_quality.py#L196>) |
| `TaskQualityTests.test_repeated_urls_are_not_new_progress` | function | [208](<../../tests/test_task_quality.py#L208>) |
| `TaskQualityTests.test_irrelevant_encyclopedia_falls_back_to_next_engine` | function | [216](<../../tests/test_task_quality.py#L216>) |
| `TaskQualityTests.test_sogou_preserves_article_links_after_other_engines_return_irrelevant_rows` | function | [226](<../../tests/test_task_quality.py#L226>) |
| `TaskQualityTests.test_quality_decision_is_bounded_and_uses_current_result` | function | [238](<../../tests/test_task_quality.py#L238>) |
| `TaskQualityTests.test_budget_calibration_preserves_reserve_and_last_call` | function | [248](<../../tests/test_task_quality.py#L248>) |
| `TaskQualityTests.test_reviewer_reserves_the_actual_generation_input` | function | [258](<../../tests/test_task_quality.py#L258>) |
| `TaskQualityTests.test_last_review_needs_only_delivery_reserve_after_repair` | function | [270](<../../tests/test_task_quality.py#L270>) |
| `TaskQualityTests.test_last_review_needs_only_delivery_reserve_after_repair.stream` | function | [275](<../../tests/test_task_quality.py#L275>) |
| `TaskQualityTests.test_deterministic_title_failure_keeps_review_for_repaired_document` | function | [282](<../../tests/test_task_quality.py#L282>) |
| `TaskQualityTests.test_contract_error_points_to_evidence_and_preserves_real_quote` | function | [297](<../../tests/test_task_quality.py#L297>) |
| `TaskQualityTests.test_archived_delivery_keeps_factual_errors_and_restores_exact_report` | function | [312](<../../tests/test_task_quality.py#L312>) |
| `TaskQualityTests.test_delivery_schema_matches_title_and_gives_nested_argument_example` | function | [329](<../../tests/test_task_quality.py#L329>) |
| `EvidenceTests` | class | [340](<../../tests/test_task_quality.py#L340>) |
| `EvidenceTests.setUp` | function | [341](<../../tests/test_task_quality.py#L341>) |
| `EvidenceTests.client` | function | [348](<../../tests/test_task_quality.py#L348>) |
| `EvidenceTests.test_wrong_metric_scope_cannot_pass_just_because_verdict_says_supported` | function | [353](<../../tests/test_task_quality.py#L353>) |
| `EvidenceTests.test_missing_scope_check_and_truthy_string_are_not_success` | function | [360](<../../tests/test_task_quality.py#L360>) |
| `EvidenceTests.test_exact_source_reference_and_file_changes_invalidate_review` | function | [366](<../../tests/test_task_quality.py#L366>) |
| `EvidenceTests.test_source_updates_invalidate_cached_review_but_identical_refetch_does_not` | function | [375](<../../tests/test_task_quality.py#L375>) |
| `EvidenceTests.test_all_statements_and_task_coverage_are_required` | function | [383](<../../tests/test_task_quality.py#L383>) |
| `EvidenceTests.test_all_statements_and_task_coverage_are_required.answer` | function | [388](<../../tests/test_task_quality.py#L388>) |
| `EvidenceTests.test_deferred_review_never_counts_as_provider_call` | function | [397](<../../tests/test_task_quality.py#L397>) |
| `EvidenceTests.test_advice_does_not_complete_empirical_tasks_across_subjects` | function | [406](<../../tests/test_task_quality.py#L406>) |
| `EvidenceTests.test_task_partial_is_independent_of_correct_facts` | function | [421](<../../tests/test_task_quality.py#L421>) |
| `EvidenceTests.test_task_partial_is_independent_of_correct_facts.answer` | function | [423](<../../tests/test_task_quality.py#L423>) |
| `EvidenceTests.test_negative_judgments_survive_unknown_descriptive_labels` | function | [434](<../../tests/test_task_quality.py#L434>) |
| `EvidenceTests.test_negative_judgments_survive_unknown_descriptive_labels.answer` | function | [436](<../../tests/test_task_quality.py#L436>) |
| `EvidenceTests.test_protocol_failure_reason_survives_readonly_and_exhausted_checks` | function | [444](<../../tests/test_task_quality.py#L444>) |
| `EvidenceTests.test_explicit_advice_and_hypothesis_can_pass_without_sources` | function | [451](<../../tests/test_task_quality.py#L451>) |
| `EvidenceTests.test_fact_kind_cannot_be_laundered_as_analysis` | function | [459](<../../tests/test_task_quality.py#L459>) |
| `EvidenceTests.test_search_pages_and_challenges_never_become_evidence` | function | [465](<../../tests/test_task_quality.py#L465>) |
| `EvidenceTests.test_verbatim_excerpts_retrieve_late_data_with_bounded_context` | function | [474](<../../tests/test_task_quality.py#L474>) |
| `EvidenceTests.test_markdown_single_line_breaks_do_not_exhaust_paragraph_limit` | function | [489](<../../tests/test_task_quality.py#L489>) |
| `EvidenceTests.test_malformed_office_file_cannot_crash_review` | function | [498](<../../tests/test_task_quality.py#L498>) |

## tests/test_tool_capabilities.py

离线回归测试；170 行；[打开文件](<../../tests/test_tool_capabilities.py#L1>)。

依赖：`intelligence.requirements`, `intelligence.runtime`, `json`, `pathlib`, `personal.context`, `task.attention_focus`, `task.dag`, `task.executor`, `task.planner`, `task.work_memory`, `tempfile`, `threading`, `tools`, `tools.meta_tools`, `tools.task_context`, `tools.task_v4_tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `ToolCapabilitiesTests` | class | [29](<../../tests/test_tool_capabilities.py#L29>) |
| `ToolCapabilitiesTests.setUp` | function | [30](<../../tests/test_tool_capabilities.py#L30>) |
| `ToolCapabilitiesTests.turn` | function | [39](<../../tests/test_tool_capabilities.py#L39>) |
| `ToolCapabilitiesTests.test_engineering_report_keeps_task_tools_and_plan_does_not_require_future_files` | function | [42](<../../tests/test_tool_capabilities.py#L42>) |
| `ToolCapabilitiesTests.test_explicit_tool_survives_compact_document_profile` | function | [52](<../../tests/test_tool_capabilities.py#L52>) |
| `ToolCapabilitiesTests.test_plan_confirmation_reactivates_artifact_checks` | function | [61](<../../tests/test_tool_capabilities.py#L61>) |
| `ToolCapabilitiesTests.test_manifest_matches_filtered_tools_and_finalization_clears_it` | function | [75](<../../tests/test_tool_capabilities.py#L75>) |
| `ToolCapabilitiesTests.test_named_discovery_and_gateway_reach_hidden_resident_tool` | function | [83](<../../tests/test_tool_capabilities.py#L83>) |
| `ToolCapabilitiesTests.test_disabled_tool_cannot_be_discovered_or_executed_through_gateway` | function | [93](<../../tests/test_tool_capabilities.py#L93>) |
| `ToolCapabilitiesTests.test_discovery_is_bounded_but_successful_actions_reset_the_phase` | function | [102](<../../tests/test_tool_capabilities.py#L102>) |
| `ToolCapabilitiesTests.test_schema_is_not_archived_into_partial_json_pages` | function | [122](<../../tests/test_tool_capabilities.py#L122>) |
| `ToolCapabilitiesTests.test_invalid_discovery_arguments_cannot_escape_loop_guard` | function | [128](<../../tests/test_tool_capabilities.py#L128>) |
| `ToolCapabilitiesTests.test_group_index_is_small_and_thread_context_is_cleared` | function | [134](<../../tests/test_tool_capabilities.py#L134>) |
| `ToolCapabilitiesTests.test_graph_matches_parallel_dependencies_in_rendering_and_scheduler` | function | [144](<../../tests/test_tool_capabilities.py#L144>) |
| `ToolCapabilitiesTests.test_invalid_graph_is_rejected_before_creating_task` | function | [158](<../../tests/test_tool_capabilities.py#L158>) |

## tests/test_turn_outcome.py

离线回归测试；56 行；[打开文件](<../../tests/test_turn_outcome.py#L1>)。

依赖：`pathlib`, `personal.turn_outcome`, `tempfile`, `unittest`, `urllib.parse`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `TurnOutcomeTests` | class | [9](<../../tests/test_turn_outcome.py#L9>) |
| `TurnOutcomeTests.test_created_and_modified_files_survive_a_budget_stop_with_child_links` | function | [10](<../../tests/test_turn_outcome.py#L10>) |
| `TurnOutcomeTests.test_failure_reports_no_file_and_keeps_error_across_bookkeeping` | function | [29](<../../tests/test_turn_outcome.py#L29>) |
| `TurnOutcomeTests.test_symlink_targets_and_internal_cache_files_are_not_delivered` | function | [40](<../../tests/test_turn_outcome.py#L40>) |

## tests/test_web_sources.py

离线回归测试；44 行；[打开文件](<../../tests/test_web_sources.py#L1>)。

依赖：`intelligence.search_quality`, `intelligence.web_sources`, `tools`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WebSourceTests` | class | [10](<../../tests/test_web_sources.py#L10>) |
| `WebSourceTests.test_challenge_page_stops_backend_retries_and_search_has_explicit_diagnostic` | function | [11](<../../tests/test_web_sources.py#L11>) |
| `WebSourceTests.test_backends_share_one_time_allowance` | function | [26](<../../tests/test_web_sources.py#L26>) |
| `WebSourceTests.test_same_page_under_new_urls_is_not_new_fetch_progress` | function | [35](<../../tests/test_web_sources.py#L35>) |

## tests/test_workspace_evidence.py

离线回归测试；86 行；[打开文件](<../../tests/test_workspace_evidence.py#L1>)。

依赖：`intelligence.runtime`, `json`, `pathlib`, `tempfile`, `threading`, `unittest`, `unittest.mock`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `WorkspaceEvidenceTests` | class | [12](<../../tests/test_workspace_evidence.py#L12>) |
| `WorkspaceEvidenceTests.setUp` | function | [13](<../../tests/test_workspace_evidence.py#L13>) |
| `WorkspaceEvidenceTests.answer` | function | [28](<../../tests/test_workspace_evidence.py#L28>) |
| `WorkspaceEvidenceTests.test_companion_data_and_execution_evidence_reach_reviewer` | function | [38](<../../tests/test_workspace_evidence.py#L38>) |
| `WorkspaceEvidenceTests.test_changed_or_missing_input_invalidates_review_and_old_execution` | function | [49](<../../tests/test_workspace_evidence.py#L49>) |
| `WorkspaceEvidenceTests.test_local_samples_cannot_certify_external_world_facts` | function | [65](<../../tests/test_workspace_evidence.py#L65>) |
| `WorkspaceEvidenceTests.test_report_and_unlisted_or_outside_files_cannot_become_supporting_sources` | function | [76](<../../tests/test_workspace_evidence.py#L76>) |

## tools/__init__.py

模型可调用工具及路由；3 行；[打开文件](<../../tools/__init__.py#L1>)。

依赖：`registry`。

## tools/ask_user.py

模型可调用工具及路由；172 行；[打开文件](<../../tools/ask_user.py#L1>)。

依赖：`registry`, `server`, `task_context`, `threading`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_next_seq` | function | [30](<../../tools/ask_user.py#L30>) |
| `_pending_for` | function | [37](<../../tools/ask_user.py#L37>) |
| `get_pending_question` | function | [44](<../../tools/ask_user.py#L44>) |
| `submit_answer` | function | [64](<../../tools/ask_user.py#L64>) |
| `ask_user` | function | [104](<../../tools/ask_user.py#L104>) |

## tools/audit_guard.py

模型可调用工具及路由；77 行；[打开文件](<../../tools/audit_guard.py#L1>)。

依赖：`json`, `pathlib`, `re`, `tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `audit_check` | function | [48](<../../tools/audit_guard.py#L48>) |

## tools/bash.py

模型可调用工具及路由；394 行；[打开文件](<../../tools/bash.py#L1>)。

依赖：`collections`, `ctypes`, `file_tools`, `functools`, `os`, `queue`, `re`, `registry`, `signal`, `subprocess`, `sys`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [23](<../../tools/bash.py#L23>) |
| `set_allow_outside` | function | [28](<../../tools/bash.py#L28>) |
| `_get_allow_outside` | function | [34](<../../tools/bash.py#L34>) |
| `set_runtime_context` | function | [40](<../../tools/bash.py#L40>) |
| `_emit` | function | [53](<../../tools/bash.py#L53>) |
| `_check_danger` | function | [97](<../../tools/bash.py#L97>) |
| `_windows_codepages` | function | [112](<../../tools/bash.py#L112>) |
| `_decode_output` | function | [120](<../../tools/bash.py#L120>) |
| `_stream_reader_pipe` | function | [133](<../../tools/bash.py#L133>) |
| `_stream_consumer_thread` | function | [154](<../../tools/bash.py#L154>) |
| `bash` | function | [210](<../../tools/bash.py#L210>) |
| `bash._kill_tree` | function | [259](<../../tools/bash.py#L259>) |

## tools/capabilities.py

模型可调用工具及路由；155 行；[打开文件](<../../tools/capabilities.py#L1>)。

依赖：`intelligence.runtime`, `personal.policy`, `progress`, `public_access`, `re`, `threading`, `tools.execution`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `tool_name` | function | [12](<../../tools/capabilities.py#L12>) |
| `Capabilities` | class | [16](<../../tools/capabilities.py#L16>) |
| `Capabilities.__init__` | function | [17](<../../tools/capabilities.py#L17>) |
| `Capabilities.lookup` | function | [27](<../../tools/capabilities.py#L27>) |
| `Capabilities.executed` | function | [38](<../../tools/capabilities.py#L38>) |
| `begin` | function | [54](<../../tools/capabilities.py#L54>) |
| `current` | function | [66](<../../tools/capabilities.py#L66>) |
| `clear` | function | [70](<../../tools/capabilities.py#L70>) |
| `authorized_definition` | function | [74](<../../tools/capabilities.py#L74>) |
| `lookup_definition` | function | [87](<../../tools/capabilities.py#L87>) |
| `definition` | function | [100](<../../tools/capabilities.py#L100>) |
| `inventory` | function | [104](<../../tools/capabilities.py#L104>) |
| `filter_tools` | function | [128](<../../tools/capabilities.py#L128>) |
| `sync_manifest` | function | [134](<../../tools/capabilities.py#L134>) |

## tools/check_python.py

模型可调用工具及路由；188 行；[打开文件](<../../tools/check_python.py#L1>)。

依赖：`file_tools`, `os`, `re`, `registry`, `shutil`, `subprocess`, `sys`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_parse_traceback` | function | [16](<../../tools/check_python.py#L16>) |
| `check_python` | function | [70](<../../tools/check_python.py#L70>) |
| `run_python` | function | [135](<../../tools/check_python.py#L135>) |

## tools/code_ast.py

模型可调用工具及路由；299 行；[打开文件](<../../tools/code_ast.py#L1>)。

依赖：`ast`, `os`, `re`, `tools.file_tools`, `tools.registry`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_lang` | function | [69](<../../tools/code_ast.py#L69>) |
| `_parse_python_ast` | function | [74](<../../tools/code_ast.py#L74>) |
| `_parse_regex` | function | [114](<../../tools/code_ast.py#L114>) |
| `code_ast_parse` | function | [158](<../../tools/code_ast.py#L158>) |
| `code_find_defs` | function | [224](<../../tools/code_ast.py#L224>) |
| `code_get_symbol` | function | [265](<../../tools/code_ast.py#L265>) |

## tools/crystal_session.py

模型可调用工具及路由；85 行；[打开文件](<../../tools/crystal_session.py#L1>)。

依赖：`threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_session` | function | [23](<../../tools/crystal_session.py#L23>) |
| `get_session` | function | [45](<../../tools/crystal_session.py#L45>) |
| `get_current_slice_id` | function | [68](<../../tools/crystal_session.py#L68>) |
| `get_current_path` | function | [73](<../../tools/crystal_session.py#L73>) |
| `clear_session` | function | [78](<../../tools/crystal_session.py#L78>) |

## tools/delegation_tools.py

模型可调用工具及路由；26 行；[打开文件](<../../tools/delegation_tools.py#L1>)。

依赖：`personal.delegation`, `tools.personal_tools`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `delegate_task` | function | [14](<../../tools/delegation_tools.py#L14>) |

## tools/discover.py

模型可调用工具及路由；13 行；[打开文件](<../../tools/discover.py#L1>)。

依赖：`capabilities`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `list_tools` | function | [11](<../../tools/discover.py#L11>) |

## tools/document_tools.py

模型可调用工具及路由；114 行；[打开文件](<../../tools/document_tools.py#L1>)。

依赖：`docx`, `docx.enum.text`, `docx.oxml.ns`, `docx.shared`, `hashlib`, `intelligence.verification`, `os`, `pathlib`, `re`, `tempfile`, `tools.file_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `retitle_document` | function | [17](<../../tools/document_tools.py#L17>) |
| `write_document` | function | [63](<../../tools/document_tools.py#L63>) |

## tools/domain_book_tools.py

模型可调用工具及路由；495 行；[打开文件](<../../tools/domain_book_tools.py#L1>)。

依赖：`db`, `json`, `memory.knowledge_pages`, `os`, `registry`, `sys`, `task_context`, `time`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_refs` | function | [30](<../../tools/domain_book_tools.py#L30>) |
| `_load_book` | function | [38](<../../tools/domain_book_tools.py#L38>) |
| `_save_book` | function | [54](<../../tools/domain_book_tools.py#L54>) |
| `_active_tid` | function | [92](<../../tools/domain_book_tools.py#L92>) |
| `_get_overlay` | function | [100](<../../tools/domain_book_tools.py#L100>) |
| `_set_overlay` | function | [115](<../../tools/domain_book_tools.py#L115>) |
| `resolve_active_pages` | function | [126](<../../tools/domain_book_tools.py#L126>) |
| `get_active_pages_info` | function | [139](<../../tools/domain_book_tools.py#L139>) |
| `book_list_pages` | function | [159](<../../tools/domain_book_tools.py#L159>) |
| `_fmt_knowledge_refs` | function | [185](<../../tools/domain_book_tools.py#L185>) |
| `book_read_page` | function | [213](<../../tools/domain_book_tools.py#L213>) |
| `book_turn_to` | function | [233](<../../tools/domain_book_tools.py#L233>) |
| `book_search` | function | [276](<../../tools/domain_book_tools.py#L276>) |
| `book_create_page` | function | [318](<../../tools/domain_book_tools.py#L318>) |
| `book_edit_page` | function | [359](<../../tools/domain_book_tools.py#L359>) |
| `book_delete_page` | function | [392](<../../tools/domain_book_tools.py#L392>) |
| `book_link_knowledge` | function | [443](<../../tools/domain_book_tools.py#L443>) |
| `book_unlink_knowledge` | function | [485](<../../tools/domain_book_tools.py#L485>) |

## tools/edit_tool.py

模型可调用工具及路由；586 行；[打开文件](<../../tools/edit_tool.py#L1>)。

依赖：`difflib`, `file_tools`, `os`, `patch`, `re`, `registry`, `threading`, `typing`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `EditOp` | class | [22](<../../tools/edit_tool.py#L22>) |
| `EditOp.__init__` | function | [27](<../../tools/edit_tool.py#L27>) |
| `EditResult` | class | [48](<../../tools/edit_tool.py#L48>) |
| `EditResult.__init__` | function | [53](<../../tools/edit_tool.py#L53>) |
| `_normalize_line` | function | [66](<../../tools/edit_tool.py#L66>) |
| `_normalize_for_fuzzy` | function | [71](<../../tools/edit_tool.py#L71>) |
| `_strip_comments` | function | [78](<../../tools/edit_tool.py#L78>) |
| `_compute_similarity` | function | [91](<../../tools/edit_tool.py#L91>) |
| `_generate_diff` | function | [96](<../../tools/edit_tool.py#L96>) |
| `EditEngine` | class | [108](<../../tools/edit_tool.py#L108>) |
| `EditEngine.__init__` | function | [115](<../../tools/edit_tool.py#L115>) |
| `EditEngine._read_lines` | function | [121](<../../tools/edit_tool.py#L121>) |
| `EditEngine.apply` | function | [131](<../../tools/edit_tool.py#L131>) |
| `EditEngine._apply_one` | function | [172](<../../tools/edit_tool.py#L172>) |
| `EditEngine._apply_lines` | function | [184](<../../tools/edit_tool.py#L184>) |
| `EditEngine._apply_regex` | function | [239](<../../tools/edit_tool.py#L239>) |
| `EditEngine._apply_fuzzy` | function | [252](<../../tools/edit_tool.py#L252>) |
| `EditEngine._apply_patch` | function | [256](<../../tools/edit_tool.py#L256>) |
| `EditEngine._find_and_replace` | function | [267](<../../tools/edit_tool.py#L267>) |
| `EditEngine._fuzzy_search` | function | [293](<../../tools/edit_tool.py#L293>) |
| `EditEngine._whitespace_agnostic_search` | function | [330](<../../tools/edit_tool.py#L330>) |
| `EditEngine._range_search` | function | [346](<../../tools/edit_tool.py#L346>) |
| `EditEngine._full_content_search` | function | [361](<../../tools/edit_tool.py#L361>) |
| `EditEngine._do_replace` | function | [385](<../../tools/edit_tool.py#L385>) |
| `EditEngine._apply_unified_diff` | function | [396](<../../tools/edit_tool.py#L396>) |
| `EditEngine.write_result` | function | [408](<../../tools/edit_tool.py#L408>) |
| `edit_file` | function | [480](<../../tools/edit_tool.py#L480>) |
| `edit_preview` | function | [544](<../../tools/edit_tool.py#L544>) |

## tools/execution.py

模型可调用工具及路由；89 行；[打开文件](<../../tools/execution.py#L1>)。

依赖：`json`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `InvocationError` | class | [5](<../../tools/execution.py#L5>) |
| `InvocationError.__init__` | function | [6](<../../tools/execution.py#L6>) |
| `InvocationError.result` | function | [10](<../../tools/execution.py#L10>) |
| `resolve_call` | function | [14](<../../tools/execution.py#L14>) |
| `result_value` | function | [43](<../../tools/execution.py#L43>) |
| `result_failed` | function | [47](<../../tools/execution.py#L47>) |
| `planning_block` | function | [77](<../../tools/execution.py#L77>) |
| `planning_allowed` | function | [83](<../../tools/execution.py#L83>) |

## tools/file_search.py

模型可调用工具及路由；116 行；[打开文件](<../../tools/file_search.py#L1>)。

依赖：`file_search`, `file_search.adapters`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_engine` | function | [19](<../../tools/file_search.py#L19>) |
| `file_search` | function | [74](<../../tools/file_search.py#L74>) |

## tools/file_tools.py

模型可调用工具及路由；682 行；[打开文件](<../../tools/file_tools.py#L1>)。

依赖：`db`, `glob`, `hashlib`, `json`, `memory.file_crystal_store`, `os`, `public_access`, `re`, `registry`, `sqlite3`, `sys`, `task_context`, `threading`, `time`, `tools.crystal_session`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [13](<../../tools/file_tools.py#L13>) |
| `set_allow_outside` | function | [18](<../../tools/file_tools.py#L18>) |
| `_get_allow_outside` | function | [24](<../../tools/file_tools.py#L24>) |
| `_is_within_dir` | function | [28](<../../tools/file_tools.py#L28>) |
| `_safe_path` | function | [34](<../../tools/file_tools.py#L34>) |
| `_record_file_edit` | function | [50](<../../tools/file_tools.py#L50>) |
| `_boundary_error` | function | [93](<../../tools/file_tools.py#L93>) |
| `_check_boundary` | function | [116](<../../tools/file_tools.py#L116>) |
| `read_file` | function | [174](<../../tools/file_tools.py#L174>) |
| `_try_memory_view` | function | [224](<../../tools/file_tools.py#L224>) |
| `_format_memory_view` | function | [266](<../../tools/file_tools.py#L266>) |
| `_read_slice` | function | [314](<../../tools/file_tools.py#L314>) |
| `_async_build_slices` | function | [338](<../../tools/file_tools.py#L338>) |
| `_async_build_slices._build` | function | [342](<../../tools/file_tools.py#L342>) |
| `_try_set_session_for_path` | function | [353](<../../tools/file_tools.py#L353>) |
| `write_file` | function | [402](<../../tools/file_tools.py#L402>) |
| `_collect_scan_files` | function | [475](<../../tools/file_tools.py#L475>) |
| `grep` | function | [524](<../../tools/file_tools.py#L524>) |
| `file_history` | function | [606](<../../tools/file_tools.py#L606>) |
| `file_restore` | function | [652](<../../tools/file_tools.py#L652>) |

## tools/focus_tools.py

模型可调用工具及路由；92 行；[打开文件](<../../tools/focus_tools.py#L1>)。

依赖：`context_focus`, `db`, `json`, `registry`, `task_context`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_focus_level` | function | [53](<../../tools/focus_tools.py#L53>) |

## tools/image_gen_tool.py

模型可调用工具及路由；49 行；[打开文件](<../../tools/image_gen_tool.py#L1>)。

依赖：`image_gen`, `os`, `registry`, `sys`, `threading`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_workspace` | function | [11](<../../tools/image_gen_tool.py#L11>) |
| `generate_image` | function | [40](<../../tools/image_gen_tool.py#L40>) |

## tools/important_matters.py

模型可调用工具及路由；177 行；[打开文件](<../../tools/important_matters.py#L1>)。

依赖：`db`, `json`, `personal.store`, `time`, `tools.mission_overlay`, `tools.registry`, `tools.task_context`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_matters` | function | [26](<../../tools/important_matters.py#L26>) |
| `set_matters` | function | [31](<../../tools/important_matters.py#L31>) |
| `_tone_key` | function | [36](<../../tools/important_matters.py#L36>) |
| `get_tone` | function | [46](<../../tools/important_matters.py#L46>) |
| `set_tone` | function | [59](<../../tools/important_matters.py#L59>) |
| `important_matters_add` | function | [86](<../../tools/important_matters.py#L86>) |
| `important_matters_update` | function | [104](<../../tools/important_matters.py#L104>) |
| `important_matters_remove` | function | [121](<../../tools/important_matters.py#L121>) |
| `important_matters_list` | function | [130](<../../tools/important_matters.py#L130>) |
| `interaction_tone_update` | function | [167](<../../tools/important_matters.py#L167>) |

## tools/intelligence_tools.py

模型可调用工具及路由；65 行；[打开文件](<../../tools/intelligence_tools.py#L1>)。

依赖：`intelligence.contracts`, `intelligence.delivery_feedback`, `intelligence.runtime`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `turn` | function | [6](<../../tools/intelligence_tools.py#L6>) |
| `delivery_check` | function | [36](<../../tools/intelligence_tools.py#L36>) |
| `experience_note` | function | [61](<../../tools/intelligence_tools.py#L61>) |

## tools/matters_event_store.py

模型可调用工具及路由；228 行；[打开文件](<../../tools/matters_event_store.py#L1>)。

依赖：`db`, `json`, `threading`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_now` | function | [30](<../../tools/matters_event_store.py#L30>) |
| `_next_seq` | function | [34](<../../tools/matters_event_store.py#L34>) |
| `_load_snapshot` | function | [39](<../../tools/matters_event_store.py#L39>) |
| `_save_snapshot` | function | [47](<../../tools/matters_event_store.py#L47>) |
| `_load_events` | function | [51](<../../tools/matters_event_store.py#L51>) |
| `_save_events` | function | [60](<../../tools/matters_event_store.py#L60>) |
| `append_event` | function | [64](<../../tools/matters_event_store.py#L64>) |
| `get_parent_seq` | function | [86](<../../tools/matters_event_store.py#L86>) |
| `_replay` | function | [109](<../../tools/matters_event_store.py#L109>) |
| `_migrate_legacy_if_needed` | function | [149](<../../tools/matters_event_store.py#L149>) |
| `project` | function | [186](<../../tools/matters_event_store.py#L186>) |
| `history_of` | function | [213](<../../tools/matters_event_store.py#L213>) |

## tools/memory_tools.py

模型可调用工具及路由；1804 行；[打开文件](<../../tools/memory_tools.py#L1>)。

依赖：`datetime`, `db`, `json`, `memory.cmn_retriever`, `memory.file_crystal_store`, `memory.fragment_store`, `memory.msg_vectors`, `memory.reflection_loop`, `os`, `personal.policy`, `re`, `registry`, `server`, `skills_scanner`, `sys`, `task_context`, `time`, `tools.crystal_session`, `traceback`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_memory` | function | [13](<../../tools/memory_tools.py#L13>) |
| `remember` | function | [55](<../../tools/memory_tools.py#L55>) |
| `remember_knowledge` | function | [119](<../../tools/memory_tools.py#L119>) |
| `edit_memory` | function | [189](<../../tools/memory_tools.py#L189>) |
| `forget` | function | [221](<../../tools/memory_tools.py#L221>) |
| `reinforce` | function | [246](<../../tools/memory_tools.py#L246>) |
| `trace_memory` | function | [275](<../../tools/memory_tools.py#L275>) |
| `build_self_narrative` | function | [333](<../../tools/memory_tools.py#L333>) |
| `recall_by_topic` | function | [371](<../../tools/memory_tools.py#L371>) |
| `expand_compressed` | function | [425](<../../tools/memory_tools.py#L425>) |
| `_expand_by_anchor` | function | [459](<../../tools/memory_tools.py#L459>) |
| `_expand_by_node` | function | [479](<../../tools/memory_tools.py#L479>) |
| `fold_message` | function | [545](<../../tools/memory_tools.py#L545>) |
| `_ensure_ct_table` | function | [654](<../../tools/memory_tools.py#L654>) |
| `_get_compressions_in_range` | function | [676](<../../tools/memory_tools.py#L676>) |
| `_detect_range_conflict` | function | [690](<../../tools/memory_tools.py#L690>) |
| `_count_items_in_range` | function | [736](<../../tools/memory_tools.py#L736>) |
| `_create_compression_node` | function | [792](<../../tools/memory_tools.py#L792>) |
| `_update_child_parents` | function | [817](<../../tools/memory_tools.py#L817>) |
| `_build_tree_nav_text` | function | [830](<../../tools/memory_tools.py#L830>) |
| `_get_topic_tree_summary` | function | [867](<../../tools/memory_tools.py#L867>) |
| `compress_context` | function | [922](<../../tools/memory_tools.py#L922>) |
| `compress_context._fmt_ts` | function | [1102](<../../tools/memory_tools.py#L1102>) |
| `_fold_range_msgs` | function | [1232](<../../tools/memory_tools.py#L1232>) |
| `_generate_compress_summary` | function | [1301](<../../tools/memory_tools.py#L1301>) |
| `_fallback_summary` | function | [1386](<../../tools/memory_tools.py#L1386>) |
| `list_skill_templates` | function | [1412](<../../tools/memory_tools.py#L1412>) |
| `create_skill` | function | [1462](<../../tools/memory_tools.py#L1462>) |
| `reflection_loop` | function | [1503](<../../tools/memory_tools.py#L1503>) |
| `check_memory_gaps` | function | [1568](<../../tools/memory_tools.py#L1568>) |
| `crystal_recall` | function | [1608](<../../tools/memory_tools.py#L1608>) |
| `_format_message_hit` | function | [1753](<../../tools/memory_tools.py#L1753>) |
| `_format_crystal_mark` | function | [1777](<../../tools/memory_tools.py#L1777>) |
| `_format_crystal_text` | function | [1796](<../../tools/memory_tools.py#L1796>) |

## tools/meta_tools.py

模型可调用工具及路由；110 行；[打开文件](<../../tools/meta_tools.py#L1>)。

依赖：`capabilities`, `registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `discover_tools` | function | [33](<../../tools/meta_tools.py#L33>) |
| `execute_advanced_tool` | function | [108](<../../tools/meta_tools.py#L108>) |

## tools/mindmap_tools.py

模型可调用工具及路由；985 行；[打开文件](<../../tools/mindmap_tools.py#L1>)。

依赖：`datetime`, `db`, `json`, `os`, `registry`, `sys`, `task.dag`, `task_context`, `time`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_mm_history_db` | function | [38](<../../tools/mindmap_tools.py#L38>) |
| `_mm_history_ensure_schema` | function | [43](<../../tools/mindmap_tools.py#L43>) |
| `_mm_compute_diff` | function | [68](<../../tools/mindmap_tools.py#L68>) |
| `_mm_history_get_current_seq` | function | [100](<../../tools/mindmap_tools.py#L100>) |
| `_mm_history_set_current_seq` | function | [111](<../../tools/mindmap_tools.py#L111>) |
| `_mm_history_record` | function | [121](<../../tools/mindmap_tools.py#L121>) |
| `_mm_history_get_snapshot` | function | [156](<../../tools/mindmap_tools.py#L156>) |
| `_mm_history_list` | function | [171](<../../tools/mindmap_tools.py#L171>) |
| `_mm_history_goto` | function | [200](<../../tools/mindmap_tools.py#L200>) |
| `_save_mindmap_raw` | function | [246](<../../tools/mindmap_tools.py#L246>) |
| `_get_active_topic_id` | function | [258](<../../tools/mindmap_tools.py#L258>) |
| `_mm_path` | function | [267](<../../tools/mindmap_tools.py#L267>) |
| `_load_mindmap` | function | [272](<../../tools/mindmap_tools.py#L272>) |
| `_save_mindmap` | function | [298](<../../tools/mindmap_tools.py#L298>) |
| `_new_id` | function | [309](<../../tools/mindmap_tools.py#L309>) |
| `_node_summary` | function | [313](<../../tools/mindmap_tools.py#L313>) |
| `_find_free_slot` | function | [328](<../../tools/mindmap_tools.py#L328>) |
| `get_mindmap` | function | [375](<../../tools/mindmap_tools.py#L375>) |
| `add_mindmap_node` | function | [461](<../../tools/mindmap_tools.py#L461>) |
| `update_mindmap_node` | function | [555](<../../tools/mindmap_tools.py#L555>) |
| `add_mindmap_edge` | function | [606](<../../tools/mindmap_tools.py#L606>) |
| `remove_mindmap_node` | function | [660](<../../tools/mindmap_tools.py#L660>) |
| `remove_mindmap_edge` | function | [710](<../../tools/mindmap_tools.py#L710>) |
| `update_mindmap_edge` | function | [776](<../../tools/mindmap_tools.py#L776>) |
| `link_mindmap_to_dag` | function | [842](<../../tools/mindmap_tools.py#L842>) |
| `mindmap_history` | function | [899](<../../tools/mindmap_tools.py#L899>) |
| `mindmap_undo` | function | [930](<../../tools/mindmap_tools.py#L930>) |
| `mindmap_redo` | function | [966](<../../tools/mindmap_tools.py#L966>) |

## tools/mission_overlay.py

模型可调用工具及路由；534 行；[打开文件](<../../tools/mission_overlay.py#L1>)。

依赖：`db`, `json`, `memory.fragment_store`, `memory.relation_store`, `os`, `sys`, `threading`, `time`, `tools`, `tools.task_context`, `traceback`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_now` | function | [36](<../../tools/mission_overlay.py#L36>) |
| `_norm_content` | function | [40](<../../tools/mission_overlay.py#L40>) |
| `_new_id` | function | [44](<../../tools/mission_overlay.py#L44>) |
| `read_matters_raw` | function | [50](<../../tools/mission_overlay.py#L50>) |
| `_reconcile` | function | [68](<../../tools/mission_overlay.py#L68>) |
| `write_matters_raw` | function | [102](<../../tools/mission_overlay.py#L102>) |
| `read_task_raw` | function | [107](<../../tools/mission_overlay.py#L107>) |
| `write_task_raw` | function | [126](<../../tools/mission_overlay.py#L126>) |
| `get_active_tid` | function | [131](<../../tools/mission_overlay.py#L131>) |
| `set_suspended` | function | [141](<../../tools/mission_overlay.py#L141>) |
| `is_suspended` | function | [149](<../../tools/mission_overlay.py#L149>) |
| `combined_entries` | function | [160](<../../tools/mission_overlay.py#L160>) |
| `get_matters` | function | [183](<../../tools/mission_overlay.py#L183>) |
| `get_global_contents` | function | [188](<../../tools/mission_overlay.py#L188>) |
| `set_matters` | function | [193](<../../tools/mission_overlay.py#L193>) |
| `_record_lineage` | function | [219](<../../tools/mission_overlay.py#L219>) |
| `add_pending` | function | [249](<../../tools/mission_overlay.py#L249>) |
| `get_pending` | function | [289](<../../tools/mission_overlay.py#L289>) |
| `_save_pending` | function | [302](<../../tools/mission_overlay.py#L302>) |
| `clear_pending` | function | [310](<../../tools/mission_overlay.py#L310>) |
| `merge_pending_on_finish` | function | [318](<../../tools/mission_overlay.py#L318>) |
| `merge_pending_on_finish._fmt_reason` | function | [328](<../../tools/mission_overlay.py#L328>) |
| `merge_orphans_on_startup` | function | [374](<../../tools/mission_overlay.py#L374>) |
| `add_matter` | function | [406](<../../tools/mission_overlay.py#L406>) |
| `_resolve_target` | function | [446](<../../tools/mission_overlay.py#L446>) |
| `update_matter` | function | [462](<../../tools/mission_overlay.py#L462>) |
| `remove_matter` | function | [506](<../../tools/mission_overlay.py#L506>) |

## tools/order_memory_core.py

模型可调用工具及路由；222 行；[打开文件](<../../tools/order_memory_core.py#L1>)。

依赖：`contextlib`, `hashlib`, `json`, `numpy`, `os`, `sqlite3`, `threading`, `time`, `unicodedata`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `canonical_id` | function | [43](<../../tools/order_memory_core.py#L43>) |
| `item_vector` | function | [50](<../../tools/order_memory_core.py#L50>) |
| `OrderMemory` | class | [60](<../../tools/order_memory_core.py#L60>) |
| `OrderMemory.__init__` | function | [63](<../../tools/order_memory_core.py#L63>) |
| `OrderMemory._conn` | function | [82](<../../tools/order_memory_core.py#L82>) |
| `OrderMemory._init_db` | function | [93](<../../tools/order_memory_core.py#L93>) |
| `OrderMemory._load` | function | [103](<../../tools/order_memory_core.py#L103>) |
| `OrderMemory.save` | function | [113](<../../tools/order_memory_core.py#L113>) |
| `OrderMemory.predict_ok` | function | [124](<../../tools/order_memory_core.py#L124>) |
| `OrderMemory.observe` | function | [130](<../../tools/order_memory_core.py#L130>) |
| `OrderMemory._observe` | function | [137](<../../tools/order_memory_core.py#L137>) |
| `OrderMemory.rank` | function | [161](<../../tools/order_memory_core.py#L161>) |
| `OrderMemory.compare` | function | [164](<../../tools/order_memory_core.py#L164>) |
| `OrderMemory._graph` | function | [184](<../../tools/order_memory_core.py#L184>) |
| `OrderMemory._reachable` | function | [193](<../../tools/order_memory_core.py#L193>) |
| `OrderMemory.weight_norm` | function | [204](<../../tools/order_memory_core.py#L204>) |
| `OrderMemory.event_stats` | function | [207](<../../tools/order_memory_core.py#L207>) |
| `get_om` | function | [214](<../../tools/order_memory_core.py#L214>) |

## tools/order_memory_tools.py

模型可调用工具及路由；99 行；[打开文件](<../../tools/order_memory_tools.py#L1>)。

依赖：`os`, `sys`, `tools.order_memory_core`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `om_observe` | function | [41](<../../tools/order_memory_tools.py#L41>) |
| `om_compare` | function | [68](<../../tools/order_memory_tools.py#L68>) |
| `om_stats` | function | [88](<../../tools/order_memory_tools.py#L88>) |

## tools/personal_tools.py

模型可调用工具及路由；74 行；[打开文件](<../../tools/personal_tools.py#L1>)。

依赖：`personal.context`, `personal.memory_decisions`, `personal.store`, `tools.registry`, `tools.task_context`, `unicodedata`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `require_topic` | function | [8](<../../tools/personal_tools.py#L8>) |
| `personal_memory` | function | [23](<../../tools/personal_tools.py#L23>) |
| `project_state` | function | [53](<../../tools/personal_tools.py#L53>) |
| `restore_tool_result` | function | [73](<../../tools/personal_tools.py#L73>) |

## tools/perspective.py

模型可调用工具及路由；150 行；[打开文件](<../../tools/perspective.py#L1>)。

依赖：`db`, `os`, `sys`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `get_perspective` | function | [96](<../../tools/perspective.py#L96>) |
| `set_perspective_mode` | function | [107](<../../tools/perspective.py#L107>) |
| `vocab` | function | [118](<../../tools/perspective.py#L118>) |
| `set_perspective_tool` | function | [124](<../../tools/perspective.py#L124>) |
| `get_perspective_tool` | function | [147](<../../tools/perspective.py#L147>) |

## tools/progress.py

模型可调用工具及路由；69 行；[打开文件](<../../tools/progress.py#L1>)。

依赖：`execution`, `hashlib`, `json`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `stable` | function | [17](<../../tools/progress.py#L17>) |
| `digest` | function | [25](<../../tools/progress.py#L25>) |
| `Progress` | class | [29](<../../tools/progress.py#L29>) |
| `Progress.__init__` | function | [30](<../../tools/progress.py#L30>) |
| `Progress.observe` | function | [36](<../../tools/progress.py#L36>) |

## tools/registry.py

模型可调用工具及路由；432 行；[打开文件](<../../tools/registry.py#L1>)。

依赖：`capabilities`, `execution`, `intelligence.runtime`, `json`, `mcp_client`, `personal.policy`, `public_access`, `traceback`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `register_tool` | function | [13](<../../tools/registry.py#L13>) |
| `register_tool.decorator` | function | [22](<../../tools/registry.py#L22>) |
| `get_tool_defs` | function | [39](<../../tools/registry.py#L39>) |
| `get_always_on_tool_defs` | function | [235](<../../tools/registry.py#L235>) |
| `get_folded_tool_names` | function | [245](<../../tools/registry.py#L245>) |
| `get_tool_def_by_name` | function | [253](<../../tools/registry.py#L253>) |
| `get_folded_group_defs` | function | [260](<../../tools/registry.py#L260>) |
| `_arg_mismatch_hint` | function | [277](<../../tools/registry.py#L277>) |
| `execute_tool` | function | [302](<../../tools/registry.py#L302>) |
| `_checked_execute` | function | [326](<../../tools/registry.py#L326>) |
| `execute_tool_loop` | function | [383](<../../tools/registry.py#L383>) |

## tools/research_tools.py

模型可调用工具及路由；75 行；[打开文件](<../../tools/research_tools.py#L1>)。

依赖：`intelligence.runtime`, `personal.store`, `research.engine`, `tools.personal_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `search_sources` | function | [10](<../../tools/research_tools.py#L10>) |
| `read_source_evidence` | function | [18](<../../tools/research_tools.py#L18>) |
| `read_evidence` | function | [26](<../../tools/research_tools.py#L26>) |
| `research_task` | function | [52](<../../tools/research_tools.py#L52>) |

## tools/rules_engine_tools.py

模型可调用工具及路由；176 行；[打开文件](<../../tools/rules_engine_tools.py#L1>)。

依赖：`ast`, `json`, `os`, `sys`, `threading`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_load` | function | [25](<../../tools/rules_engine_tools.py#L25>) |
| `_save` | function | [33](<../../tools/rules_engine_tools.py#L33>) |
| `_validate_condition` | function | [41](<../../tools/rules_engine_tools.py#L41>) |
| `rule_list` | function | [57](<../../tools/rules_engine_tools.py#L57>) |
| `rule_add` | function | [91](<../../tools/rules_engine_tools.py#L91>) |
| `rule_update` | function | [127](<../../tools/rules_engine_tools.py#L127>) |
| `rule_delete` | function | [166](<../../tools/rules_engine_tools.py#L166>) |

## tools/search_providers.py

模型可调用工具及路由；71 行；[打开文件](<../../tools/search_providers.py#L1>)。

依赖：`hashlib`, `json`, `os`, `pathlib`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `configuration` | function | [11](<../../tools/search_providers.py#L11>) |
| `identity` | function | [33](<../../tools/search_providers.py#L33>) |
| `search` | function | [37](<../../tools/search_providers.py#L37>) |

## tools/spawn_agent.py

模型可调用工具及路由；228 行；[打开文件](<../../tools/spawn_agent.py#L1>)。

依赖：`db`, `json`, `os`, `re`, `registry`, `sys`, `time`, `tools.registry`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_is_bash_read_only` | function | [47](<../../tools/spawn_agent.py#L47>) |
| `_check_path_in_workspace` | function | [59](<../../tools/spawn_agent.py#L59>) |
| `_extract_path_from_args` | function | [71](<../../tools/spawn_agent.py#L71>) |
| `spawn_agent` | function | [114](<../../tools/spawn_agent.py#L114>) |

## tools/task_context.py

模型可调用工具及路由；106 行；[打开文件](<../../tools/task_context.py#L1>)。

依赖：`db`, `loop_detector`, `threading`, `tools.capabilities`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `set_current_topic` | function | [32](<../../tools/task_context.py#L32>) |
| `get_current_topic` | function | [39](<../../tools/task_context.py#L39>) |
| `clear_current_topic` | function | [58](<../../tools/task_context.py#L58>) |
| `set_current_user_text` | function | [72](<../../tools/task_context.py#L72>) |
| `get_current_user_text` | function | [77](<../../tools/task_context.py#L77>) |
| `set_request_id` | function | [81](<../../tools/task_context.py#L81>) |
| `get_request_id` | function | [85](<../../tools/task_context.py#L85>) |
| `set_memory_sources` | function | [89](<../../tools/task_context.py#L89>) |
| `get_memory_sources` | function | [94](<../../tools/task_context.py#L94>) |
| `clear_if_matches` | function | [98](<../../tools/task_context.py#L98>) |
| `has_explicit_context` | function | [104](<../../tools/task_context.py#L104>) |

## tools/task_tools.py

模型可调用工具及路由；657 行；[打开文件](<../../tools/task_tools.py#L1>)。

依赖：`db`, `file_tools`, `memory.fragment_store`, `os`, `personal.store`, `registry`, `shutil`, `sys`, `task_context`, `time`, `tools.task_context`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `current_topic` | function | [16](<../../tools/task_tools.py#L16>) |
| `name_task` | function | [43](<../../tools/task_tools.py#L43>) |
| `list_topics` | function | [69](<../../tools/task_tools.py#L69>) |
| `rename_topic` | function | [127](<../../tools/task_tools.py#L127>) |
| `read_history_before` | function | [154](<../../tools/task_tools.py#L154>) |
| `get_workspace` | function | [192](<../../tools/task_tools.py#L192>) |
| `read_topic_messages` | function | [242](<../../tools/task_tools.py#L242>) |
| `get_first_message` | function | [327](<../../tools/task_tools.py#L327>) |
| `get_topic_tree` | function | [359](<../../tools/task_tools.py#L359>) |
| `get_topic_tree.render_node` | function | [390](<../../tools/task_tools.py#L390>) |
| `continue_task` | function | [414](<../../tools/task_tools.py#L414>) |
| `find_empty_tasks` | function | [437](<../../tools/task_tools.py#L437>) |
| `delete_task` | function | [539](<../../tools/task_tools.py#L539>) |

## tools/task_v4_tools.py

模型可调用工具及路由；1062 行；[打开文件](<../../tools/task_v4_tools.py#L1>)。

依赖：`json`, `memory.fragment_store`, `os`, `registry`, `research.legacy`, `sys`, `task.attention_focus`, `task.dag`, `task.executor`, `task.planner`, `task.reflection`, `task.thought_chain`, `task.work_memory`, `task_context`, `time`, `tools.mission_overlay`, `uuid`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_get_memory_store` | function | [26](<../../tools/task_v4_tools.py#L26>) |
| `_get_active_topic_id` | function | [34](<../../tools/task_v4_tools.py#L34>) |
| `_save_dag_if_bound` | function | [42](<../../tools/task_v4_tools.py#L42>) |
| `create_task` | function | [72](<../../tools/task_v4_tools.py#L72>) |
| `get_task_dag` | function | [176](<../../tools/task_v4_tools.py#L176>) |
| `start_node` | function | [234](<../../tools/task_v4_tools.py#L234>) |
| `complete_node` | function | [292](<../../tools/task_v4_tools.py#L292>) |
| `finish_task` | function | [383](<../../tools/task_v4_tools.py#L383>) |
| `ask_question` | function | [458](<../../tools/task_v4_tools.py#L458>) |
| `report_blocker` | function | [496](<../../tools/task_v4_tools.py#L496>) |
| `dynamic_split` | function | [534](<../../tools/task_v4_tools.py#L534>) |
| `insert_dag_node` | function | [588](<../../tools/task_v4_tools.py#L588>) |
| `remove_dag_node` | function | [622](<../../tools/task_v4_tools.py#L622>) |
| `update_node_deps` | function | [656](<../../tools/task_v4_tools.py#L656>) |
| `get_execution_trace` | function | [684](<../../tools/task_v4_tools.py#L684>) |
| `rework_subtree` | function | [716](<../../tools/task_v4_tools.py#L716>) |
| `save_task_template` | function | [764](<../../tools/task_v4_tools.py#L764>) |
| `load_task_template` | function | [812](<../../tools/task_v4_tools.py#L812>) |
| `load_task_template._rebuild` | function | [857](<../../tools/task_v4_tools.py#L857>) |
| `run_task` | function | [904](<../../tools/task_v4_tools.py#L904>) |
| `append_thought_step` | function | [998](<../../tools/task_v4_tools.py#L998>) |
| `get_thought_chain` | function | [1039](<../../tools/task_v4_tools.py#L1039>) |

## tools/template_engine.py

模型可调用工具及路由；317 行；[打开文件](<../../tools/template_engine.py#L1>)。

依赖：`datetime`, `json`, `os`, `re`, `tools.file_tools`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_discover_file_templates` | function | [89](<../../tools/template_engine.py#L89>) |
| `_get_all_templates` | function | [103](<../../tools/template_engine.py#L103>) |
| `_render_template` | function | [110](<../../tools/template_engine.py#L110>) |
| `_render_template._render_for` | function | [115](<../../tools/template_engine.py#L115>) |
| `_render_template._replace_var` | function | [159](<../../tools/template_engine.py#L159>) |
| `list_templates` | function | [179](<../../tools/template_engine.py#L179>) |
| `create_from_template` | function | [232](<../../tools/template_engine.py#L232>) |
| `preview_template` | function | [296](<../../tools/template_engine.py#L296>) |

## tools/tool_router.py

模型可调用工具及路由；181 行；[打开文件](<../../tools/tool_router.py#L1>)。

依赖：`importlib`, `json`, `memory.embedder`, `memory.vec_index`, `os`, `sys`, `threading`, `tools.registry`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_candidate_tools` | function | [40](<../../tools/tool_router.py#L40>) |
| `build_index` | function | [52](<../../tools/tool_router.py#L52>) |
| `_tools_get` | function | [96](<../../tools/tool_router.py#L96>) |
| `retrieve` | function | [105](<../../tools/tool_router.py#L105>) |
| `invalidate` | function | [142](<../../tools/tool_router.py#L142>) |
| `index_stats` | function | [150](<../../tools/tool_router.py#L150>) |

## tools/web_fetch.py

模型可调用工具及路由；141 行；[打开文件](<../../tools/web_fetch.py#L1>)。

依赖：`html`, `httpx`, `intelligence.web_sources`, `re`, `registry`, `requests`, `scrapling.fetchers`, `time`, `urllib.error`, `urllib.parse`, `urllib.request`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_try_urllib` | function | [17](<../../tools/web_fetch.py#L17>) |
| `_try_requests` | function | [39](<../../tools/web_fetch.py#L39>) |
| `_try_httpx` | function | [51](<../../tools/web_fetch.py#L51>) |
| `_try_scrapling` | function | [64](<../../tools/web_fetch.py#L64>) |
| `_html_to_text` | function | [83](<../../tools/web_fetch.py#L83>) |
| `web_fetch` | function | [105](<../../tools/web_fetch.py#L105>) |

## tools/web_search.py

模型可调用工具及路由；347 行；[打开文件](<../../tools/web_search.py#L1>)。

依赖：`base64`, `concurrent.futures`, `copy`, `intelligence.search_quality`, `intelligence.web_sources`, `json`, `re`, `registry`, `threading`, `time`, `urllib.parse`, `urllib.request`, `xml.etree.ElementTree`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_fetch` | function | [27](<../../tools/web_search.py#L27>) |
| `_clean_text` | function | [41](<../../tools/web_search.py#L41>) |
| `_is_bing_cdn` | function | [44](<../../tools/web_search.py#L44>) |
| `_destination` | function | [49](<../../tools/web_search.py#L49>) |
| `_extract_bing` | function | [65](<../../tools/web_search.py#L65>) |
| `_extract_ddg` | function | [91](<../../tools/web_search.py#L91>) |
| `_extract_ddg_lite` | function | [103](<../../tools/web_search.py#L103>) |
| `_extract_generic` | function | [115](<../../tools/web_search.py#L115>) |
| `_url_bing` | function | [132](<../../tools/web_search.py#L132>) |
| `_url_ddg` | function | [135](<../../tools/web_search.py#L135>) |
| `_url_ddg_lite` | function | [138](<../../tools/web_search.py#L138>) |
| `_extract_rss` | function | [142](<../../tools/web_search.py#L142>) |
| `_extract_sogou` | function | [154](<../../tools/web_search.py#L154>) |
| `_search_one` | function | [189](<../../tools/web_search.py#L189>) |
| `_cooldown` | function | [216](<../../tools/web_search.py#L216>) |
| `_cache_key` | function | [226](<../../tools/web_search.py#L226>) |
| `_cache_get` | function | [229](<../../tools/web_search.py#L229>) |
| `_cache_put` | function | [239](<../../tools/web_search.py#L239>) |
| `_run_single_flight` | function | [245](<../../tools/web_search.py#L245>) |
| `_snap_results` | function | [277](<../../tools/web_search.py#L277>) |
| `web_search` | function | [296](<../../tools/web_search.py#L296>) |
| `web_search._run` | function | [314](<../../tools/web_search.py#L314>) |

## version_manager.py

启动、HTTP、模型和外围基础设施；235 行；[打开文件](<../../version_manager.py#L1>)。

依赖：`hashlib`, `json`, `os`, `shutil`, `sys`, `time`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_ensure_versions_dir` | function | [35](<../../version_manager.py#L35>) |
| `_hash_file` | function | [41](<../../version_manager.py#L41>) |
| `_load_manifest` | function | [55](<../../version_manager.py#L55>) |
| `_save_manifest` | function | [66](<../../version_manager.py#L66>) |
| `compute_state_hash` | function | [76](<../../version_manager.py#L76>) |
| `has_changes` | function | [90](<../../version_manager.py#L90>) |
| `archive` | function | [98](<../../version_manager.py#L98>) |
| `list_archives` | function | [154](<../../version_manager.py#L154>) |
| `rollback` | function | [188](<../../version_manager.py#L188>) |
| `get_current_info` | function | [225](<../../version_manager.py#L225>) |

## web_search.py

启动、HTTP、模型和外围基础设施；153 行；[打开文件](<../../web_search.py#L1>)。

依赖：`datetime`, `html`, `httpx`, `re`, `sys`, `urllib.parse`, `xml.etree.ElementTree`。

| 符号 | 类型 | 源码 |
|---|---|---|
| `_clean` | function | [28](<../../web_search.py#L28>) |
| `_parse_bing_rss` | function | [34](<../../web_search.py#L34>) |
| `_parse_sogou` | function | [59](<../../web_search.py#L59>) |
| `search` | function | [99](<../../web_search.py#L99>) |
| `search_text` | function | [130](<../../web_search.py#L130>) |

## x6_graph_view.js

启动、HTTP、模型和外围基础设施；539 行；[打开文件](<../../x6_graph_view.js#L1>)。

| 符号 | 类型 | 源码 |
|---|---|---|
| `callback@1` | function | [1](<../../x6_graph_view.js#L1>) |
| `callback@13` | function | [13](<../../x6_graph_view.js#L13>) |
| `callback@33` | function | [33](<../../x6_graph_view.js#L33>) |
| `callback@36` | function | [36](<../../x6_graph_view.js#L36>) |
| `callback@39` | function | [39](<../../x6_graph_view.js#L39>) |
| `callback@48` | function | [48](<../../x6_graph_view.js#L48>) |
| `callback@69` | function | [69](<../../x6_graph_view.js#L69>) |
| `callback@72` | function | [72](<../../x6_graph_view.js#L72>) |
| `callback@93` | function | [93](<../../x6_graph_view.js#L93>) |
| `callback@113` | function | [113](<../../x6_graph_view.js#L113>) |
| `callback@120` | function | [120](<../../x6_graph_view.js#L120>) |
| `callback@141` | function | [141](<../../x6_graph_view.js#L141>) |
| `callback@157` | function | [157](<../../x6_graph_view.js#L157>) |
| `callback@161` | function | [161](<../../x6_graph_view.js#L161>) |
| `callback@187` | function | [187](<../../x6_graph_view.js#L187>) |
| `callback@218` | function | [218](<../../x6_graph_view.js#L218>) |
| `callback@243` | function | [243](<../../x6_graph_view.js#L243>) |
| `callback@260` | function | [260](<../../x6_graph_view.js#L260>) |
| `callback@276` | function | [276](<../../x6_graph_view.js#L276>) |
| `callback@297` | function | [297](<../../x6_graph_view.js#L297>) |
| `callback@318` | function | [318](<../../x6_graph_view.js#L318>) |
| `callback@339` | function | [339](<../../x6_graph_view.js#L339>) |
| `callback@354` | function | [354](<../../x6_graph_view.js#L354>) |
| `callback@369` | function | [369](<../../x6_graph_view.js#L369>) |
| `callback@369 / callback@370` | function | [370](<../../x6_graph_view.js#L370>) |
| `callback@374` | function | [374](<../../x6_graph_view.js#L374>) |
| `callback@374 / callback@375` | function | [375](<../../x6_graph_view.js#L375>) |
| `callback@379` | function | [379](<../../x6_graph_view.js#L379>) |
| `callback@379 / callback@385` | function | [385](<../../x6_graph_view.js#L385>) |
| `callback@389` | function | [389](<../../x6_graph_view.js#L389>) |
| `callback@401` | function | [401](<../../x6_graph_view.js#L401>) |
| `callback@407` | function | [407](<../../x6_graph_view.js#L407>) |
| `this.restore` | function | [411](<../../x6_graph_view.js#L411>) |
| `callback@417` | function | [417](<../../x6_graph_view.js#L417>) |
| `snapshoot` | function | [477](<../../x6_graph_view.js#L477>) |
| `snapshoot / callback@479` | function | [479](<../../x6_graph_view.js#L479>) |
| `snapshoot / callback@480` | function | [480](<../../x6_graph_view.js#L480>) |
| `snapshoot / callback@480 / callback@493` | function | [493](<../../x6_graph_view.js#L493>) |
| `callback@498` | function | [498](<../../x6_graph_view.js#L498>) |
