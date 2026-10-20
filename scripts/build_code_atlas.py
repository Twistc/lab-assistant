"""Build a static source atlas without importing the application or user data.

Documentation tooling only: install acorn with the command in docs/code/README.md.
The generated inventory records hashes, symbols, HTTP branches, tools and UI events.
"""
import argparse
import ast
from collections import Counter
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "code"
SKIP = {".git", ".venv", "data", "artifacts", "node_modules", "__pycache__", "vendor", "models", "docs"}
MODULES = {
    "personal": "个人状态、上下文与请求交付",
    "intelligence": "智能决策、模型路由、交付验收与经验优化",
    "research": "研究工作流、资料、证据与版本",
    "task": "通用 DAG、执行器与任务工作记忆",
    "tools": "模型可调用工具及路由",
    "memory": "长期记忆与文件切片",
    "public": "浏览器页面、交互与展示",
    "file_search": "本机文件检索与平台适配",
    "sync": "独立设备同步服务",
    "rules_engine": "独立规则与自动执行服务",
    "prompts": "记忆整理提示模板",
    "tests": "离线回归测试",
    "scripts": "开发、验收与文档脚本",
}


def source_files():
    result = []
    for directory, children, names in os.walk(ROOT):
        children[:] = [n for n in children if n not in SKIP and not n.startswith(".venv")]
        for name in names:
            p = Path(directory) / name
            if p.suffix in (".py", ".js", ".html", ".css", ".cjs", ".ps1", ".bat") and name not in (
                    "build_code_atlas.py", "code_atlas_js.cjs", "code_atlas_template.html"):
                result.append(p)
    return sorted(result)


def src_link(file, line=1, label=None):
    return f'[{label or file + ":" + str(line)}](<{(ROOT / file).as_posix()}:{line}>)'


def cell(value):
    return str(value).replace("|", "\\|").replace("\n", "<br>").replace("\r", "")


def strings(node):
    return [n.value for n in ast.walk(node) if isinstance(n, ast.Constant) and isinstance(n.value, str)]


