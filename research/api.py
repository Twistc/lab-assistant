"""HTTP adapter for the research workbench; jobs outlive browser connections."""
import base64
import io
import json
import urllib.parse
from pathlib import Path

from llm import LLMConfig
from research.engine import get_service


def _one(params, name, default=""):
    return params.get(name, [default])[0]


def handle(handler, method, path, params, body=None):
    if not path.startswith("/api/research/"):
        return False
    origin = handler.headers.get("Origin")
    if origin and urllib.parse.urlparse(origin).netloc != handler.headers.get("Host"):
        handler._json(403, {"error": "请从本地工作台页面访问"})
        return True
    root = Path(__file__).resolve().parents[1]
    service = get_service(root)
    store = service.store
    data = body or {}
    try:
        if method == "GET" and path == "/api/research/status":
            cfg = LLMConfig.from_config(str(root / "model_config.json"))
            result = {"model": cfg.model, "provider": cfg.provider, "base_url": cfg.base_url,
                      "configured": bool(cfg.api_key), "retrieval_backend": "BM25 / 中文双字词",
                      "settings": {k: v for k, v in service.engine._settings().items() if k in (
                          "max_model_calls", "max_total_tokens", "max_seconds", "context_chars", "tool_keep_recent", "max_rework_rounds")}}
        elif method == "GET" and path == "/api/research/sources":
            result = {"sources": store.sources()}
        elif method == "GET" and path == "/api/research/source":
            version = _one(params, "version")
            result = store.source(_one(params, "id"), int(version) if version else None)
        elif method == "GET" and path == "/api/research/memory":
            result = {"nodes": store.memory(_one(params, "source_id"))}
        elif method == "GET" and path == "/api/research/evidence":
            result = store.read_memory(_one(params, "id"), allow_stale=_one(params, "history") == "1")
        elif method == "GET" and path == "/api/research/tasks":
            result = {"tasks": store.tasks()}
        elif method == "GET" and path == "/api/research/task":
            task_id = _one(params, "id")
            result = store.task(task_id)
            result["nodes"] = service.engine.dag(task_id).get_nodes()
        elif method == "GET" and path == "/api/research/events":
            result = {"events": store.events(_one(params, "task_id"), max(0, int(_one(params, "after", "0"))))}
        elif method == "GET" and path == "/api/research/output":
            result = {"content": store.read_output(_one(params, "task_id"), _one(params, "ref"))}
        elif method == "GET" and path == "/api/research/docs":
            doc = root / "docs" / "TECHNICAL.md"
            result = {"text": doc.read_text(encoding="utf-8") if doc.exists() else "技术文档正在维护。"}
        elif method == "POST" and path == "/api/research/sources":
            name, content = str(data.get("name", "")), data.get("content", "")
            if data.get("file_base64"):
                raw = base64.b64decode(data["file_base64"], validate=True)
                if len(raw) > 8_000_000:
                    raise ValueError("文件最大为 8 MB")
                if name.lower().endswith(".pdf"):
                    from pypdf import PdfReader
                    reader = PdfReader(io.BytesIO(raw))
                    if len(reader.pages) > 300:
                        raise ValueError("PDF 最多 300 页，请拆分导入")
                    content = "\n\n".join(page.extract_text() or "" for page in reader.pages)
                    if not content.strip():
                        raise ValueError("PDF 未提取到文字，扫描件请先 OCR 后导入")
                else:
                    content = raw.decode("utf-8-sig")
            result = store.upsert_source(name, content, data.get("source_id"), str(data.get("origin", ""))[:2000])
        elif method == "POST" and path == "/api/research/sources/delete":
            result = store.delete_source(data.get("id", ""))
        elif method == "POST" and path == "/api/research/demo":
            result = {"sources": [store.upsert_source(p.name, p.read_text(encoding="utf-8"), "demo_" + p.stem)
                                  for p in sorted((root / "examples").glob("*.md"))]}
        elif method == "POST" and path == "/api/research/tasks":
            if not isinstance(data.get("source_ids"), list):
                raise ValueError("请选择资料")
            topic_id = data.get("topic_id", "")
            if topic_id and not handler.db.get_topic(topic_id):
                raise ValueError("关联的对话不存在，请从个人助手重新进入")
            result = service.start(data.get("question", ""), data["source_ids"], data.get("mode", "adaptive"))
            if topic_id:
                from personal.store import get_personal
                get_personal(store).link_research(topic_id, result["id"])
        elif method == "POST" and path == "/api/research/task/resume":
            result = service.resume(data.get("id", ""))
        elif method == "POST" and path == "/api/research/task/cancel":
            result = service.cancel(data.get("id", ""))
        elif method == "POST" and path == "/api/research/settings":
            from research.settings import save_settings
            result = save_settings(root, data)
        else:
            handler._json(404, {"error": "接口不存在"})
            return True
        handler._json(200, result)
    except KeyError as error:
        handler._json(404, {"error": str(error).strip("'")})
    except (ValueError, TypeError, UnicodeError) as error:
        handler._json(400, {"error": str(error)})
    except Exception as error:
        handler._json(500, {"error": "操作失败：" + type(error).__name__})
    return True
