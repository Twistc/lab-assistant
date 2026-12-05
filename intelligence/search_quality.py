"""Search relevance hints and per-request progress. A keyword score is not truth."""
import hashlib
import html
import re
from urllib.parse import urlsplit, urlunsplit
from intelligence.web_sources import access_challenge

# Concept groups avoid requiring the literal Chinese query in English results.
CONCEPTS = [r'就业|招聘|求职|校招|薪资|薪酬|毕业生|job|hiring|employment|salary|recruit|graduate',
            r'计算机|软件|程序员|开发者|computer|software|developer|programmer',
            r'人工智能|大模型|\bAI\b|LLM|machine learning',
            r'论文|研究|paper|research|arxiv', r'价格|费用|成本|pricing|price|cost',
            r'错误|报错|异常|error|exception|bug', r'教程|文档|用法|tutorial|documentation|guide']

# Task subjects with bilingual aliases. Unrecognized subjects still go through
# claim-level review; the absence of a lexical match alone is not a fact check.
SUBJECTS = (
    (r'计算机|\bcomput(?:er|ing)\b', r'计算机|电脑|软件|硬件|处理器|操作系统|编程|程序员|算法|数据库|人工智能|计算架构|\b(?:comput(?:er|ing)|software|hardware|programming|processor|cpu|gpu|algorithm|database)\w*\b'),
    (r'人工智能|机器学习|machine learning', r'人工智能|机器学习|深度学习|神经网络|大模型|artificial intelligence|machine learning|neural network|\b(?:AI|LLM)\b'),
)


def subject_matches(task, content):
    if not task:
        return True
    # A passage may name a narrower technical object (e.g. "deque") without
    # repeating the document's broad Chinese subject. URLs and file names
    # are never topic evidence.
    from intelligence.requirements import explicit_title
    clean_task = re.sub(r'https?://\S+|[\w.-]+\.(?:docx|pdf|md|xlsx)\b', ' ', task, flags=re.I)
    subjects = [aliases for subject, aliases in SUBJECTS if re.search(subject, task, re.I)]
    if subjects:
        identifiers = set(re.findall(r'[a-z][a-z0-9_+]{2,}', clean_task.casefold()))
        identifiers.difference_update({'word', 'excel', 'docx', 'xlsx', 'pdf', 'report', 'write', 'about', 'computer',
                                      'science', 'please', 'with', 'article', 'document', 'sources', 'the', 'and', 'for'})
        return any(re.search(aliases, content, re.I) for aliases in subjects) or bool(
            identifiers.intersection(re.findall(r'[a-z][a-z0-9_+]{2,}', content.casefold())))
    from research.store import terms
    title = explicit_title(task)
    if not title:
        match = re.search(r'关于\s*([^，。！？\n]{2,64}?)(?:的(?:文档|文章|报告|论文)|[，。！？\n]|$)', task)
        title = match[1] if match else ''
    focus = re.sub(r'20\d{2}年?|最新|现状|分析|相关|情况|研究|报告|介绍|发展|行业|调查', ' ', title)
    anchors = {t for t in terms(focus) if len(t) >= 2 and not t.isdecimal()}
    return not anchors or bool(anchors.intersection(terms(content)))


def filter_leads(task, value):
    """Keep possible search directions separate from on-topic article candidates."""
    if not task or not (value.get('items') or value.get('uncertain_items')):
        return
    definite, possible = [], []
    aspects = [p for p in CONCEPTS[:5] if re.search(p, task, re.I)]
    for field, bucket in (('items', definite), ('uncertain_items', possible)):
        for row in value.get(field, []):
            text = clean(row.get('title', '') + ' ' + row.get('snippet', ''))
            if subject_matches(task, text):
                bucket.append(row)
            elif any(re.search(p, text, re.I) for p in aspects if p != CONCEPTS[3]):
                possible.append(row)
            else:
                value['rejected_count'] = value.get('rejected_count', 0) + 1
    value.update(items=definite, uncertain_items=possible,
                 status='ok' if definite else 'uncertain' if possible else 'no_relevant_results')


def clean(text):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', str(text)))).strip()


def url_key(url):
    try:
        parts = urlsplit(url)
    except (ValueError, TypeError):
        return str(url)
    return urlunsplit((parts.scheme.lower(), parts.netloc.lower(), parts.path.rstrip('/'), parts.query, ''))


