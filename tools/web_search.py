#!/usr/bin/env python3
"""Web search — pluggable engine registry (Bing → DuckDuckGo), free tier only.

Hermes-style lessons applied (no paid APIs):
- engine registry instead of hardcoded if/else chain
- TTL cache + in-flight de-dup (identical concurrent queries share one request)
- honest failure: distinguish "no results" from "all engines failed"
"""
import base64, copy, json, re, threading, time, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from concurrent.futures import Future, TimeoutError as FutureTimeout
from intelligence.search_quality import clean, assess, filter_leads
from intelligence.web_sources import access_challenge
from .registry import register_tool
from . import search_providers

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
BING_CDN_DOMAINS = ("r.bing.com", "th.bing.com", "www.bing.com")
TIMEOUT = 3
SEARCH_SECONDS = 14
CACHE_TTL = 600          # seconds, same query within TTL returns cached
MAX_RESULTS_CAP = 10     # HTML scraping: beyond ~10 the value drops sharply
RESULT_BUCKETS = (5, 10)  # snap max_results to sensible buckets

# ---------------------------------------------------------------- fetch

def _fetch(url: str, timeout: int = TIMEOUT) -> str | None:
    """One bounded transport attempt per engine; fallback happens across engines."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=max(.2, timeout)) as resp:
            raw = resp.read(1_500_000).decode("utf-8", errors="replace")
        if raw and len(raw) > 100:
            return raw
    except Exception as error:
        raise OSError(type(error).__name__) from None
    return None

# ---------------------------------------------------------------- extractors

def _clean_text(s: str) -> str:
    return clean(s)

def _is_bing_cdn(url: str) -> bool:
    """Check if URL is Bing's own CDN / favicon / tracking."""
    return (urllib.parse.urlsplit(url).hostname or '').lower() in BING_CDN_DOMAINS


def _destination(url):
    """Decode search redirects before rejecting engine-internal navigation links."""
    url = __import__('html').unescape(url)
    parsed = urllib.parse.urlsplit(url)
    params = urllib.parse.parse_qs(parsed.query)
    if params.get('uddg'):
        return params['uddg'][0]
    if parsed.hostname and parsed.hostname.endswith('bing.com') and params.get('u'):
        raw = params['u'][0]
        if raw.startswith('a1'):
            try:
                return base64.urlsafe_b64decode(raw[2:] + '=' * (-len(raw[2:]) % 4)).decode()
            except (ValueError, UnicodeError):
                pass
    return url

def _extract_bing(html: str, n: int) -> list:
    """Extract up to n search results from Bing HTML."""
    out = []
    for m in re.finditer(r'<li class="b_algo".*?</li>', html, re.DOTALL):
        block = m.group()
        h2_m = re.search(r'<h2[^>]*>(.*?)</h2>', block, re.DOTALL)
        if not h2_m:
            continue
        link_m = re.search(r'<a\s+[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', h2_m.group(1), re.DOTALL)
        if not link_m:
            continue
        url = _destination(link_m.group(1))
        title = _clean_text(link_m.group(2))
        if _is_bing_cdn(url) or not title or len(title) < 3:
            continue
        snip = ""
        cap_m = re.search(r'<div class="b_caption"[^>]*>(.*?)</div>', block, re.DOTALL)
        if cap_m:
            p_m = re.search(r'<p[^>]*>(.*?)</p>', cap_m.group(1), re.DOTALL)
            if p_m:
                snip = _clean_text(p_m.group(1))
        out.append({"title": title, "url": url, "snippet": snip})
        if len(out) >= n:
            break
    return out

def _extract_ddg(html: str, n: int) -> list:
    """Extract up to n search results from DuckDuckGo HTML."""
    out = []
    for u, t, s in re.findall(
            r'class="result__body".*?class="result__title".*?href="(.*?)".*?>(.*?)</a>.*?class="result__snippet".*?>(.*?)</',
            html, re.DOTALL)[:n]:
        title = _clean_text(t)
        snippet = _clean_text(s)
        if title and u:
            out.append({"title": title, "url": _destination(u), "snippet": snippet})
    return out

def _extract_ddg_lite(html: str, n: int) -> list:
    """Extract from lite.duckduckgo.com (plain table layout)."""
    out = []
    for m in re.finditer(r"<a rel=\"nofollow\" href=\"(https?://[^\"]+)\"[^>]*>(.*?)</a>", html, re.DOTALL):
        url, title = _destination(m.group(1)), _clean_text(m.group(2))
        if not title or _is_bing_cdn(url):
            continue
        out.append({"title": title, "url": url, "snippet": ""})
        if len(out) >= n:
            break
    return out

def _extract_generic(html: str, n: int) -> list:
    """Generic fallback: any <a> tag with a URL."""
    out = []
    seen = set()
    for u, t in re.findall(r'<a\s+href="(https?://[^"]+)"[^>]*>(.*?)</a>', html, re.DOTALL):
        u = _destination(u)
        ct = _clean_text(t)
        if ct and u not in seen and len(ct) > 5 and not _is_bing_cdn(u) and '.css' not in u:
            seen.add(u)
            out.append({"title": ct, "url": u, "snippet": ""})
            if len(out) >= n:
                break
    return out