def python_inventory(file, source):
    tree = ast.parse(source, filename=file)
    symbols, tools, routes, tables = [], [], [], []

    def scan_body(body, prefix="", method=""):
        for node in body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                qualified = prefix + node.name
                doc = ast.get_docstring(node) or ""
                calls = sorted({ast.unparse(n.func) for n in ast.walk(node) if isinstance(n, ast.Call)})
                symbols.append(dict(file=file, name=qualified, line=node.lineno, end=node.end_lineno,
                                    kind="class" if isinstance(node, ast.ClassDef) else "function",
                                    doc=doc, calls=calls))
                for decorator in node.decorator_list:
                    if isinstance(decorator, ast.Call) and ast.unparse(decorator.func).endswith("register_tool"):
                        args = decorator.args
                        fields = {k.arg: k.value for k in decorator.keywords}
                        name = args[0] if args else fields.get("name")
                        desc = args[1] if len(args) > 1 else fields.get("description")
                        schema = args[2] if len(args) > 2 else fields.get("parameters")
                        if isinstance(name, ast.Constant):
                            tools.append(dict(file=file, line=node.lineno, name=name.value,
                                              function=qualified, description=ast.literal_eval(desc) if desc else "",
                                              schema=ast.unparse(schema) if schema else "{}"))
                    if isinstance(decorator, ast.Call) and isinstance(decorator.func, ast.Attribute) and decorator.func.attr == "route" and decorator.args:
                        route_path = ast.literal_eval(decorator.args[0])
                        methods = next((ast.literal_eval(k.value) for k in decorator.keywords if k.arg == "methods"), ["GET"])
                        routes.append(dict(file=file, line=node.lineno, end=node.end_lineno, method="/".join(methods),
                                           path=route_path, condition=ast.unparse(decorator), fields=[], calls=calls))
                handler_name = node.name.lstrip("_")
                scan_body(node.body, qualified + ".", handler_name[3:] if handler_name.startswith("do_") else method)
            elif isinstance(node, ast.If):
                condition = ast.unparse(node.test)
                paths = [s for s in strings(node.test) if s.startswith("/api/") or s.startswith("/rpc")]
                if paths and re.search(r'\bpath\b', condition):
                    route_method = method
                    match = re.search(r"\bmethod == ['\"](GET|POST|DELETE|PUT|PATCH)['\"]", condition)
                    if match:
                        route_method = match[1]
                    # Prefix guards do not handle a request; only collect positive branches.
                    if not condition.startswith("not ") and not condition.startswith("not("):
                        direct = ast.Module(body=node.body, type_ignores=[])
                        route_path = paths[0]
                        suffix = re.search(r"path\.endswith\(['\"]([^'\"]+)['\"]\)", condition)
                        if "path.startswith" in condition:
                            route_path += "{id}" + (suffix[1] if suffix else "…")
                        keys = sorted({n.args[0].value for n in ast.walk(direct) if isinstance(n, ast.Call)
                                       and isinstance(n.func, ast.Attribute) and n.func.attr == "get" and n.args
                                       and isinstance(n.args[0], ast.Constant) and isinstance(n.args[0].value, str)
                                       and ast.unparse(n.func.value) in ("data", "body", "params")})
                        calls = sorted({ast.unparse(n.func) for n in ast.walk(direct) if isinstance(n, ast.Call)
                                        and not ast.unparse(n.func).startswith(("str", "int", "len", "print", "json."))})
                        routes.append(dict(file=file, line=node.lineno, end=node.body[-1].end_lineno,
                                           method=route_method or "见条件", path=route_path, condition=condition,
                                           fields=keys, calls=calls))
                scan_body(node.body, prefix, method)
                scan_body(node.orelse, prefix, method)
            else:
                for field in ("body", "orelse", "finalbody"):
                    value = getattr(node, field, None)
                    if isinstance(value, list):
                        scan_body(value, prefix, method)
                for handler in getattr(node, "handlers", []):
                    scan_body(handler.body, prefix, method)
    scan_body(tree.body)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            for match in re.finditer(r"CREATE\s+TABLE\s+(?:IF\s+NOT\s+EXISTS\s+)?([\w]+)\s*\(", node.value, re.I):
                tables.append(dict(file=file, line=node.lineno, table=match[1]))
    imports = sorted({n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module} |
                     {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names})
    return symbols, tools, routes, tables, imports


def build():
    files, symbols, registered, routes, tables = [], [], [], [], []
    paths = source_files()
    for p in paths:
        name = p.relative_to(ROOT).as_posix()
        source = p.read_text(encoding="utf-8-sig")
        record = dict(path=name, lines=len(source.splitlines()), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                      module=MODULES.get(name.split('/')[0], "启动、HTTP、模型和外围基础设施"), source=source)
        if p.suffix == ".py":
            syms, ts, rs, tabs, imports = python_inventory(name, source)
            symbols.extend(syms); registered.extend(ts); routes.extend(rs); tables.extend(tabs)
            record["imports"] = imports
        files.append(record)
    js_files = [f["path"] for f in files if f["path"].endswith((".js", ".html"))]
    result = subprocess.run(["node", str(ROOT / "scripts" / "code_atlas_js.cjs")], input=json.dumps(js_files),
                            capture_output=True, text=True, encoding="utf-8", check=True)
    js = json.loads(result.stdout)
    if js["parse_errors"]:
        raise ValueError(js["parse_errors"])
    symbols.extend(js["symbols"])
    elements = []
    seen = set()
    for item in js["elements"]:
        key = json.dumps(item, sort_keys=True, ensure_ascii=False)
        if key not in seen:
            seen.add(key); elements.append(item)
    catalog = dict(root=ROOT.as_posix(), generated_date="2026-10-08", files=files, symbols=symbols,
                   tools=registered, routes=routes, tables=tables, elements=elements, events=js["events"])
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "atlas.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")
    write_indexes(catalog)
    write_explorer(catalog)
    refresh_core_snippets(catalog)
    print(json.dumps({"files": len(files), "symbols": len(symbols), "tool_declarations": len(registered),
                      "http_branches": len(routes), "ui_elements": len(elements), "event_bindings": len(js["events"])}, ensure_ascii=False))