def assess(query, rows):
    groups = [p for p in CONCEPTS if re.search(p, query, re.I)]
    words = re.findall(r'[a-zA-Z][a-zA-Z0-9_+.-]{2,}|[\u4e00-\u9fff]{2,}', query)
    grams = {w.lower() for w in words if w.isascii()}
    identifiers = set()
    if re.search(r'[\u4e00-\u9fff]', query):
        identifiers = {w for w in grams if not any(re.fullmatch(p, w, re.I) for p in CONCEPTS)}
    for w in words:
        if not w.isascii():
            grams.update(w[i:i+2] for i in range(len(w)-1))
    accepted, uncertain, rejected = [], [], []
    for raw in rows:
        row = {**raw, 'title': clean(raw.get('title', '')), 'snippet': clean(raw.get('snippet', ''))}
        text = (row['title'] + ' ' + row['snippet']).lower()
        hits = sum(bool(re.search(p, text, re.I)) for p in groups)
        overlap = sum(g in text for g in grams)
        # Employment queries must actually mention employment, not just the year/computer.
        missing_core = bool(groups and groups[0] == CONCEPTS[0] and not re.search(CONCEPTS[0], text, re.I))
        if missing_core or (groups and hits == 0) or (not groups and grams and overlap == 0):
            rejected.append(row)
        elif identifiers and sum(w in text for w in identifiers) < min(2, len(identifiers)):
            uncertain.append(row)
        elif (groups and hits == len(groups)) or (not groups and overlap >= min(2, len(grams))):
            accepted.append(row)
        else:
            uncertain.append(row)
    return {'items': accepted, 'uncertain_items': uncertain, 'rejected_count': len(rejected),
            'status': 'ok' if accepted else 'uncertain' if uncertain else 'no_relevant_results',
            'assessment': 'lexical_relevance_only'}


class SearchProgress:
    def __init__(self, max_searches=6, max_stalled=2):
        self.max_searches, self.max_stalled = max_searches, max_stalled
        self.calls = self.stalled = 0
        self.seen = set()
        self.last = {}

    @property
    def stopped(self):
        return self.calls >= self.max_searches or self.stalled >= self.max_stalled

    def blocked(self):
        return {'status': 'search_stopped', 'items': [], 'search_calls': self.calls,
                'stalled_searches': self.stalled,
                'instruction': '本轮搜索没有新增有效来源或达到搜索额度，停止同策略重试。可读取已知来源；证据仍不足时明确限制，不编造事实。'}

    def observe(self, value):
        self.calls += 1
        rows = value.get('items', []) if isinstance(value, dict) else value if isinstance(value, list) else []
        current = {url_key(r.get('url', '')) for r in rows if r.get('url')}
        new = current - self.seen
        self.stalled = 0 if new else self.stalled + 1
        self.seen.update(current)
        self.last = {'search_calls': self.calls, 'new_sources': len(new), 'stalled_searches': self.stalled,
                     'stop_search': self.stopped,
                     'result_fingerprint': hashlib.sha256('\n'.join(sorted(current)).encode()).hexdigest()[:16]}
        return self.last


class PageProgress:
    """Bound document source lookups independently of search calls."""
    def __init__(self, max_fetches=6, max_stalled=3):
        self.max_fetches, self.max_stalled = max_fetches, max_stalled
        self.calls = self.stalled = 0
        self.urls, self.contents = set(), set()

    @property
    def stopped(self):
        return self.calls >= self.max_fetches or self.stalled >= self.max_stalled

    def duplicate(self, url):
        return url_key(url) in self.urls

    def observe(self, url, result):
        value = result.get('result', result) if isinstance(result, dict) else result
        self.calls += 1
        self.urls.add(url_key(url))
        content = (value.get('content', '') if value.get('status') == 'ok' and value.get('kind') == 'web_original' else '') if isinstance(value, dict) else re.sub(r'^\[https?://[^\n]+\]\s*', '', value) if isinstance(value, str) else ''
        digest = hashlib.sha256(content.encode()).hexdigest()
        valid = len(content) >= 100 and not content.startswith('抓取失败') and not access_challenge(content)
        progress = valid and digest not in self.contents
        if valid:
            self.contents.add(digest)
        self.stalled = 0 if progress else self.stalled + 1
        return self.public()

    def public(self):
        return {'fetch_calls': self.calls, 'stalled_fetches': self.stalled,
                'remaining_fetches': max(0, self.max_fetches-self.calls), 'stop_fetch': self.stopped}
