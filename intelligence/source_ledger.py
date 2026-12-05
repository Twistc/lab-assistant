"""Request-scoped provenance. Search results are leads, never article evidence."""
import hashlib
import json
import math
import re
import time

from intelligence.search_quality import url_key, subject_matches
from intelligence.web_sources import access_challenge, search_index


def source_excerpts(sources, paragraphs, limit=9000, preferred=None, per_source=3):
    """Select verbatim windows; offsets always address the stored source text."""
    def terms(text):
        result = set(re.findall(r'[a-zA-Z][a-zA-Z0-9_-]{2,}|\d+(?:\.\d+)?', text.lower()))
        for word in re.findall(r'[\u4e00-\u9fff]+', text):
            result.update(word[i:i+2] for i in range(len(word)-1))
        return result
    query = terms('\n'.join(p['text'] for p in paragraphs))
    windows = []
    for source in sources:
        for start in range(0, len(source['content']), 700):
            fragment = source['content'][start:start+1000]
            windows.append((source, start, fragment, terms(fragment)))
    frequencies = {t: sum(t in w[3] for w in windows) for t in query}
    preferred = preferred or set()
    scored = [(sum((3 if t[0].isdigit() else 1) * math.log(1+len(windows)/(1+frequencies[t]))
                   for t in query & words) + (10000 if (source['id'], start) in preferred else 0), source, start, fragment)
              for source, start, fragment, words in windows]
    selected, used = {}, 0
    for score, source, start, fragment in sorted(scored, key=lambda w: -w[0]):
        spans = selected.setdefault(source['id'], [])
        if len(spans) >= per_source or any(start < end and begin < start+len(fragment) for begin,end,_ in spans):
            continue
        if used + len(fragment) > limit:
            continue
        spans.append((start, start+len(fragment), fragment))
        used += len(fragment)
    result = []
    for source in sources:
        spans = sorted(selected.get(source['id'], []))
        if spans:
            result.append({**source, 'content': '\n\n'.join(f'[原文片段 {a}:{b}]\n{text}' for a,b,text in spans),
                'scope': source.get('scope', '') + '；已读取原文的选段，不是全文；未选到或未读到不能证明事实不存在',
                'spans': [{'start': a, 'end': b} for a,b,_ in spans]})
    return result


