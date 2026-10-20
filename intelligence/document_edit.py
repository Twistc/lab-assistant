"""Deterministic scope checks for title-only edits; no new factual claims are made."""
from pathlib import Path
import re
from intelligence.verification import bounded_zip, docx_paragraphs, safe_path


class DocumentEdit:
    def __init__(self, text, workspace):
        self.enabled = bool(re.search(r'只.{0,12}(?:标题.{0,6}(?:改|修改)|(?:改|修改).{0,8}标题)', text) and re.search(r'正文.{0,10}(?:不改|不变|保留)', text))
        self.body = None
        self.source = ''
        self.reason = '未读取到修改前文档，无法确认正文未改'
        if not self.enabled:
            return
        try:
            paths = sorted(Path(workspace).rglob('*.docx'), key=lambda p: p.stat().st_mtime_ns, reverse=True)
            named = [p for p in paths if p.name.casefold() in text.casefold()]
            if len(named) > 1:
                self.reason = '本轮提到多份已有文档，无法唯一确定修改前原文件'
                return
            # Explicit file identity takes priority over recency. In the usual
            # "change the last report's title" flow, retain the latest fallback.
            if named:
                paths = named
            if paths:
                name = paths[0].relative_to(workspace).as_posix()
                path = safe_path(workspace, name)
                bounded_zip(path)
                paragraphs = docx_paragraphs(path)
                if paragraphs:
                    self.body, self.source = paragraphs[1:], name
        except Exception:
            pass

    def verify(self, workspace, names):
        if not self.enabled:
            return None
        if self.body is None:
            return {'status': 'unverified', 'reason': self.reason}
        checked = []
        for name in names:
            path = safe_path(workspace, name)
            if path.suffix.lower() != '.docx':
                continue
            bounded_zip(path)
            actual = docx_paragraphs(path)
            checked.append({'path': name, 'body_unchanged': actual[1:] == self.body})
        return {'status': 'passed' if checked and all(f['body_unchanged'] for f in checked) else 'failed',
                'source': self.source, 'files': checked, 'scope': '比较正文文本，不重新核实旧正文事实，也不比较排版'}