def refresh_core_snippets(catalog):
    """Keep explicitly labelled full Python functions synchronized with source."""
    import textwrap
    document = OUT / "09-core-code.md"
    if not document.exists():
        return
    sources = {file["path"]: file["source"].splitlines() for file in catalog["files"]}
    symbols = {(item["file"], item["name"]): item for item in catalog["symbols"]}
    pattern = re.compile(
        r"来源：\[(?P<file>[^\]:]+\.py):\d+\]\(<[^>]+>\)；完整函数 `(?P<name>[^`]+)`"
        r"(?P<note>[^\n]*)\n\n```python\n.*?\n```", re.S)

    def replace(match):
        file, name = match["file"], match["name"]
        item = symbols[(file, name)]
        code = textwrap.dedent("\n".join(sources[file][item["line"] - 1:item["end"]]))
        return (f"来源：{src_link(file, item['line'])}；完整函数 `{name}`{match['note']}"
                f"\n\n```python\n{code}\n```")

    source = document.read_text(encoding="utf-8")
    document.write_text(pattern.sub(replace, source), encoding="utf-8")


def write_indexes(catalog):
    intro = "本文由 `scripts/build_code_atlas.py` 从当前工作区静态提取。链接定位当前源文件；生成日期不表示这些功能均已运行验收。\n\n"
    lines = ["# 全量源码与符号索引", "", intro, "[返回导读](README.md) · [可搜索源码地图](atlas.html)", ""]
    for file in catalog["files"]:
        syms = [s for s in catalog["symbols"] if s["file"] == file["path"]]
        lines += ["## " + file["path"], "", f'{file["module"]}；{file["lines"]} 行；{src_link(file["path"], label="打开文件")}。', ""]
        if file.get("imports"):
            lines += ["依赖：" + ", ".join("`" + i + "`" for i in file["imports"]) + "。", ""]
        if syms:
            lines += ["| 符号 | 类型 | 源码 |", "|---|---|---|"]
            lines += [f'| `{cell(s["name"])}` | {s["kind"]} | {src_link(s["file"], s["line"], str(s["line"]))} |' for s in syms]
            lines += [""]
    (OUT / "10-source-index.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# HTTP 路由与模型工具索引", "", intro,
             "路由表记录实际条件分支，包括主服务与独立辅助服务；端口/启动关系见《整体架构》。字段是分支中出现的读取键，必填性、默认值和响应以源分支为准。工具表是装饰器声明，不能等同于某次模型请求实际暴露的工具集。", "",
             "## HTTP 分支", "", "| 方法 / 路径 | 输入读取键 | 核心调用（节选） | 源码 |", "|---|---|---|---|"]
    for route in catalog["routes"]:
        calls = [c for c in route["calls"] if c not in ("self._json", "handler._json") and not c.endswith(".get")]
        lines += [f'| `{route["method"]} {cell(route["path"])}` | {cell(", ".join(route["fields"]))} | {cell(", ".join(calls[:12]))} | {src_link(route["file"], route["line"])} |']
    lines += ["", "## 模型工具声明", "", "| 工具 | 描述 | 实现 |", "|---|---|---|"]
    for tool in sorted(catalog["tools"], key=lambda t: t["name"]):
        lines += [f'| `{tool["name"]}` | {cell(tool["description"])} | {src_link(tool["file"], tool["line"], tool["function"])} |']
    lines += ["", "## 表创建位置", "", "| 表 | 定义来源 |", "|---|---|"]
    lines += [f'| `{t["table"]}` | {src_link(t["file"], t["line"])} |' for t in catalog["tables"]]
    (OUT / "11-api-tool-index.md").write_text("\n".join(lines), encoding="utf-8")

    lines = ["# 全量界面控件与事件索引", "", intro,
             "先读《个人助手按钮链路》《研究与个人面板按钮链路》，再用本表定位具体控件。这里覆盖静态 HTML、可静态还原的 JavaScript 字符串/模板、label/action 菜单对象、onclick/onchange/onsubmit 赋值、事件委托和项目接入的 X6 图事件。重复行可能是同一动作在不同界面的入口。`${…}` 表示运行时内容；仅列出按钮定义不能证明对应服务可用。", "",
             "## 控件定义", "", "| 页面 / 控件 | 标签 / 标识 | 内联动作或 data 属性 | 生成函数 | 源码 |", "|---|---|---|---|---|"]
    for item in catalog["elements"]:
        action = "; ".join(f"{k}: {v}" for k, v in item["handlers"].items()) or ", ".join(item["data"]) or item["href"] or "见事件绑定 / 表单提交"
        lines += [f'| {item["file"]} / {item["tag"]} | {cell(item["label"] or item["id"] or item["selector"])} | `{cell(action)}` | `{cell(item["owner"])}` | {src_link(item["file"], item["line"], str(item["line"]))} |']
    lines += ["", "## 事件绑定与委托", "", "| 事件 / 目标 | 处理器（节选，完整见源码地图） | 源码 |", "|---|---|---|"]
    for item in catalog["events"]:
        handler = re.sub(r"\s+", " ", item["handler"])[:380]
        lines += [f'| `{cell(item["event"] + " " + item["target"])}` | `{cell(handler)}` | {src_link(item["file"], item["line"])} |']
    (OUT / "12-ui-event-index.md").write_text("\n".join(lines), encoding="utf-8")


