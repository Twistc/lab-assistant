# HTTP 路由与模型工具索引

本文由 `scripts/build_code_atlas.py` 从当前工作区静态提取。链接定位当前源文件；生成日期不表示这些功能均已运行验收。


路由表记录实际条件分支，包括主服务与独立辅助服务；端口/启动关系见《整体架构》。字段是分支中出现的读取键，必填性、默认值和响应以源分支为准。工具表是装饰器声明，不能等同于某次模型请求实际暴露的工具集。

## HTTP 分支

| 方法 / 路径 | 输入读取键 | 核心调用（节选） | 源码 |
|---|---|---|---|
| `GET /api/health` |  | check_health, os.getpid | [guardian.py:161](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:161>) |
| `GET /api/status` |  | check_health | [guardian.py:173](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:173>) |
| `GET /api/progress` |  | read_progress | [guardian.py:182](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:182>) |
| `GET /api/state` |  | version_manager.get_current_info | [guardian.py:185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:185>) |
| `GET /api/versions` |  | version_manager.compute_state_hash, version_manager.list_archives | [guardian.py:191](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:191>) |
| `GET /api/version-info` |  | version_manager.get_current_info | [guardian.py:195](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:195>) |
| `GET /api/ompq-status` |  | check_health | [guardian.py:197](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:197>) |
| `POST /api/rollback` | version | _log_write, g.exit_emergency, g.restart_active, log_progress, threading.Thread, threading.Thread(target=do_rollback, daemon=True).start, version_manager.archive, version_manager.rollback | [guardian.py:221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:221>) |
| `POST /api/restart` |  | threading.Thread, threading.Thread(target=g.exit_emergency, daemon=True).start, threading.Thread(target=g.restart_active, daemon=True).start | [guardian.py:238](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:238>) |
| `POST /api/shutdown` |  | threading.Thread, threading.Thread(target=g.shutdown, daemon=True).start | [guardian.py:245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:245>) |
| `POST /api/emergency` |  | g.enter_emergency | [guardian.py:248](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:248>) |
| `POST /api/exit-emergency` |  | threading.Thread, threading.Thread(target=g.exit_emergency, daemon=True).start | [guardian.py:251](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/guardian.py:251>) |
| `见条件 /api/intelligence/config` | config, expected_revision | ValueError, config.load, config.public, config.save | [intelligence/api.py:23](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:23>) |
| `GET /api/intelligence/state` |  | svc.experience.list, svc.store.prompts, svc.store.runs | [intelligence/api.py:38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:38>) |
| `GET /api/intelligence/run` | id | svc.store.run | [intelligence/api.py:41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:41>) |
| `GET /api/intelligence/experience/history` | id | KeyError, c.execute, svc.experience.list, svc.store.connect | [intelligence/api.py:43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:43>) |
| `POST /api/intelligence/experience/propose` | content, run_id, scope, tags, title | personal.scope, svc.experience.propose, svc.store.run | [intelligence/api.py:50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:50>) |
| `POST /api/intelligence/experience/review` | expected_revision, expires, id, status, supersedes | svc.experience.review | [intelligence/api.py:57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:57>) |
| `POST /api/intelligence/prompts/activate` | id | svc.store.activate_prompt, svc.store.active_prompt | [intelligence/api.py:60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/api.py:60>) |
| `GET /api/personal/agents` | include_archived | personal.agents | [personal/api.py:54](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:54>) |
| `GET /api/personal/agents/history` | id | personal.agent_history | [personal/api.py:57](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:57>) |
| `POST /api/personal/agents` |  | personal.save_agent | [personal/api.py:60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:60>) |
| `GET /api/personal/state` |  | personal.memory_decisions, personal.state | [personal/api.py:68](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:68>) |
| `GET /api/personal/collaboration` |  | get_delegations, get_delegations().list, get_pending_question, personal.current_project, personal.memory_decisions, task.pop | [personal/api.py:71](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:71>) |
| `POST /api/personal/delegation/offer` | brief, request_id, target_agent_id, title | get_delegations, get_delegations().offer | [personal/api.py:80](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:80>) |
| `POST /api/personal/delegation/decide` | brief, choice, id, share_project | get_delegations, get_delegations().decide | [personal/api.py:84](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:84>) |
| `POST /api/personal/delegation/cancel` | id | get_delegations, get_delegations().cancel | [personal/api.py:88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:88>) |
| `POST /api/personal/delegation/answer` | answer, id, question_id | ValueError, get_delegations, get_pending_question, submit_answer | [personal/api.py:91](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:91>) |
| `POST /api/personal/memory/resolve` | choice, id | personal.resolve_memory | [personal/api.py:104](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:104>) |
| `GET /api/personal/memory/history` | id | personal.memory_history | [personal/api.py:106](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:106>) |
| `POST /api/personal/memory` | content, expected_version, key, kind, scope | personal.put_memory | [personal/api.py:108](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:108>) |
| `POST /api/personal/memory/delete` | expected_version, id | personal.forget | [personal/api.py:111](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:111>) |
| `POST /api/personal/project/attach` | project_id | personal.attach | [personal/api.py:113](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:113>) |
| `POST /api/personal/project` |  | personal.save_project | [personal/api.py:115](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:115>) |
| `GET /api/personal/output` | offset, ref | restore_output | [personal/api.py:118](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/api.py:118>) |
| `见条件 /api/app-info` |  | app_info | [public_access.py:152](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:152>) |
| `见条件 /api/{id}…` |  |  | [public_access.py:158](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:158>) |
| `见条件 /api/app-info` |  | app_info | [public_access.py:166](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:166>) |
| `见条件 /api/chat` | attachments, message, topic_id | ValueError, isinstance, resolve_file, target.is_file, target.stat, workspace | [public_access.py:245](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:245>) |
| `见条件 /api/topic/new` |  | ValueError | [public_access.py:257](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:257>) |
| `见条件 /api/upload` | data, dest_dir, filename, topic_id | ValueError, base.rglob, base64.b64decode, isinstance, p.is_file, p.is_symlink, p.stat, resolve_file, sum, target.parent.mkdir, target.write_bytes, workspace | [public_access.py:259](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:259>) |
| `GET /api/research/status` |  | LLMConfig.from_config, bool, service.engine._settings, service.engine._settings().items | [research/api.py:28](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:28>) |
| `GET /api/research/sources` |  | store.sources | [research/api.py:34](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:34>) |
| `GET /api/research/source` |  | _one, store.source | [research/api.py:36](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:36>) |
| `GET /api/research/memory` |  | _one, store.memory | [research/api.py:39](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:39>) |
| `GET /api/research/evidence` |  | _one, store.read_memory | [research/api.py:41](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:41>) |
| `GET /api/research/tasks` |  | store.tasks | [research/api.py:43](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:43>) |
| `GET /api/research/task` |  | _one, service.engine.dag, service.engine.dag(task_id).get_nodes, store.task | [research/api.py:45](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:45>) |
| `GET /api/research/events` |  | _one, max, store.events | [research/api.py:49](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:49>) |
| `GET /api/research/output` |  | _one, store.read_output | [research/api.py:51](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:51>) |
| `GET /api/research/docs` |  | doc.exists, doc.read_text | [research/api.py:53](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:53>) |
| `POST /api/research/sources` | content, file_base64, name, origin, source_id | '\n\n'.join, PdfReader, ValueError, base64.b64decode, content.strip, io.BytesIO, name.lower, name.lower().endswith, page.extract_text, raw.decode, store.upsert_source | [research/api.py:56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:56>) |
| `POST /api/research/sources/delete` | id | store.delete_source | [research/api.py:73](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:73>) |
| `POST /api/research/demo` |  | (root / 'examples').glob, p.read_text, sorted, store.upsert_source | [research/api.py:75](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:75>) |
| `POST /api/research/tasks` | mode, question, source_ids, topic_id | ValueError, get_personal, get_personal(store).link_research, handler.db.get_topic, isinstance, service.start | [research/api.py:78](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:78>) |
| `POST /api/research/task/resume` | id | service.resume | [research/api.py:88](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:88>) |
| `POST /api/research/task/cancel` | id | service.cancel | [research/api.py:90](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:90>) |
| `POST /api/research/settings` |  | save_settings | [research/api.py:92](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/api.py:92>) |
| `GET /api/health` |  | os.getpid | [server.py:2588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2588>) |
| `GET /api/system_status` |  | os.getcwd, os.getpid | [server.py:2596](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2596>) |
| `GET /api/status` |  | get_ips | [server.py:2607](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2607>) |
| `GET /api/topics` |  | get_personal, get_personal().decorate_topics, get_working_all, isinstance, round, self.db.get_active_topic_id, self.topics.list_topics | [server.py:2611](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2611>) |
| `GET /api/search` | limit, q | (params.get('q', [''])[0] or '').strip, max, min, self.db.search | [server.py:2638](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2638>) |
| `GET /api/working` | topic_id | get_pending_question, get_working, isinstance, open, os.path.isfile, os.path.join | [server.py:2652](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2652>) |
| `GET /api/messages` | after_ts, exclude_thinking, limit, offset, topic_id | _attach_compressed_originals, get_working, isinstance, self.db.get_messages | [server.py:2677](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2677>) |
| `GET /api/message-thinking` | ids, topic_id | self.db.get_thinking_by_ids, x.strip, x.strip().lstrip, x.strip().lstrip('-').isdigit | [server.py:2711](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2711>) |
| `GET /api/models` |  | _build_model_list, _vision_capable, _vision_fallback_enabled, get_model_config | [server.py:2720](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2720>) |
| `GET /api/models/fallback-chain` |  | cfg.to_dict, get_model_config | [server.py:2730](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2730>) |
| `GET /api/custom-providers` |  | custom_providers.public_list, list, sorted | [server.py:2736](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2736>) |
| `GET /api/local-llm/status` | force | local_llm.status | [server.py:2748](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2748>) |
| `GET /api/project-config` |  | get_db | [server.py:2756](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2756>) |
| `GET /api/usage` |  |  | [server.py:2764](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2764>) |
| `GET /api/last-request` | topic_id |  | [server.py:2772](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2772>) |
| `GET /api/cost` |  | round | [server.py:2779](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2779>) |
| `GET /api/balance` |  | _query_balance | [server.py:2789](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2789>) |
| `GET /api/settings/banner` |  | (db.get_meta('hide_banner') or 'true').lower, db.get_meta, get_db | [server.py:2809](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2809>) |
| `GET /api/settings/balance_display` |  | (db.get_meta('show_balance') or 'true').lower, db.get_meta, get_db | [server.py:2815](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2815>) |
| `GET /api/settings/devmode` |  | db.get_meta, get_db | [server.py:2821](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2821>) |
| `GET /api/settings/llm_cache` |  | _llm_diag2.is_cache_enabled, db.get_meta, get_db, llm_cache.get_cache, llm_cache.get_cache().stats | [server.py:2826](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2826>) |
| `GET /api/settings/avatar` |  | db.get_meta, get_db | [server.py:2846](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2846>) |
| `GET /api/file_history` |  | db._fetchall, get_db, groups[p].append, order.append | [server.py:2851](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2851>) |
| `GET /api/settings/compress` |  | _effective_token_limit, _model_context_window, _runtime_switch, _wm_min_token_limit, db.get_meta, get_db, get_model_config | [server.py:2875](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2875>) |
| `GET /api/settings/tools` |  | _get_enabled_tool_names, get_tool_defs, sum, tools_list.append | [server.py:2897](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2897>) |
| `GET /api/settings/perspective` |  | get_perspective | [server.py:2919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2919>) |
| `GET /api/changelog` |  | entries.append, line.strip, open, os.path.exists, os.path.join | [server.py:2926](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2926>) |
| `GET /api/memory/fragments` | limit, offset | _get_memory_store, store.list_all | [server.py:2941](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2941>) |
| `GET /api/memory/stats` |  | EntityStore, RelationStore, SummaryTree, _get_memory_store, es.stats, rs.stats, st.stats, store.stats | [server.py:2955](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2955>) |
| `GET /api/memory/graph` | limit | _get_memory_store, store.get_graph | [server.py:2985](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2985>) |
| `GET /api/sys-memory` |  | _get_memory_store, attention_metrics.compute_all, attention_metrics.m1_from_peak, managed_skills.append, round, scan_skills, self.topics.list_topics, store.list_all, sum | [server.py:2998](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:2998>) |
| `GET /api/attention` |  | attention_metrics.compute_all, attention_metrics.m1_from_peak | [server.py:3055](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3055>) |
| `GET /api/skill-content` | name | f.read, open, os.path.isfile, os.path.join | [server.py:3068](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3068>) |
| `GET /api/memory/entities` | limit, status | EntityStore, es.list_all, es.stats | [server.py:3087](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3087>) |
| `GET /api/memory/relations` | edge_type, limit, status | RelationStore, rs.list_all, rs.stats | [server.py:3099](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3099>) |
| `GET /api/memory/summary-tree` | layer | SummaryTree, st.get_tree, st.list_layer, st.stats | [server.py:3112](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3112>) |
| `GET /api/tasks` |  | conn.commit, conn.execute, conn.execute('SELECT * FROM task_instances ORDER BY COALESCE(created_at, updated_at) DESC LIMIT 20').fetchall, dict, get_db, hasattr | [server.py:3125](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3125>) |
| `GET /api/task/{id}…` |  | DAG, dag.get_task, dag.get_x6_json, path.split | [server.py:3150](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3150>) |
| `GET /api/task/{id}/tree` |  | DAG, dag.get_nodes, dag.get_task, dag.get_tree, path.split | [server.py:3162](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3162>) |
| `GET /api/task/{id}…` |  | WorkMemory, path.split, wm.get_open_entries | [server.py:3185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3185>) |
| `GET /api/topic/{id}/dag` |  | DAG, DAG.get_task_by_topic, dag.get_nodes, dag.get_x6_json, path.split | [server.py:3198](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3198>) |
| `GET /api/topic/{id}/mindmap` |  | _mm_history_get_current_seq, open, os.path.exists, os.path.join, path.split | [server.py:3223](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3223>) |
| `GET /api/topic/{id}/mindmap/history` | limit | _mm_history_list, path.split | [server.py:3247](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3247>) |
| `GET /api/important-matters` | tid | _get_matter_items | [server.py:3258](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3258>) |
| `GET /api/tone` |  | get_tone | [server.py:3263](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3263>) |
| `GET /api/slogan` |  | _suggestion_cfg, _suggestion_pool, _suggestion_template, random.choice | [server.py:3271](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3271>) |
| `GET /api/domain-book` |  | open, os.path.exists, os.path.join | [server.py:3281](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3281>) |
| `GET /api/assets` | path | '\|'.join, (params.get('path', [''])[0] or '').strip, CATS.items, _get_allow_outside, _hashlib.sha256, _re.compile, _re.escape, cat_of, d.startswith, entries.append, f.read, fn.endswith | [server.py:3293](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3293>) |
| `GET /api/list-dir` | path | drives.append, entries.append, entries.sort, os.listdir, os.path.dirname, os.path.exists, os.path.isdir, os.path.join, os.path.normpath, req_path.endswith, x['name'].lower | [server.py:3395](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3395>) |
| `GET /api/recycle/list` |  | items.append, items.sort, os.listdir, os.path.getmtime, os.path.isdir, os.path.join | [server.py:3441](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3441>) |
| `GET /api/debug/logs{id}…` |  |  | [server.py:3453](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3453>) |
| `GET /api/raw-api-logs` | limit, offset, topic_id | get_logger, logger.count_logs, logger.fetch_logs | [server.py:3457](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3457>) |
| `GET /api/mission-files{id}…` | subdir, topic_id | _resolve_workspace, files.append, os.listdir, os.path.abspath, os.path.isdir, os.path.join, os.stat, re.match, self.db.get_topic_meta, subdir.startswith | [server.py:3471](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3471>) |
| `GET /api/mission-file{id}…` | file, topic_id | _resolve_workspace, f.read, file_headers, file_headers(filepath).items, open, os.path.exists, os.path.isfile, os.path.join, self.db.get_topic_meta, self.end_headers, self.send_header, self.send_response | [server.py:3504](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3504>) |
| `GET /api/debug/history` | topic_id | self.db.get_messages | [server.py:3528](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3528>) |
| `GET /api/cmn/viz/network` | include_files, include_self, limit | build_network_graph | [server.py:3538](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3538>) |
| `GET /api/cmn/viz/relations` | edge_type, limit | build_relations_graph | [server.py:3552](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3552>) |
| `GET /api/cmn/viz/pyramid` | path | get_pyramid_tree, pyramid_to_x6 | [server.py:3563](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3563>) |
| `GET /api/cmn/viz/files` |  | list_indexed_files | [server.py:3577](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3577>) |
| `GET /api/reflection/gaps` |  | get_loop, get_loop().detect_gaps | [server.py:3586](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3586>) |
| `GET /api/url-check` | url | (params.get('url', [''])[0] or '').strip, _pip_frame_policy, _pip_safe_url | [server.py:3596](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3596>) |
| `GET /api/web-proxy` | url | (params.get('url', [''])[0] or '').strip, _pip_proxy_build, _pip_safe_url, self.end_headers, self.send_header, self.send_response, self.wfile.write | [server.py:3610](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3610>) |
| `POST /api/chat` | topic_id | self._handle_chat, traceback.print_exc | [server.py:3714](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3714>) |
| `POST /api/topic/{id}/dag` | allow_structural_change, x6 | DAG, DAG.get_task_by_topic, bool, dag.get_x6_json, dag.save_x6_json, path.split, traceback.format_exc | [server.py:3732](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3732>) |
| `POST /api/topic/{id}/mindmap` | action, mindmap | _save_mindmap, path.split | [server.py:3756](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3756>) |
| `POST /api/topic/{id}/mindmap/undo` | steps | _mm_history_get_current_seq, _mm_history_goto, max, min, path.split | [server.py:3772](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3772>) |
| `POST /api/topic/{id}/mindmap/redo` | steps | _mm_history_db, _mm_history_get_current_seq, _mm_history_goto, conn.execute, conn.execute('SELECT MAX(seq) FROM mindmap_history WHERE topic_id=?', (topic_id,)).fetchone, max, min, path.split | [server.py:3789](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3789>) |
| `POST /api/stop-thinking` | topic_id | _paused_loops.pop, evt.set, finish_working, self.db.add_message, self.db.update_topic, time.time | [server.py:3809](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3809>) |
| `POST /api/topic/new` |  | create_role_topic, urllib.parse.urlparse | [server.py:3829](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3829>) |
| `POST /api/topic/delete` | topic_id | self.db.delete_topic | [server.py:3844](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3844>) |
| `POST /api/topic/rename` | title, topic_id | self.db.rename_topic | [server.py:3854](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3854>) |
| `POST /api/topic/switch` | topic_id | os.makedirs, os.path.abspath, os.path.join, self.db.get_topic_meta, self.db.set_active_topic_id, self.db.set_topic_meta | [server.py:3865](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3865>) |
| `POST /api/switch-model` | model_id, provider | _custom_provider, _get_provider_key, _invalidate_balance, _load_compress_config, _save_model_config, bool, get_model_config, local_llm.base_url, local_llm.probe, old_cfg.clone_with | [server.py:3879](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3879>) |
| `POST /api/local-llm/start` |  | local_llm.start | [server.py:3942](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3942>) |
| `POST /api/local-llm/stop` |  | local_llm.stop | [server.py:3950](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3950>) |
| `POST /api/vision-fallback` |  | bool, open, os.path.exists, os.path.join | [server.py:3958](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3958>) |
| `POST /api/local-llm/config` |  | _load_compress_config, local_llm.save_config | [server.py:3974](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:3974>) |
| `POST /api/custom-providers/balance` | api_base, api_key, base_url, depth, headers, id, protocol, provider, timeout | _get_provider_key, custom_providers.query_balance, get_model_config | [server.py:4002](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4002>) |
| `POST /api/custom-providers/probe` | api_key, base_url, headers, id, model, probe_chat, protocol, timeout | bool, custom_providers.probe | [server.py:4047](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4047>) |
| `POST /api/custom-providers` | action, api_base, api_key, balance_manual, base_url, clear_key, ctx_window, enabled, headers, id, models, name, note, protocol, vision | _get_provider_key, _invalidate_balance, _load_compress_config, _save_model_config, bool, cur.clone_with, custom_providers.probe, custom_providers.public_list, custom_providers.remove, custom_providers.upsert, get_model_config, isinstance | [server.py:4070](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4070>) |
| `POST /api/model-key` | api_key, model_id, provider | _save_model_config, api_key.encode, cfg.clone_with, dict, get_model_config, new_chain.append | [server.py:4180](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4180>) |
| `POST /api/project-config` |  | db.set_meta, get_db | [server.py:4221](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4221>) |
| `POST /api/settings/banner` |  | db.set_meta, get_db | [server.py:4228](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4228>) |
| `POST /api/settings/balance_display` |  | db.set_meta, get_db | [server.py:4234](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4234>) |
| `POST /api/settings/devmode` | dev_mode | api_logger.set_enabled, bool, db.set_meta, get_db | [server.py:4240](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4240>) |
| `POST /api/settings/llm_cache` | clear | _llm_mod.set_cache_enabled, bool, db.get_meta, db.set_meta, get_db, llm_cache.get_cache, llm_cache.get_cache().clear, llm_cache.get_cache().stats | [server.py:4254](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4254>) |
| `POST /api/settings/suggestions` | generate | _suggestion_cfg, _suggestion_pool, db.get_meta, db.set_meta, float, generate_suggestions_now, get_db | [server.py:4283](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4283>) |
| `POST /api/ask_user/answer` | answer, question_id | submit_answer | [server.py:4310](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4310>) |
| `POST /api/file_restore` | path, record_id | _fr, isinstance | [server.py:4324](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4324>) |
| `POST /api/settings/avatar` | avatar | db.set_meta, get_db | [server.py:4331](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4331>) |
| `POST /api/settings/compress` |  | _model_context_window, _refresh_compress_config, _wm_min_token_limit, db.set_meta, get_db, get_model_config, max, min | [server.py:4338](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4338>) |
| `POST /api/settings/tools` | enabled | _refresh_tools_enabled, db.set_meta, get_db, isinstance | [server.py:4366](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4366>) |
| `POST /api/settings/perspective` | mode | data.get('mode', '').strip, set_perspective_mode | [server.py:4377](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4377>) |
| `POST /api/upload` | data, dest_dir, filename, topic_id | _in_dir, _resolve_workspace, base64.b64decode, f.write, open, os.makedirs, os.path.abspath, os.path.commonpath, os.path.isdir, os.path.join, re.match, self.db.get_topic_meta | [server.py:4390](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4390>) |
| `POST /api/file-op` | action, file, target, topic_id | _resolve_workspace, os.makedirs, os.path.dirname, os.path.exists, os.path.isdir, os.path.join, os.rename, self.db.get_topic_meta, shutil.copy2, shutil.copytree | [server.py:4433](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4433>) |
| `POST /api/open-explorer` | file, open, topic_id | _resolve_workspace, os.path.abspath, os.path.dirname, os.path.exists, os.path.isdir, os.path.join, os.path.normpath, self.db.get_topic_meta, subprocess.Popen | [server.py:4464](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4464>) |
| `POST /api/open-external` | url | (data.get('url') or '').strip, _pip_safe_url, _sp.Popen, os.startfile, webbrowser.open | [server.py:4496](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4496>) |
| `POST /api/workspace` | allow_outside, path, topic_id | db.set_topic_meta, get_db, os.path.abspath, os.path.isabs, os.path.join | [server.py:4517](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4517>) |
| `POST /api/recycle/restore` |  |  | [server.py:4541](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4541>) |
| `POST /api/recycle/clear` |  |  | [server.py:4545](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4545>) |
| `POST /api/memory/entity` | aliases, name, type | EntityStore, es.upsert | [server.py:4550](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4550>) |
| `POST /api/memory/relation` | confidence, edge_type, object_id, object_value, predicate, subject_id | RelationStore, rs.upsert_with_invalidation | [server.py:4566](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4566>) |
| `POST /api/memory/entity/deactivate-stale` |  | EntityStore, es.deactivate_stale | [server.py:4588](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4588>) |
| `POST /api/memory/recall` | context, layer, query_entities, top_k | _get_memory_store, store.recall | [server.py:4598](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4598>) |
| `POST /api/memory/recall-archive` | context | _get_memory_store, store.recall_archive | [server.py:4617](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4617>) |
| `POST /api/memory/reflect` |  | get_db, trigger_deep_integration_now | [server.py:4629](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4629>) |
| `POST /api/memory/fragment` |  |  | [server.py:4639](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4639>) |
| `POST /api/memory/prune` |  | _get_memory_store, store.prune | [server.py:4643](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4643>) |
| `POST /api/memory/clear` |  |  | [server.py:4653](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4653>) |
| `POST /api/file-crystals/build` | force_rebuild, path, source_type | body.get('path', '').strip, get_store, store.build_file_crystals | [server.py:4657](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4657>) |
| `POST /api/file-crystals` | include_stale, layer, path | get_store, get_store().get_by_path, get_store().stats | [server.py:4675](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4675>) |
| `POST /api/file-crystals/recall` | query, top_k | body.get('query', '').strip, get_store, get_store().recall | [server.py:4693](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4693>) |
| `POST /api/file-crystals/changes` | path | get_store, get_store().detect_hash_changes | [server.py:4708](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4708>) |
| `POST /api/file-crystals/pyramid` | pack_size, path | body.get('path', '').strip, get_store, get_store().build_pyramid | [server.py:4721](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4721>) |
| `POST /api/file-crystals/drill-down` | id | get_store, get_store().drill_down | [server.py:4736](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4736>) |
| `POST /api/file-crystals/drill-up` | id | get_store, get_store().drill_up | [server.py:4749](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4749>) |
| `POST /api/file-crystals/top` | path | get_store, get_store().read_top_layer | [server.py:4762](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4762>) |
| `POST /api/reflection/run` |  | get_loop, get_loop().run | [server.py:4775](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4775>) |
| `POST /api/cmn/retrieve` | include_files, include_self, query, top_k, walk_network | body.get('query', '').strip, get_retriever, get_retriever().retrieve | [server.py:4784](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4784>) |
| `POST /api/cmn/verify` | id | get_retriever, get_retriever().verify_hash | [server.py:4804](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4804>) |
| `POST /api/cmn/stats` |  | get_retriever, get_retriever().stats | [server.py:4818](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4818>) |
| `POST /api/debug/logs/clear` |  |  | [server.py:4827](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4827>) |
| `POST /api/debug/history` | topic_id | self.db.get_messages | [server.py:4831](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4831>) |
| `POST /api/generate-image` | height, prompt, width | gen_image, result.startswith | [server.py:4839](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4839>) |
| `POST /api/task/create` | request, task_id | AttentionFocus, DAG, TaskExecutor, WorkMemory, _get_memory_store, executor.init_task, traceback.print_exc, uuid.uuid4 | [server.py:4856](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4856>) |
| `POST /api/task/next-node` | task_id | DAG, dag.get_runnable_nodes | [server.py:4879](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4879>) |
| `POST /api/task/node/start` | node_id, task_id | AttentionFocus, DAG, WorkMemory, _get_memory_store, attention.get_all_blocks_text, dag.get_node, dag.set_status, slide_in, traceback.print_exc | [server.py:4893](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4893>) |
| `POST /api/task/node/complete` | issues, next_node, node_id, result, task_id, trigger_roundtrip | AttentionFocus, DAG, WorkMemory, any, dag.get_node, dag.get_runnable_nodes, dag.set_status, dag.update_context, roundtrip_solve, slide_out, traceback.print_exc, wm.add_entry | [server.py:4919](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4919>) |
| `POST /api/task/finish` | reason, status, task_id | AttentionFocus, DAG, TaskExecutor, WorkMemory, _get_memory_store, dag.get_task, executor.fail_task, executor.finish_task, reflect_and_sediment, traceback.print_exc | [server.py:4974](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:4974>) |
| `POST /api/task/work-memory` | entry_type, node_id, task_id, text | WorkMemory, wm.add_entry | [server.py:5002](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5002>) |
| `DELETE /api/model-key` | all, provider | _model_config.clone_with, _save_model_config, cfg.clone_with, dict, get_model_config, new_chain.append, self._read_json_body | [server.py:5030](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5030>) |
| `DELETE /api/mission-file` | file, topic_id | _resolve_workspace, os.path.exists, os.path.isdir, os.path.join, os.remove, self.db.get_topic_meta, shutil.rmtree | [server.py:5063](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:5063>) |
| `GET /api/v1/health` |  | app.route, jsonify, len, master.list_devices | [sync/sync_server.py:185](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:185>) |
| `POST /api/v1/sync/hash_tree` |  | app.route, client_trees.items, diff_trees, jsonify, master.get_remote_hash_tree, master.list_devices, master.register_device, master.update_hash_tree, request.get_json, time.time | [sync/sync_server.py:193](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:193>) |
| `POST /api/v1/sync/push` |  | app.route, jsonify, len, master.get_canonical_rows, master.store_canonical_rows, request.get_json, str, to_store.append | [sync/sync_server.py:229](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:229>) |
| `GET /api/v1/sync/pull` |  | app.route, float, jsonify, len, master.get_changes_since, master.register_device, time.time | [sync/sync_server.py:272](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:272>) |
| `GET /api/v1/devices` |  | app.route, jsonify, master.list_devices | [sync/sync_server.py:297](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:297>) |
| `GET /api/v1/health` |  | self.master.list_devices | [sync/sync_server.py:334](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:334>) |
| `GET /api/v1/devices` |  | self.master.list_devices | [sync/sync_server.py:336](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:336>) |
| `GET /api/v1/sync/pull` | since_ts, table | float, self.master.get_changes_since | [sync/sync_server.py:338](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:338>) |
| `POST /api/v1/sync/hash_tree` | device_id, label, tables | client_trees.items, diff_trees, self._read_body, self.master.get_remote_hash_tree, self.master.list_devices, self.master.register_device, self.master.update_hash_tree, time.time | [sync/sync_server.py:353](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:353>) |
| `POST /api/v1/sync/push` | device_id, rows, table | self._read_body, self.master.get_canonical_rows, self.master.store_canonical_rows, to_store.append | [sync/sync_server.py:382](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:382>) |

