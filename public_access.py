"""Opt-in shared Internet edition; local trusted-user behavior stays the default.

This is a capability boundary, not authentication. Everyone can see and modify
the shared space. The public process must also run as an unprivileged OS user.
"""
import base64
import contextlib
import datetime
import json
import os
from pathlib import Path
import re
import sqlite3
import threading
import urllib.parse

from project_identity import NAME as APP_NAME, ENGLISH_NAME as APP_ENGLISH, DEVELOPER, AUTHORSHIP
ROOT = Path(__file__).resolve().parent
MAX_BODY = 12_000_000
MAX_FILE = 8_000_000
_file_lock = threading.RLock()


def enabled():
    return os.environ.get("LAB_PUBLIC_MODE") == "1"


def app_info():
    return {"name": APP_NAME, "english_name": APP_ENGLISH, "developer": DEVELOPER, "authorship": AUTHORSHIP, "shared": enabled(),
            "onboarding_version": 1, "shell_enabled": not enabled(),
            "max_file_bytes": MAX_FILE, "assistant_avatar": "/assistant-avatar.jpg"}


# Explicit allowlist: unknown/new administrative APIs and tools stay closed.
GET_APIS = frozenset({
    "health", "status", "topics", "search", "working", "messages", "message-thinking",
    "project-config", "usage", "cost", "omp_cost", "settings/banner",
    "settings/balance_display", "settings/avatar", "settings/compress", "settings/perspective",
    "memory/fragments", "memory/stats", "memory/graph", "attention", "memory/entities",
    "memory/relations", "memory/summary-tree", "tasks", "important-matters", "tone", "slogan",
    "domain-book", "models", "mission-files", "mission-file",
    "personal/agents", "personal/agents/history", "personal/state", "personal/collaboration",
    "personal/memory/history", "personal/output", "research/status", "research/sources",
    "research/source", "research/memory", "research/evidence", "research/tasks", "research/task",
    "research/events", "research/output", "research/docs",
})
POST_APIS = frozenset({
    "chat", "stop-thinking", "topic/new", "topic/delete", "topic/rename", "topic/switch",
    "ask_user/answer", "upload", "personal/agents", "personal/delegation/offer",
    "personal/delegation/decide", "personal/delegation/cancel", "personal/delegation/answer",
    "personal/memory/resolve", "personal/memory", "personal/memory/delete",
    "personal/project/attach", "personal/project", "research/sources", "research/sources/delete",
    "research/demo", "research/tasks", "research/task/resume", "research/task/cancel",
})
TOOLS = frozenset({
    "personal_memory", "project_state", "research_task", "restore_tool_result", "delegate_task",
    "search_sources", "read_source_evidence", "ask_user", "current_topic", "list_topics",
    "get_task_dag", "read_topic_messages", "read_history_before", "get_first_message",
    "get_topic_tree", "continue_task", "set_focus_level", "organize_context", "expand_compressed",
    "name_task", "rename_topic", "create_task", "start_node", "complete_node", "finish_task",
    "update_task_brief", "write_draft", "read_file", "write_file", "edit_file", "grep",
    "discover_tools", "execute_advanced_tool", "list_tools", "web_search",
    "get_mindmap", "add_mindmap_node", "update_mindmap_node", "add_mindmap_edge",
    "remove_mindmap_node", "remove_mindmap_edge", "update_mindmap_edge",
    "important_matters_list", "important_matters_add", "important_matters_update", "important_matters_remove",
})


def tool_allowed(name):
    return not enabled() or name in TOOLS


def contained(base, target):
    """Resolve symlinks and compare path components, never string prefixes."""
    return Path(target).resolve().is_relative_to(Path(base).resolve())


def workspace(root, tid, db):
    if not isinstance(tid, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,100}", tid) or not db.get_topic(tid):
        raise ValueError("请先新建或选择一个对话")
    path = Path(root) / "data" / "missions" / tid / "workspace"
    if not contained(Path(root) / "data" / "missions", path):
        raise ValueError("工作区路径无效")
    path.mkdir(parents=True, exist_ok=True)
    return path.resolve()


def resolve_file(base, value):
    if not isinstance(value, str) or "\x00" in value or (os.name != "nt" and ("\\" in value or re.match(r"^[A-Za-z]:", value))):
        raise ValueError("文件路径无效")
    target = (base / value).resolve()
    if not contained(base, target):
        raise ValueError("只能访问当前对话工作区内的文件")
    return target