class SourceLedger:
    def __init__(self):
        self.sources, self.leads = {}, {}
        self.failures = []
        self.focus_spans = set()

    def observe(self, name, args, result, task=''):
        value = result.get('result', result) if isinstance(result, dict) else result
        if name == 'web_search' and isinstance(value, dict):
            for item in (value.get('items', []) + value.get('uncertain_items', []))[:20]:
                if item.get('url') and len(self.leads) < 60:
                    self.leads[url_key(item['url'])] = {'url': item['url'], 'title': str(item.get('title', ''))[:240],
                        'kind': 'search_hint', 'query': str(args.get('query', ''))[:400]}
            return None
        if name not in {'web_fetch', 'read_source_evidence'}:
            return None
        requested = str(args.get('url') or args.get('memory_id') or '')
        if name == 'read_source_evidence':
            if (not isinstance(value, dict) or value.get('kind') != 'chunk' or value.get('stale')
                    or value.get('status') != 'active' or value.get('current') is not True):
                return None
            content = value.get('content', '')
            url = 'research:' + str(value.get('source_id', ''))
            identity = 'research:' + str(value.get('id', '')) + ':' + str(value.get('version', ''))
            meta = {k: value[k] for k in ('version', 'source_id', 'id', 'start', 'end', 'name') if k in value}
            meta['memory_id'] = meta.pop('id', '')
            meta['library_source_id'] = meta.pop('source_id', '')
            meta['kind'] = 'imported_original'
        else:
            if isinstance(value, str):  # Compatibility for existing integrations/fixtures.
                content, url = re.sub(r'^\[https?://[^\n]+\]\s*', '', value), requested
                meta = {'kind': 'web_original', 'legacy_transport': True}
            elif isinstance(value, dict) and value.get('status') == 'ok' and value.get('kind') == 'web_original':
                content, url = value.get('content', ''), value.get('url', requested)
                meta = {k: value[k] for k in ('kind', 'title', 'truncated', 'retrieved_at', 'requested_url') if k in value}
            else:
                self.failures = (self.failures + [{'url': requested, 'status': str(value.get('status', 'failed')) if isinstance(value, dict) else 'failed'}])[-8:]
                return None
            identity = url_key(url)
            if search_index(url) or search_index(requested):
                return None
        if not isinstance(content, str) or len(content.strip()) < (4 if name == 'read_source_evidence' else 80) or content.startswith('抓取失败') or access_challenge(content):
            return None
        if name == 'web_fetch' and not subject_matches(task, content[:60000]):
            self.failures = (self.failures + [{'url': url, 'status': 'off_topic'}])[-8:]
            rejected = {'status': 'off_topic', 'url': url, 'reason': '原文与用户指定主题缺少可核对的关联，未作为事实依据。请换具体来源或交代缺少的依据。'}
            if isinstance(result, dict):
                if 'result' in result:
                    result['result'] = rejected
                else:
                    result.clear()
                    result.update(rejected)
            return None
        key = 'src_' + hashlib.sha256(identity.encode()).hexdigest()[:12]
        if key not in self.sources and len(self.sources) >= 8:
            return None
        original_length = len(content)
        content = content[:60000]
        entry = {**meta, 'id': key, 'url': url, 'content': content,
            'sha256': hashlib.sha256(content.encode()).hexdigest(),
            'retrieved_at': meta.get('retrieved_at', time.time()),
            'truncated': bool(meta.get('truncated') or original_length > len(content)),
            'scope': '工具已读取的原文；来源自述不等于事实已核实'}
        if key in self.sources and self.sources[key]['sha256'] != entry['sha256']:
            self.focus_spans = {s for s in self.focus_spans if s[0] != key}
        self.sources[key] = entry
        return entry

    def context(self, query, limit=4500, source_id=None):
        sources = [s for s in self.sources.values() if not source_id or s['id'] == source_id]
        excerpts = source_excerpts(sources, [{'text': query}], limit=limit)
        for item in excerpts:
            self.focus_spans.update((item['id'], span['start']) for span in item['spans'])
        return excerpts

    def review_context(self, paragraphs):
        return source_excerpts(list(self.sources.values()), paragraphs, preferred=self.focus_spans, per_source=8)

    def focus_range(self, source_id, start, end):
        # Paging and keyword lookup must feed the same review context. Include
        # overlapping fixed windows so evidence at a page boundary is retained.
        if end > start:
            self.focus_spans.update((source_id, offset)
                for offset in range(start // 700 * 700, end, 700))

    def fingerprint(self, excerpts):
        # Cache the actual selected evidence, not just the complete source hash:
        # finding another passage in an unchanged article changes review input.
        # Re-fetch timestamps do not change the evidence or warrant a paid review.
        stable = [{k: v for k, v in s.items() if k != 'retrieved_at'} for s in excerpts]
        return hashlib.sha256(json.dumps(stable, sort_keys=True).encode()).hexdigest()

    def validate_imports(self, reader):
        invalidated = []
        for key, source in list(self.sources.items()):
            if source.get('kind') != 'imported_original':
                continue
            try:
                current = reader(source['memory_id'])
                valid = current.get('current') is True and current.get('version') == source.get('version')
            except (KeyError, ValueError):
                valid = False
            if not valid:
                invalidated.append({'id': key, 'memory_id': source['memory_id'], 'reason': '资料版本已变更，请重新检索原文'})
                del self.sources[key]
                self.focus_spans = {s for s in self.focus_spans if s[0] != key}
        return invalidated