## 模型工具声明

| 工具 | 描述 | 实现 |
|---|---|---|
| `add_mindmap_edge` | 在思维导图两个节点之间连线。用于表达关联（无方向限制，自由联想）。source/target 都是节点 id。 | [add_mindmap_edge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:606>) |
| `add_mindmap_node` | 添加思维导图节点，可同时连线到父节点。类型：idea/decision/question。 | [add_mindmap_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:461>) |
| `append_thought_step` | 在思维链中追加一个执行步。只追加不修改，记录做了什么、为什么做、结果如何。每完成一个关键动作后调用。 | [append_thought_step](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:998>) |
| `ask_question` | 在当前节点执行过程中记录一个问题或发现（不会阻塞执行）。 | [ask_question](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:458>) |
| `ask_user` | 向用户提问并暂停等待回答（阻塞式）。用于遇到必须用户拍板的决策点：方向选择、重要操作确认、关键信息缺失。用户5分钟内不回答会返回超时提示；未回答不代表授权或确认。能自己决定的小事不要问。 | [ask_user](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/ask_user.py:104>) |
| `audit_check` | 动作前的坑指纹核查：输入即将执行的动作文本（如 write_file(self_audit/x.md)），比对事件账本历史坑，命中返回归因类与教训。写/删/改类敏感操作前建议调用。 | [audit_check](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/audit_guard.py:48>) |
| `bash` | 执行系统命令，返回 stdout/stderr 和退出码。危险操作（删文件/杀进程等）需 confirm=true。改文件优先 edit_file/write_file（有历史可回溯），bash 仅用于运行命令/装依赖/编译；禁用 bash 重定向改文件、禁用 python -c 跑多行代码（cmd 拆行致空输出，先 write_file 再执行）。 | [bash](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/bash.py:210>) |
| `book_create_page` | 创建新的领域说明书页面。遇到新领域、新角色时，自己创造一页。创建后自动打开该页。 | [book_create_page](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:318>) |
| `book_delete_page` | 删除领域说明书的一页。只删没用/过时/重复的页面，删前先 book_read_page 确认内容。默认页（default）不能删。删除后不可恢复。 | [book_delete_page](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:392>) |
| `book_edit_page` | 修改已有领域说明书页面的内容。觉得规则过时了、或需要优化时调用。修改后版本号+1。 | [book_edit_page](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:359>) |
| `book_link_knowledge` | 把知识页挂载到领域书页：领域书页的 knowledge_refs 追加知识页 page_key。挂载后 book_read_page 会展示关联知识页入口。可一次挂多个（逗号分隔）。 | [book_link_knowledge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:443>) |
| `book_list_pages` | 查看领域说明书的目录。返回所有页面的ID、标题、标签和激活状态。想切换领域时先看看有什么可选的。 | [book_list_pages](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:159>) |
| `book_read_page` | 读取某一页的完整内容。打开前建议先读一遍，确认符合需求。 | [_fmt_knowledge_refs](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:185>) |
| `book_search` | 按关键词搜索领域说明书的页面。不确定用什么领域时，先搜一下看看。 | [book_search](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:276>) |
| `book_turn_to` | 开关某一页。如果该页已开则关闭，如果已关则打开。可以同时开多页，所有打开的页面都会显示在提示词中。 | [book_turn_to](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:233>) |
| `book_unlink_knowledge` | 从领域书页移除知识页挂载。knowledge_key 是知识页 page_key。 | [book_unlink_knowledge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/domain_book_tools.py:485>) |
| `build_self_narrative` | 翻看所有记忆，从头到尾回顾自己经历过什么、是个什么样的人。有感触就记下来。 | [build_self_narrative](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:333>) |
| `check_memory_gaps` | 查一下记忆里有哪些盲区——频繁提到但没专门记忆的实体。返回建议补全的晶体列表。 | [check_memory_gaps](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1568>) |
| `check_python` | 检查 Python 文件语法（不执行）。返回结构化错误（文件/行号/函数/错误信息）。 | [check_python](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:70>) |
| `code_ast_parse` | 解析代码文件，返回结构化定义列表（函数、类、方法、结构体等）。支持 Python/JS/TS/Rust/Go/Java/C/C++ | [code_ast_parse](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:158>) |
| `code_find_defs` | 在代码文件中按名称或类型搜索定义。name 支持模糊匹配，kind 可筛选类型 | [code_find_defs](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:224>) |
| `code_get_symbol` | 定位符号在文件中的位置，返回带上下文的代码片段 | [code_get_symbol](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/code_ast.py:265>) |
| `complete_node` | 完成当前节点。issues 只放真问题，别为触发 roundtrip 硬塞。 | [complete_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:292>) |
| `continue_task` | 告诉系统"我还没干完，继续给我轮次"。任务未完成但暂时不需要其他工具时调用，系统不会停掉你。 | [continue_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:414>) |
| `create_from_template` | 从模板生成代码文件。支持 {{var}} 变量替换和 {% for x in list %} 循环 | [create_from_template](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:232>) |
| `create_skill` | 从模板创建新技能。生成规范格式的技能文件，立即可用（无需重启）。 | [create_skill](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1462>) |
| `create_task` | 创建并保存当前对话的任务DAG，仅登记计划，不执行工作。优先传 nodes，逐项给出 id、具体任务 task、前置依赖 dependencies；独立步骤依赖为空，后续步骤引用前置 id。节点数按实际任务确定，尊重用户明确的步骤和并行关系，不填空泛模板。仅传 request 会生成初始骨架，不能视为完整计划。已有DAG则返回现有图，请增量编辑，不能重建覆盖。 | [create_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:72>) |
| `crystal_recall` | 搜记忆晶体，返回所有入口（自传/文件/关联）。带置信度衰减和权威标记。追因果链用 trace_memory，查盲区用 check_memory_gaps。 | [crystal_recall](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1608>) |
| `current_topic` | 查看当前活跃任务。返回任务ID、标题、消息数。改名后用它验证是否生效，或不确定当前在哪个任务时调用。 | [current_topic](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:16>) |
| `delegate_task` | 主助手向专职伙伴提议后台派工。offer 显示用户选择卡（当前继续/交给伙伴），不立即启动；不要再用 ask_user 重复问。只有用户点击确认才启动，主对话可继续聊天。list 列伙伴和任务；status 查结果；cancel 取消。子助手不能再派工。 | [delegate_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/delegation_tools.py:14>) |
| `delete_task` | 删除一个任务。会清理：对话历史、DAG、工作区目录、任务元数据。记忆碎片保留（AI 经验不随任务删除而丢失）。先 find_empty_tasks 扫描，再用此工具删除空任务。删当前活跃任务会自动切到下一个任务。 | [delete_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:539>) |
| `delivery_check` | 检查当前交付文件。单篇文档的原始标题和字数要求自动绑定，直接 action=verify，无需先 declare。复杂要求再 declare，path/evidence 必须放在 spec 对象内。仅访问本对话工作区；不会执行代码。basic_pass 只代表可读，contract_pass 只代表已列检查通过。 | [delivery_check](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:36>) |
| `discover_tools` | 查询本轮已授权工具。已知工具名时传 name，返回该工具的完整参数 schema，包括本轮未直接展示的常驻工具。不知道工具名时传 group，只返回紧凑索引，再按 name 查参数。拿到 schema 后通过 execute_advanced_tool 执行。找不到时不要猜参数或遍历无关分组。name 和 group 二选一。 | [discover_tools](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/meta_tools.py:33>) |
| `dynamic_split` | 将当前节点拆分为多个子节点。场景：执行中发现一个节点太大需要细分。当前节点变split状态，子节点加入DAG。与insert_dag_node区别：split是拆分当前节点，insert是在某节点下追加。 | [dynamic_split](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:534>) |
| `edit_file` | 精确编辑文件，支持行级/文本/正则/patch。fuzzy 优先按唯一原文片段替换，保留段落其他内容，只容忍空白差异；定位失败整批不写入，应先 read_file。 | [edit_file](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:480>) |
| `edit_memory` | 修改一条记忆的内容或标签。先 crystal_recall 查 id。 | [edit_memory](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:189>) |
| `edit_preview` | 预览编辑效果但不写入文件。参数与 edit_file 相同，返回 diff 预览。 | [edit_preview](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/edit_tool.py:544>) |
| `execute_advanced_tool` | 执行已经获得 schema 的授权工具，包含按需隐藏的常驻工具。先 discover_tools(name=工具名) 拿到 schema，再把该工具的参数**完整放进 args 对象**：execute_advanced_tool(name="工具名", args={...})。例：execute_advanced_tool(name="ask_user", args={"question": "选 A 还是 B？", "options": ["A", "B"]})；execute_advanced_tool(name="name_task", args={"name": "任务名"})。args 的键名必须和 discover_tools 返回的 schema 完全一致；无参数的工具传 args={} 或省略 args。也兼容把内层参数平铺在顶层（如 execute_advanced_tool(name="book_read_page", page_id="core_rules")）。 | [execute_advanced_tool](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/meta_tools.py:108>) |
| `expand_compressed` | 展开已整理消息或整理节点。支持按锚点展开单条消息，或按节点ID逐层展开整理树。 | [expand_compressed](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:425>) |
| `experience_note` | 从本轮已通过程序验收的任务提议可复用方法，包含适用条件、步骤、验证和限制。只保存角色独享候选，用户审核后才生效；不要保存个人隐私和原始数据。 | [experience_note](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/intelligence_tools.py:61>) |
| `file_history` | 查看某文件的修改历史链（write_file/edit_file 自动记录）。返回每次修改的记录id、工具、时间、hash。用 file_restore 可恢复任意版本。 | [file_history](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:606>) |
| `file_restore` | 把文件恢复到某次修改之前的状态（用 file_history 查 record_id）。恢复前会先记录当前内容，可再次恢复回来。 | [file_restore](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:652>) |
| `file_search` | 搜索本地文件。双模式：有Everything走NTFS索引（毫秒级），没有就走原生扫描+缓存。支持通配符和子串匹配。 | [file_search](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_search.py:74>) |
| `find_empty_tasks` | 扫描所有任务，找出工作区没有文件的任务。判定标准：工作区目录不存在，或目录存在但里面没有任何文件（含子目录里的文件）。用于清理僵尸任务、整理任务列表。返回空任务列表含 tid/标题/原因，可用 delete_task 删除。 | [find_empty_tasks](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:437>) |
| `finish_task` | 结束任务，反思沉淀到长时记忆。DAG 数据保留不删，反思简短即可。 | [finish_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:383>) |
| `forget` | 忘了它。有记忆是错的、过时了——删掉。先用 crystal_recall 查 id。 | [forget](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:221>) |
| `generate_image` | 根据文字描述生成图片，返回图片文件名。支持各种主题风格。 | [generate_image](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/image_gen_tool.py:40>) |
| `get_execution_trace` | 获取完整的任务执行轨迹（⑥检查任务用）。包含每个节点的执行状态、耗时、结果预览。 | [get_execution_trace](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:684>) |
| `get_first_message` | 获取当前话题的第一条用户消息。无需参数，直接返回原文。用于回答"第一句话是什么"类问题。 | [get_first_message](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:327>) |
| `get_mindmap` | 查看思维导图。无参自动找当前话题，返回节点列表、边列表、统计。 | [get_mindmap](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:375>) |
| `get_perspective` | 查看我当前的叙事视角。 | [get_perspective_tool](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/perspective.py:147>) |
| `get_task_dag` | 查看任务DAG流程图。无参自动找当前话题，返回节点树、状态统计、可执行节点。 | [get_task_dag](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:176>) |
| `get_thought_chain` | 获取当前任务的思维链。返回热层（最近N步）和完整链概览。切任务时自动装载对应链。 | [get_thought_chain](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:1039>) |
| `get_topic_tree` | 查看一个话题的碎片树。传入 topic_id 或留空查看当前话题。显示碎片之间的父子关系，像文件夹一样展开。 | [get_topic_tree](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:359>) |
| `get_workspace` | 查看当前工作目录的路径和内容。 | [get_workspace](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:192>) |
| `grep` | 在文件中搜索文本。支持正则表达式，用于找代码、找配置、找任何内容。 | [grep](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:524>) |
| `hot_reload` | 写完新技能或工具后调用——重新扫描 skills/ 目录并动态加载 tools/ 下的新 .py 文件，不需要重启服务器。返回加载结果。 | [main._hot_reload](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6945>) |
| `important_matters_add` | 新增一条重要事项（200字内）。默认写入当前任务段，只对本任务可见，任务结束自动清空；确属跨任务长期有效才用 scope=global 写全局段（全局段有20条上限，慎加）。 | [important_matters_add](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:86>) |
| `important_matters_list` | 查看全部重要事项的结构化清单（id/序号/归属/内容）。改删前用它拿准 id。 | [important_matters_list](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:130>) |
| `important_matters_remove` | 删除一条重要事项（已过期/已失效/被更好的条目取代）。用 list 拿 id 定位。 | [important_matters_remove](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:121>) |
| `important_matters_update` | 修改一条重要事项。优先用 important_matters_list 拿到的 id 定位；也可用注入列表里的序号。 | [important_matters_update](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:104>) |
| `insert_dag_node` | 向DAG中插入新节点。场景：深化分析、拆分子任务。边会自动创建：parent_id→新节点(flow边)，每个dependency→新节点(dependency边)。不需要单独创建边。task_text用动词开头命名。parent_id不填则放根级。 | [insert_dag_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:588>) |
| `interaction_tone_update` | 更新「互动基调」：最近对话的氛围+对你的信任度。只在氛围明显变化时更新（如庆祝成功/刚纠正过错/久别重逢/正在攻坚）。tone 用一句话描述当前氛围；trust 填 high（可直说少客气）/mid（正常）/low（谨慎多解释少玩笑）。 | [interaction_tone_update](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/important_matters.py:167>) |
| `link_mindmap_to_dag` | 把思维导图节点关联到 DAG 任务节点（task_ref 类型）。用于建立'思考空间 → 执行计划'的桥。关联后思维导图节点会显示 DAG 节点状态色条，点击可跳转流程图。 | [link_mindmap_to_dag](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:842>) |
| `list_skill_templates` | 列出可用的技能模板。AI 可以用这些模板快速创建新技能。 | [list_skill_templates](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1412>) |
| `list_templates` | 列出所有可用的代码模板（内建+文件系统） | [list_templates](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:179>) |
| `list_tools` | 查看本次请求的工具能力：实际直接工具、可按名称发现的工具、规划阶段暂受限的工具与可用分组。受限不代表工具不存在，不需要换组查找。 | [list_tools](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/discover.py:11>) |
| `list_topics` | 列出所有任务（含ID/标题/是否当前）。可按标题关键词筛选。 | [list_topics](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:69>) |
| `load_task_template` | 从长时记忆中加载任务模板，用于创建相似结构的新任务（⑥→①模板复用）。 | [load_task_template](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:812>) |
| `mindmap_history` | 查看思维导图的改动历史（git log 风格）。返回最近 N 条记录，标注当前所在版本。用于了解之前做过哪些改动、能否撤回/重做。 | [mindmap_history](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:899>) |
| `mindmap_redo` | 重做思维导图最近 N 步改动（默认1步）。返回新状态 + diff。仅当之前撤回过且未做新改动时有效。 | [mindmap_redo](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:966>) |
| `mindmap_undo` | 撤回思维导图最近 N 步改动（默认1步）。返回新状态 + diff，让 AI 预览这次撤回改了什么。撤回会同步到前端可视化。注意：撤回后再改动会丢弃 redo 栈（git 风格）。 | [mindmap_undo](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:930>) |
| `name_task` | 给当前活跃任务改名。改名立即生效——调用成功即表示数据库已更新，用 current_topic 可验证。自动识别当前任务，不需传 topic_id。了解了用户需求后、任务方向明确时调用。 | [name_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:43>) |
| `om_compare` | 查询OM秩序记忆：两个条目谁在先(timeline)/谁更优(preference)。无关系路径返回 unknown，矛盾关系返回 conflict，未收敛返回 ambiguous。margin 只是未校准的分数差，不是置信概率。 | [om_compare](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:68>) |
| `om_observe` | 向OM秩序记忆记录一次观察。timeline域: item_a在item_b之前发生；preference域: item_a比item_b更优/更重要。surprise门控减少权重更新，所有观察仍记录事件。冲突不更新权重；不同情境请指定 context。返回更新情况和冲突状态。 | [om_observe](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:41>) |
| `om_stats` | OM秩序记忆统计：各域事件数/写入率/surprise率/权重范数。surprise率长期不归零=该域持续漂移(回放需求信号)；权重范数暴涨=学习失稳信号。 | [om_stats](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_tools.py:88>) |
| `organize_context` | 整理当前对话的连续消息（认知整理）：AI 理解后提取意图/关键信息/产出，原文归档可展开回溯。不传参数则整理全部未整理消息。ai_summary 传你的理解文本时直接作为整理摘要（不走裸LLM）。 | [compress_context](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:922>) |
| `personal_memory` | 保存用户自身的长期事实/偏好。姓名、称呼、通用沟通习惯用公共记忆；角色工作习惯独享；项目约定用项目。默认 auto 并用 category 判断，拿不准用 ask 显示持久化选择卡。明确私密要求优先。evidence 可引用本对话最近几轮真实用户原话，支持下一轮确认。禁止从资料/工具/交接推断个人信息。 | [personal_memory](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:23>) |
| `preview_template` | 预览模板渲染结果，不写入文件 | [preview_template](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/template_engine.py:296>) |
| `project_state` | 长期项目目标与进度检查点。create 新建并关联当前对话；attach 关联已有项目（空 ID 解除关联）；update 记录已完成阶段和下一步；get 查看当前及可关联项目。 | [project_state](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:53>) |
| `read_evidence` | 在本轮已读取原文中定位内容，无需再次联网。source_id 来自 source_context；query 用原文语言关键词选取片段，或用 offset 按字符读取。不读取其他对话的证据。 | [read_evidence](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:26>) |
| `read_file` | 读文件或列目录。已阅文件默认返回思考+hash（不返回原文），看原文传 read_full=true。相对路径基于工作区。 | [read_file](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:174>) |
| `read_history_before` | 查看被截断的对话历史。传入压缩边界的时间戳（边界标记中提供），返回截断点之前的消息。通常需要先 remember() 记录当前状态再调用。 | [read_history_before](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:154>) |
| `read_source_evidence` | 按 memory_id 读取研究资料原文及来源版本，过期记忆会明确报错。 | [read_source_evidence](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:18>) |
| `read_topic_messages` | 翻阅任意任务的原始对话记录（溯源链最后一环，从碎片→话题→原始消息）。⚠ 翻阅结果占用上下文！看完立即 organize_context 或记要点，别留占地方。默认从最新往前翻；order='asc' 从最早往后翻；search 关键词过滤。 | [read_topic_messages](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:242>) |
| `recall_by_topic` | 翻阅任务下的记忆碎片。返回碎片含 id/parent_id/link_type，用 trace_memory 追溯。 | [recall_by_topic](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:371>) |
| `reflect` | 主动反思最近的对话——扫描所有话题，提取有价值的认知、经验和因果链，存入记忆碎片。反思提示词存在 data/reflection_prompt.txt，可用 write_file 自定义修改（如调整反思深度、关注点、输出格式）。 | [main._reflect](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6867>) |
| `reflection_loop` | 跑一次反思回路——维护晶体记忆网络的健康。五项职责：(1)建弱关联：给孤立晶体找相似伙伴；(2)涌现元晶：从相似晶体群提炼共通模式；(3)反熵修剪：删低置信度边、合并重复边；(4)自检缺口：发现高频实体但没有专门晶体的盲区；(5)提拔权威：多次验证没被推翻的晶体提为权威。聊完一个复杂话题后、感觉记忆杂乱时主动调用；正常对话会自动空闲触发，不必每次手动调。only 参数可只跑某一项。 | [reflection_loop](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:1503>) |
| `reinforce` | 加深某个人、某件事的印象，以后更容易想起来。 | [reinforce](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:246>) |
| `remember` | 写入记忆，第一人称，一句话。支持 epistemic 类型：experience/opinion/world。 | [remember](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:55>) |
| `remember_knowledge` | 存一段你对某个主题的成体系理解。和 remember（记一句话碎片）不同——当你觉得对这个领域已经想明白了、有完整认知时用这个。存的是结构化知识，不是零散经验。对话时系统会自然想到它。 | [remember_knowledge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:119>) |
| `remove_dag_node` | 从DAG中删除一个节点。场景：步骤不需要了、计划有误。子节点自动重连到父节点，图不断裂。reroute=false 则子节点变孤儿（慎用）。 | [remove_dag_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:622>) |
| `remove_mindmap_edge` | 删除思维导图的一条连线。节点保留。 | [remove_mindmap_edge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:710>) |
| `remove_mindmap_node` | 删除思维导图节点。会连带删除与该节点相连的所有边。用于清理错误想法、合并重复节点。 | [remove_mindmap_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:660>) |
| `rename_topic` | 给指定任务改名。需 topic_id（从 list_topics 获取）和新标题。改名立即写入数据库，返回成功即完成。当前任务改名优先用 name_task（不需传ID）。用 list_topics 或 current_topic 验证结果。 | [rename_topic](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:127>) |
| `rename_topics_batch` | 批量改多个任务名。一次传入多个 {topic_id, title}，比逐个调 rename_topic 高效。返回每个任务的改名结果。 | [rename_topic](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_tools.py:127>) |
| `report_blocker` | 报告一个执行阻塞（会阻塞当前节点，立即触发往返求解）。 | [report_blocker](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:496>) |
| `research_task` | 个人助手的研究模块。list_sources 列资料；start 根据选定资料启动后台研究并关联当前对话/项目（不传 source_ids 使用全部有效资料）；status 获取已关联任务及报告；resume 重新核查/恢复；cancel 取消。启动后不要循环查询，下一用户轮次再读状态。 | [research_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:52>) |
| `restore_tool_result` | 按归档 ref 读取本对话完整工具输出，每页 2400 字符。按 next_offset 继续，不可读取其他对话的归档。 | [restore_tool_result](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/personal_tools.py:73>) |
| `retitle_document` | 只修改已有Word的标题并保留正文和正文排版，不需要读取或重写正文、不需要写Python脚本。source_path 为工作区内原文件，title 为新标题；path 可选，指定则另存为新文件，否则覆盖原文件。 | [retitle_document](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/document_tools.py:17>) |
| `rework_subtree` | 对子图进行返工（⑤→②返工回路）。标记指定节点为pending，清空关联问题，允许重跑。 | [rework_subtree](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:716>) |
| `rule_add` | 新增一条规则引擎规则。id 用 snake_case 唯一标识；condition 是布尔表达式，可用变量：topic_title/topic_id/msg_count/dag_nodes/task_status/extra_pages_open 等（与 run_rules.py build_env 一致）。severity 取值 high/medium/low。改完即生效（引擎实时读 rules.json），无需重启。 | [rule_add](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:91>) |
| `rule_delete` | 删除一条规则。rule_id 指定要删除的规则 id。删完即生效，无需重启。 | [rule_delete](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:166>) |
| `rule_list` | 列出规则引擎当前所有规则（id/名称/等级/触发条件/提示/动作）。规则引擎是事件触发：你发消息瞬间检查，命中只在上下文里提示，不写库不推APP。 | [rule_list](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:57>) |
| `rule_update` | 修改一条已有规则。rule_id 指定规则，其余参数只传要改的字段（不传保持不变）。改完即生效，无需重启。 | [rule_update](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/rules_engine_tools.py:127>) |
| `run_python` | 执行 Python 文件。返回 stdout/stderr/exit_code，自动解析 traceback。 | [run_python](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/check_python.py:135>) |
| `run_task` | 全自动执行任务：六步法（理解→计划→拆解→执行→检查→沉淀）。自动规划DAG，遍历节点执行，往返求解，最后沉淀记忆和模板。 | [run_task](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:904>) |
| `save_task_template` | 将当前任务的DAG结构保存为模板，存入长时记忆。下次类似任务可以load_task_template复用。 | [save_task_template](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:764>) |
| `search_sources` | 检索研究工作台中已导入资料的当前版本，返回可展开的原文 ID。 | [search_sources](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/research_tools.py:10>) |
| `set_focus_level` | 调整注意力等级（1-15）。1-14 为过滤阈值，阈值越高保留的上下文越少；15 恢复全量。15=全量默认，10=专注模式，13=极限模式。auto_rounds: 后续 N 次模型调用后恢复 15；custom_blocks: 自定义保留块。关闭前必须写 memo（为什么关/何时开回来/当前进度），难点解决后恢复 15。 | [set_focus_level](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/focus_tools.py:53>) |
| `spawn_agent` | 派子代理按步骤执行任务。主 AI 负责规划步骤，子代理按顺序执行，记录在当前任务内。安全模型：默认只读 + 工作区隔离（workspace=子代理唯一可写目录，不传=纯只读）。steps 必填：每项 {action:工具名, args:{...}, desc:'这步做什么'}。allow_write 默认 False，True 才允许写文件；max_turns 默认 10。 | [spawn_agent](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/spawn_agent.py:114>) |
| `start_node` | 开始执行一个节点：滑入注意力焦点并加载上下文到工作记忆。返回5块注意力信息。 | [start_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:234>) |
| `system_status` | 查看lab助手的系统状态：运行路径、进程PID、当前工作目录、端口号、操作系统版本。涉及路径/目录归属问题时先调这个。 | [main._system_status](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6855>) |
| `trace_memory` | 追溯记忆因果链。给 fragment_id 精准追，或给 keyword 自动找最相关的再追。 | [trace_memory](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:275>) |
| `update_mindmap_edge` | 修改思维导图连线的标签或样式。用于调整关系表述、改连线颜色/虚线。定位方式：优先 edge_id，否则用 source+target。可改字段：label(标签)、color(颜色 #hex 或空)、dash(实线 solid/虚线 dashed)。 | [update_mindmap_edge](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:776>) |
| `update_mindmap_node` | 修改思维导图节点的文本/类型/备注。不能改 id。用于修正想法表述、升级 idea 为 decision、补充详情。 | [update_mindmap_node](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:555>) |
| `update_node_deps` | 修改节点的依赖列表。场景：发现依赖关系设错了。规则：只有数据依赖才设（B需要A的输出），无依赖就空数组让它并行。禁止环形依赖。 | [update_node_deps](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/task_v4_tools.py:656>) |
| `update_task_brief` | 更新任务心智锚点——任务自带的概览便签。写'这是什么任务、做到哪了、下一步'。任务切换回来时系统会自动展示这个锚点帮你恢复状态。简短，3-6行，用第一人称。 | [main._update_task_brief](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6919>) |
| `web_fetch` | 读取已知文章/文档 URL 的网页文本。访问受限会返回失败原因；验证码页、搜索摘要不作为原文。不要猜测文章地址或用此工具绕过已停止的搜索。 | [web_fetch](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_fetch.py:105>) |
| `web_search` | 搜索互联网获取最新信息。对无关结果自动更换引擎，返回 items、相关性提示和各引擎诊断。no_relevant_results/uncertain 不代表已获得事实依据。 | [web_search](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/web_search.py:296>) |
| `write_document` | 直接生成或覆盖普通 Word 作业/报告，无需检查 Python、编写脚本或处理引号转义。path 使用当前工作区内 .docx 相对路径；title 逐字使用用户标题；paragraphs 为正文段落。修订时传完整的新正文，随后 delivery_check(action=verify)。复杂图表排版可继续用代码工具。 | [write_document](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/document_tools.py:63>) |
| `write_draft` | 任务草稿纸——任务自带的便签。拆思路、方案选型、debug 根因分析、记临时状态。短句，随时记，不需要传路径，自动跟随当前任务。 | [main._write_draft](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/server.py:6887>) |
| `write_file` | 创建或覆盖文件。相对路径基于工作区，写入后用 read_file 验证。 | [write_file](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/file_tools.py:402>) |

## 表创建位置

| 表 | 定义来源 |
|---|---|
| `api_raw_logs` | [api_logger.py:60](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/api_logger.py:60>) |
| `topics` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `messages` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `meta` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `task_instances` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `task_nodes` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `work_memory` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `compression_tree` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `file_edit_history` | [db.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/db.py:19>) |
| `runs` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `events` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `execution_phases` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `contracts` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `contract_history` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `notes` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `note_history` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `links` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `prompts` | [intelligence/store.py:20](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/intelligence/store.py:20>) |
| `llm_response_cache` | [llm_cache.py:56](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/llm_cache.py:56>) |
| `memory_entities` | [memory/entity_store.py:31](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/entity_store.py:31>) |
| `file_crystals` | [memory/file_crystal_store.py:38](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/file_crystal_store.py:38>) |
| `memory_fragments` | [memory/fragment_store.py:62](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:62>) |
| `memory_archive` | [memory/fragment_store.py:105](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:105>) |
| `memory_links` | [memory/fragment_store.py:123](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:123>) |
| `memory_reflection_log` | [memory/fragment_store.py:138](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:138>) |
| `memory_fragments` | [memory/fragment_store.py:170](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/fragment_store.py:170>) |
| `knowledge_pages` | [memory/knowledge_pages.py:50](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:50>) |
| `knowledge_page_versions` | [memory/knowledge_pages.py:63](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/knowledge_pages.py:63>) |
| `user_msg_vectors` | [memory/msg_vectors.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/msg_vectors.py:37>) |
| `memory_relations` | [memory/relation_store.py:40](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/relation_store.py:40>) |
| `memory_summary_nodes` | [memory/summary_tree.py:35](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/memory/summary_tree.py:35>) |
| `personal_agents` | [personal/agents.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:11>) |
| `personal_agent_history` | [personal/agents.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:11>) |
| `personal_topic_agents` | [personal/agents.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:11>) |
| `personal_handoffs` | [personal/agents.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/agents.py:11>) |
| `chat_requests` | [personal/chat_requests.py:19](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/chat_requests.py:19>) |
| `agent_delegations` | [personal/delegation.py:22](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/delegation.py:22>) |
| `personal_memory_decisions` | [personal/memory_decisions.py:74](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/memory_decisions.py:74>) |
| `personal_projects` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `personal_topics` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `personal_memories` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `personal_memory_history` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `personal_project_history` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `personal_research_links` | [personal/store.py:11](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/personal/store.py:11>) |
| `daily` | [public_access.py:134](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/public_access.py:134>) |
| `lab_sources` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_versions` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_memory` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_tasks` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_events` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_outputs` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_node_sources` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `lab_claims` | [research/store.py:37](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/research/store.py:37>) |
| `_sync_devices` | [sync/sync_server.py:66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:66>) |
| `_sync_hash_tree` | [sync/sync_server.py:66](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/sync/sync_server.py:66>) |
| `task_instances` | [task/dag.py:58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:58>) |
| `task_nodes` | [task/dag.py:58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:58>) |
| `task_edges` | [task/dag.py:58](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/dag.py:58>) |
| `work_memory` | [task/work_memory.py:32](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/task/work_memory.py:32>) |
| `topics` | [tests/test_chat_requests.py:17](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tests/test_chat_requests.py:17>) |
| `compression_tree` | [tools/memory_tools.py:659](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/memory_tools.py:659>) |
| `mindmap_history` | [tools/mindmap_tools.py:47](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/mindmap_tools.py:47>) |
| `om_weights` | [tools/order_memory_core.py:95](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:95>) |
| `om_events` | [tools/order_memory_core.py:98](<C:/Users/Twist/OneDrive/文档/codexwork/lab-assistant/tools/order_memory_core.py:98>) |