def check_tool(name, args):
    if not enabled():
        return
    if name not in TOOLS:
        raise ValueError("共享体验版未开放该工具；可在工作区生成文件，不能执行服务器命令或更改系统设置")
    for key in ("task_id", "topic_id", "node_id"):
        if args.get(key) and not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", str(args[key])):
            raise ValueError("任务或对话 ID 无效")
    if name in {"read_file", "write_file", "edit_file", "grep"}:
        from db import get_db
        from tools.task_context import get_current_topic
        base = workspace(ROOT, get_current_topic(), get_db())
        target = resolve_file(base, args.get("path", ""))
        if target.is_file() and target.stat().st_size > MAX_FILE:
            raise ValueError("文件最大为 8 MB")
        if name == "write_file" and len(str(args.get("content", "")).encode()) > MAX_FILE:
            raise ValueError("文件最大为 8 MB")
        # Legacy tools resolve relative paths via thread-local context. Pin the
        # validated absolute path so stale context cannot change the target.
        args["path"] = str(target)
    if name == "grep":
        args["max_results"] = max(1, min(int(args.get("max_results", 80)), 200))


def reserve_model_call(messages, tools=None, max_output=4096):
    """Durable instance-wide daily allowance, including children/research/retries.

    Reserve conservatively before sending; no refund on failures. This controls
    use, not the provider's exact invoice. UTC date boundaries are intentional.
    """
    if not enabled():
        return
    charged = len(json.dumps([messages, tools or []], ensure_ascii=False).encode()) + max_output
    day = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    path = ROOT / "data" / "public_usage.db"
    path.parent.mkdir(exist_ok=True)
    with contextlib.closing(sqlite3.connect(path, timeout=30)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS daily(day TEXT PRIMARY KEY,calls INTEGER,tokens INTEGER)")
        conn.execute("BEGIN IMMEDIATE")
        row = conn.execute("SELECT calls,tokens FROM daily WHERE day=?", (day,)).fetchone() or (0, 0)
        if row[0] >= int(os.environ.get("LAB_DAILY_CALLS", "300")) or row[1] + charged > int(os.environ.get("LAB_DAILY_TOKENS", "3000000")):
            raise ValueError("共享空间今日模型额度已用完，请明天再试或联系站点维护者")
        conn.execute("INSERT INTO daily VALUES(?,?,?) ON CONFLICT(day) DO UPDATE SET calls=excluded.calls,tokens=excluded.tokens",
                     (day, row[0] + 1, row[1] + charged))


def _error(handler, code, message):
    handler._json(code, {"error": message})
    return True


def guard(handler, root):
    """Run before routing/reading request bodies. True means response completed."""
    path = urllib.parse.urlsplit(handler.path).path
    if not enabled():
        if path == "/api/app-info" and handler.command == "GET":
            handler._json(200, app_info())
            return True
        return False
    # Following a friend’s link is a cross-site document navigation, not an API
    # operation. Let public pages/assets load; protect API calls below.
    if handler.command == "GET" and not path.startswith("/api/"):
        return False
    origin = handler.headers.get("Origin")
    allowed_origin = os.environ.get("LAB_PUBLIC_ORIGIN", "").rstrip("/")
    if origin and (origin.rstrip("/") != allowed_origin if allowed_origin else urllib.parse.urlsplit(origin).netloc != handler.headers.get("Host")):
        return _error(handler, 403, "请从本站页面操作")
    if handler.headers.get("Sec-Fetch-Site") == "cross-site":
        return _error(handler, 403, "请从本站页面操作")
    if path == "/api/app-info" and handler.command == "GET":
        handler._json(200, app_info())
        return True
    if handler.command in {"POST", "DELETE"}:
        if handler.headers.get("Transfer-Encoding"):
            return _error(handler, 400, "不支持该请求传输方式")
        try:
            length = int(handler.headers.get("Content-Length", "0"))
        except ValueError:
            return _error(handler, 400, "请求长度无效")
        if length < 0 or length > MAX_BODY:
            return _error(handler, 413, "请求最大为 12 MB")
        if handler.command == "POST" and not handler.headers.get("Content-Type", "").lower().startswith("application/json"):
            return _error(handler, 415, "需要 JSON 请求")
    if not path.startswith("/api/"):
        return handler.command != "GET" and _error(handler, 403, "接口未开放")
    name = path[5:]
    allowed = name in (GET_APIS if handler.command == "GET" else POST_APIS if handler.command == "POST" else {"mission-file"})
    dynamic = re.fullmatch(r"topic/([A-Za-z0-9_-]+)/((?:mindmap(?:/history|/undo|/redo)?)|dag|focus)", name)
    if dynamic and handler.command in {"GET", "POST"}:
        allowed = bool(handler.db.get_topic(dynamic[1]))
    if not allowed:
        return _error(handler, 403, "共享体验版未开放此管理功能")
    params = urllib.parse.parse_qs(urllib.parse.urlsplit(handler.path).query)
    if handler.command == "GET" and name == "models":
        from llm import LLMConfig
        cfg = LLMConfig.from_config(str(Path(root) / "model_config.json"))
        handler._json(200, {"models": [{"id": cfg.model, "name": cfg.model, "provider": cfg.provider, "current": True}],
                            "vision_capable": False, "vision_fallback": False})
        return True
    if name in {"mission-file", "mission-files"}:
        return files(handler, root, name, params)
    return False


def files(handler, root, name, params):
    try:
        base = workspace(root, params.get("topic_id", [""])[0], handler.db)
        if name == "mission-files":
            subdir = params.get("subdir", [""])[0]
            directory = resolve_file(base, subdir)
            items = []
            for entry in sorted(directory.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
                if entry.is_symlink() or not contained(base, entry):
                    continue
                stat = entry.stat()
                items.append({"name": entry.name, "is_dir": entry.is_dir(), "size": stat.st_size, "mtime": stat.st_mtime})
            handler._json(200, {"files": items[:1000], "workspace": str(base), "subdir": subdir,
                                "mission_dir": str(base.parent), "allow_outside": False})
            return True
        target = resolve_file(base, params.get("file", [""])[0])
        if not target.is_file():
            return _error(handler, 404, "文件不存在")
        if handler.command == "DELETE":
            target.unlink()
            handler._json(200, {"success": True})
        else:
            if target.stat().st_size > MAX_FILE:
                raise ValueError("文件最大为 8 MB")
            data = target.read_bytes()
            handler.send_response(200)
            from file_delivery import file_headers
            for header, value in file_headers(target).items():
                handler.send_header(header, value)
            handler.send_header("Content-Length", str(len(data)))
            handler.end_headers()
            handler.wfile.write(data)
        return True
    except (ValueError, OSError) as error:
        return _error(handler, 400, str(error) if isinstance(error, ValueError) else "文件访问失败")


def handle_body(handler, root, data):
    if not enabled():
        return False
    try:
        if not isinstance(data, dict):
            raise ValueError("请求必须是 JSON 对象")
        path = urllib.parse.urlsplit(handler.path).path
        if path == "/api/chat":
            if len(str(data.get("message", ""))) > 30000:
                raise ValueError("单条消息最多 30000 字符")
            attachments = data.get("attachments") or []
            if not isinstance(attachments, list) or len(attachments) > 10:
                raise ValueError("每次最多 10 个附件")
            if attachments:
                base = workspace(root, data.get("topic_id"), handler.db)
                for value in attachments:
                    target = resolve_file(base, value)
                    if not target.is_file() or target.stat().st_size > MAX_FILE:
                        raise ValueError("附件不存在或超过 8 MB")
        if path == "/api/topic/new" and len(handler.db.list_topics()) >= 300:
            raise ValueError("共享空间对话数已达 300，请先清理不再使用的对话")
        if path == "/api/upload":
            base = workspace(root, data.get("topic_id"), handler.db)
            directory = resolve_file(base, data.get("dest_dir") or "")
            filename = data.get("filename", "")
            if not isinstance(filename, str) or not filename or "/" in filename or "\\" in filename or filename in {".", ".."}:
                raise ValueError("文件名无效")
            target = resolve_file(base, str(directory / filename))
            raw = base64.b64decode(data.get("data", ""), validate=True)
            if len(raw) > MAX_FILE:
                raise ValueError("文件最大为 8 MB")
            with _file_lock:
                total = sum(p.stat().st_size for p in base.rglob("*") if p.is_file() and not p.is_symlink())
                if total + len(raw) > 64_000_000:
                    raise ValueError("当前对话工作区最多 64 MB")
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(raw)
            handler._json(200, {"success": True, "filename": filename, "size": len(raw)})
            return True
        return False
    except (ValueError, TypeError, OSError):
        # No arbitrary exception text or server paths in malformed-upload replies.
        return _error(handler, 400, "请求无效：请检查消息长度、文件名、文件大小与当前对话工作区")