def write_explorer(catalog):
    template = (ROOT / "scripts" / "code_atlas_template.html").read_text(encoding="utf-8")
    data = json.dumps(catalog, ensure_ascii=False).replace("<", "\\u003c")
    (OUT / "atlas.html").write_text(template.replace("__ATLAS_DATA__", data), encoding="utf-8")


def check():
    catalog = json.loads((OUT / "atlas.json").read_text(encoding="utf-8"))
    problems = []
    current = {p.relative_to(ROOT).as_posix() for p in source_files()}
    if current != {f["path"] for f in catalog["files"]}:
        problems.append("Source file list changed")
    for file in catalog["files"]:
        if hashlib.sha256((ROOT / file["path"]).read_bytes()).hexdigest() != file["sha256"]:
            problems.append("Stale source: " + file["path"])
    files = {f["path"]: f for f in catalog["files"]}
    for section in ("symbols", "routes", "tables", "elements", "events", "tools"):
        for item in catalog[section]:
            if not 1 <= item["line"] <= files[item["file"]]["lines"]:
                problems.append("Invalid source position: " + str(item))
    for doc in OUT.glob("*.md"):
        text = doc.read_text(encoding="utf-8")
        # Code examples such as tool["fn"](**args) are not Markdown links.
        text = re.sub(r"(?ms)^(```|~~~)[^\n]*\n.*?^\1[ \t]*$", "", text)
        text = re.sub(r"`[^`\n]+`", "", text)
        for target in re.findall(r'\]\(([^)]+)\)', text):
            value = target.strip('<>').split('#')[0]
            if value.startswith(('http:', 'https:', '#')) or not value:
                continue
            value = re.sub(r':\d+$', '', value)
            dest = Path(value) if re.match(r'^[A-Za-z]:[/\\]', value) else doc.parent / value
            if not dest.exists():
                problems.append(f"Broken link: {doc.name}: {target}")
    if problems:
        raise SystemExit("\n".join(problems))
    print(f"Source hashes, inventory positions and local document links verified ({len(files)} source files).")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    check() if args.check else build()