# ---------------------------------------------------------------- engine registry
# Each engine: dict(build=url_builder, extract=list of (extractor, label) tried in order)

def _url_bing(q: str, n: int) -> str:
    market = 'zh-CN' if re.search(r'[\u3400-\u9fff]', q) else 'en-US'
    return f"https://www.bing.com/search?q={urllib.parse.quote(q)}&count={n}&mkt={market}"

def _url_ddg(q: str, n: int) -> str:
    return f"https://html.duckduckgo.com/html/?q={urllib.parse.quote(q)}"

def _url_ddg_lite(q: str, n: int) -> str:
    return f"https://lite.duckduckgo.com/lite/?q={urllib.parse.quote(q)}"


def _extract_rss(raw, n):
    if re.search(r'<!\s*(DOCTYPE|ENTITY)\b', raw, re.I):
        return []
    try:
        root = ET.fromstring(raw)
        return [{'title': clean(i.findtext('title', '')), 'url': i.findtext('link', ''),
                 'snippet': clean(i.findtext('description', ''))} for i in root.findall('.//item')[:n]
                if i.findtext('link', '').startswith(('http://', 'https://'))]
    except ET.ParseError:
        return []


def _extract_sogou(raw, n):
    """Keep result titles and clickable article URLs, never navigation links."""
    headings = list(re.finditer(r'<h3\b[^>]*class="[^"]*vr-title[^\"]*"[^>]*>.*?</h3>', raw, re.S | re.I))
    rows = []
    for i, heading in enumerate(headings):
        link = re.search(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', heading.group(), re.S | re.I)
        if not link:
            continue
        url = urllib.parse.urljoin('https://www.sogou.com/', __import__('html').unescape(link[1]))
        if urllib.parse.urlsplit(url).scheme not in ('http', 'https'):
            continue
        title = _clean_text(link[2])
        end = min(headings[i+1].start() if i+1 < len(headings) else len(raw), heading.end()+2000)
        snippet = re.sub(r'<script\b[^>]*>.*?</script>', '', raw[heading.end():end], flags=re.S | re.I)
        if title:
            rows.append({'title': title, 'url': url, 'snippet': _clean_text(snippet)[:350]})
        if len(rows) >= n:
            break
    return rows

_ENGINES = {
    "bing": {"build": _url_bing,
             "extract": [(_extract_bing, "bing")]},
    "ddg": {"build": _url_ddg,
            "extract": [(_extract_ddg, "ddg")]},
    "ddg-lite": {"build": _url_ddg_lite,
                 "extract": [(_extract_ddg_lite, "ddg-lite")]},
    "bing-rss": {"build": lambda q, n: _url_bing(q, n) + '&format=rss',
                 "extract": [(_extract_rss, 'rss')]},
    'sogou': {'build': lambda q, n: 'https://www.sogou.com/web?query='+urllib.parse.quote(q),
              'extract': [(_extract_sogou, 'sogou')]},
}

ENGINE_ORDER = ("bing", "bing-rss", "sogou", "ddg", "ddg-lite")

def _search_one(engine: str, q: str, n: int, timeout=TIMEOUT):
    """Run one engine. Returns (results|None, error_reason|None)."""
    spec = _ENGINES[engine]
    try:
        html = _fetch(spec["build"](q, n), timeout=timeout)
    except OSError as error:
        return None, 'transport_error: ' + str(error)
    if not html:
        return None, "fetch failed / blocked"
    if access_challenge(html):
        return None, "access_challenge: search provider requires human verification"
    for extractor, label in spec["extract"]:
        results = extractor(html, n)
        if results:
            return results, None
    return None, "page fetched but no results parsed"

# ---------------------------------------------------------------- cache + single-flight

_cache: dict[str, tuple[float, dict]] = {}
_cache_lock = threading.Lock()
_inflight: dict[str, Future] = {}
_inflight_guard = threading.Lock()
_cooldowns = {}
_cooldown_lock = threading.Lock()


def _cooldown(key, reason=None):
    with _cooldown_lock:
        now = time.monotonic()
        if reason is not None:
            _cooldowns[key] = now + (300 if 'access_challenge' in reason or 'http_429' in reason else 30)
        expires = _cooldowns.get(key, 0)
        if expires <= now:
            _cooldowns.pop(key, None)
        return max(0, round(expires-now, 1))

def _cache_key(q: str, n: int) -> str:
    return f"{q.strip().lower()}|{n}"

def _cache_get(key: str):
    with _cache_lock:
        hit = _cache.get(key)
        ttl = CACHE_TTL if hit and hit[1].get('status') == 'ok' else 10
        if hit and time.monotonic() - hit[0] < ttl:
            return copy.deepcopy(hit[1])
        if hit:
            del _cache[key]
    return None

def _cache_put(key: str, results: dict):
    with _cache_lock:
        if len(_cache) >= 256:
            _cache.pop(next(iter(_cache)), None)
        _cache[key] = (time.monotonic(), copy.deepcopy(results))

def _run_single_flight(key: str, fn):
    """Share success AND failure; followers never launch a retry storm."""
    with _inflight_guard:
        pending = _inflight.get(key)
        holder = pending is None
        if holder:
            pending = _inflight[key] = Future()
    if not holder:
        try:
            return copy.deepcopy(pending.result(timeout=SEARCH_SECONDS+2))
        except FutureTimeout:
            return {'status': 'unavailable', 'items': [], 'uncertain_items': [], 'attempts': [],
                    'instruction': '共享搜索尚未完成，未重复启动同一网络请求'}
    try:
        # A prior leader may have finished between the caller's cache check and
        # acquisition of this flight. Recheck before making another network call.
        result = _cache_get(key)
        if result is None:
            result = fn()
            _cache_put(key, result)
        pending.set_result(copy.deepcopy(result))
        return result
    except BaseException as error:
        pending.set_exception(error)
        raise
    finally:
        with _inflight_guard:
            if _inflight.get(key) is pending:
                _inflight.pop(key, None)

# ---------------------------------------------------------------- main tool

def _snap_results(n: int) -> int:
    n = max(1, min(int(n or 5), MAX_RESULTS_CAP))
    for b in RESULT_BUCKETS:
        if n <= b:
            return b
    return n

@register_tool(
    name="web_search",
    description="搜索互联网获取最新信息。对无关结果自动更换引擎，返回 items、相关性提示和各引擎诊断。no_relevant_results/uncertain 不代表已获得事实依据。",
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "搜索关键词"},
            "max_results": {"type": "integer", "description": "返回数量 (默认5)", "default": 5}
        },
        "required": ["query"]
    }
)
def web_search(query: str, max_results: int = 5):
    """Return article leads and per-engine diagnostics."""
    if not isinstance(query, str) or not query.strip() or len(query) > 1000:
        return {'status': 'invalid_query', 'items': [], 'error': '搜索词须为 1 到 1000 字符'}
    n = _snap_results(max_results)
    config_error = None
    try:
        config = search_providers.configuration()
    except (ValueError, OSError, TypeError):
        config = {'provider': 'builtin', 'fallback': True}
        config_error = 'invalid_search_config'
    config_id = search_providers.identity(config)
    from tools.execution_policy import current
    policy = current()
    task = policy.text if policy and policy.requirements.document else ''
    from intelligence.runtime import current as current_turn
    turn = current_turn()
    search_query = query
    if turn and task and 'site:' not in query.lower():
        failed_hosts = {urllib.parse.urlsplit(f['url']).hostname for f in turn.evidence_review.ledger.failures
                        if f['status'] in {'unavailable', 'access_challenge'}}
        for host in sorted(h for h in failed_hosts if h and re.fullmatch(r'[a-zA-Z0-9.-]+', h))[:3]:
            search_query += ' -site:' + host
    key = config_id + ':' + _cache_key(search_query + '\n' + task if task else search_query, n)

    hit = _cache_get(key)
    if hit is not None:
        return hit

    def _run():
        tried, uncertain = [], []
        if config_error:
            tried.append({'engine': 'configured', 'status': config_error, 'result_count': 0})
        started = time.monotonic()
        engines = ([config['provider']] if config['provider'] != 'builtin' else []) + (list(ENGINE_ORDER) if config.get('fallback') or config['provider'] == 'builtin' else [])
        for engine in engines:
            remaining = SEARCH_SECONDS - (time.monotonic()-started)
            if remaining < .2:
                tried.append({'engine': engine, 'status': 'search_deadline', 'reason': '本次搜索达到时间额度', 'result_count': 0})
                break
            health_key = config_id + ':' + engine
            cooldown = _cooldown(health_key)
            if cooldown:
                tried.append({'engine': engine, 'status': 'cooldown', 'retry_after_seconds': cooldown, 'result_count': 0})
                continue
            if engine == config['provider'] and engine != 'builtin':
                results, reason = search_providers.search(config, search_query, n, min(6, remaining))
            else:
                results, reason = _search_one(engine, search_query, n, timeout=min(TIMEOUT, remaining))
            if reason:
                _cooldown(health_key, reason)
            candidates = results or []
            judged = assess(query, candidates)
            filter_leads(task, judged)
            tried.append({'engine': engine, 'status': judged['status'] if results else 'fetch_or_parse_failed',
                          'reason': reason, 'result_count': len(results or []), 'rejected_count': judged['rejected_count']})
            if judged['items']:
                return {**judged, 'engine': engine, 'query': query, 'attempts': tried, 'kind': 'search_hints',
                        'instruction': '相关性仅为线索筛选，摘要不是事实依据；请读取文章原文或已导入资料'}
            uncertain.extend(judged['uncertain_items'])
        return {'status': 'uncertain' if uncertain else 'no_relevant_results' if any(t['result_count'] for t in tried) else 'unavailable',
                'query': query, 'items': [], 'uncertain_items': uncertain[:n], 'attempts': tried,
                'instruction': '没有获得可确认相关的结果。换来源或缩小问题；不得将百科定义或年份页面作为业务事实证据。'}

    return _run_single_flight(key, _run)
