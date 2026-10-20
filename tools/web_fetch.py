#!/usr/bin/env python3
"""Web page fetching tool — read web content with multiple backends."""
import urllib.request
import urllib.error
import re
import time
import html as html_lib
from urllib.parse import urlsplit
from intelligence.web_sources import access_challenge
from .registry import register_tool

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"
TIMEOUT = 20
FETCH_SECONDS = 20


def _try_urllib(url: str, timeout: int = TIMEOUT) -> str | None:
    """Try fetching via urllib. Returns text or None on failure."""
    try:
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            content_type = resp.headers.get("Content-Type", "")
            raw = resp.read(2_000_000)
        charset = "utf-8"
        for part in content_type.split(";"):
            if "charset" in part.lower():
                charset = part.split("=")[-1].strip()
                break
        return {'raw': raw.decode(charset, errors="replace"), 'url': resp.url,
                'truncated': len(raw) >= 2_000_000}
    except urllib.error.HTTPError as e:
        if e.code in (403, 503, 429):
            return None  # blocked → fallback
        return None
    except Exception:
        return None


def _try_requests(url: str, timeout: int = TIMEOUT) -> str | None:
    """Try fetching via requests library."""
    try:
        import requests
        r = requests.get(url, timeout=timeout, headers={"User-Agent": UA}, allow_redirects=True)
        if r.status_code == 200 and len(r.text) > 100:
            return {'raw': r.text[:2_000_000], 'url': r.url, 'truncated': len(r.text) > 2_000_000}
    except Exception:
        pass
    return None


def _try_httpx(url: str, timeout: int = TIMEOUT) -> str | None:
    """Try fetching via httpx."""
    try:
        import httpx
        r = httpx.get(url, timeout=timeout, follow_redirects=True,
                      headers={"User-Agent": UA})
        if r.status_code == 200 and len(r.text) > 100:
            return {'raw': r.text[:2_000_000], 'url': str(r.url), 'truncated': len(r.text) > 2_000_000}
    except Exception:
        pass
    return None


def _try_scrapling(url: str, timeout: int = TIMEOUT) -> str | None:
    """Optional transport; preserve raw HTML so access challenges stay detectable."""
    try:
        from scrapling.fetchers import Fetcher
        # impersonate=chrome: curl_cffi 模拟 Chrome TLS/JA3 指纹，过 B站等指纹拦截站（2026-09-10 根因修复）
        page = Fetcher.get(url, timeout=timeout, impersonate="chrome")
        if page and page.status == 200:
            if hasattr(page, 'body') and page.body:
                raw = page.body
                if isinstance(raw, bytes):
                    raw = raw.decode("utf-8", errors="replace")
                return {'raw': raw[:2_000_000], 'url': str(getattr(page, 'url', url)), 'truncated': len(raw) > 2_000_000}
            if hasattr(page, 'html_content') and page.html_content:
                return {'raw': page.html_content[:2_000_000], 'url': str(getattr(page, 'url', url)), 'truncated': len(page.html_content) > 2_000_000}
        return None
    except Exception:
        return None


def _html_to_text(html: str) -> str:
    """Preserve article text and paragraph boundaries, not just the first screen."""
    text = re.sub(r'<(script|style|nav|noscript|footer)\b[^>]*>.*?</\1>', '', html, flags=re.S | re.I)
    body = re.search(r'<(article|main)\b[^>]*>(.*?)</\1>', text, flags=re.S | re.I)
    if body and len(re.sub(r'<[^>]+>', '', body[2]).strip()) >= 200:
        text = body[2]
    text = re.sub(r'</(?:p|div|h[1-6]|li|tr|section)>|<br\s*/?>', '\n', text, flags=re.I)
    text = html_lib.unescape(re.sub(r'<[^>]+>', ' ', text))
    return '\n'.join(re.sub(r'\s+', ' ', line).strip() for line in text.splitlines() if line.strip())


@register_tool(
    name="web_fetch",
    description="读取已知文章/文档 URL 的网页文本。访问受限会返回失败原因；验证码页、搜索摘要不作为原文。不要猜测文章地址或用此工具绕过已停止的搜索。",
    parameters={
        "type": "object",
        "properties": {
            "url": {"type": "string", "description": "要读取的网页URL"}
        },
        "required": ["url"]
    }
)
def web_fetch(url: str):
    """Fetch a web page — httpx → requests → urllib → Scrapling fallback chain."""
    try:
        parsed = urlsplit(url)
    except (ValueError, TypeError):
        return {'status': 'invalid_url', 'content': '', 'error': 'URL 格式无效'}
    if parsed.scheme not in ('http', 'https') or not parsed.hostname or parsed.username or parsed.password:
        return {'status': 'invalid_url', 'url': url, 'content': '', 'error': '只支持无内嵌账号的 HTTP(S) URL'}
    deadline = time.monotonic() + FETCH_SECONDS
    for fetch in (_try_httpx, _try_requests, _try_urllib, _try_scrapling):
        remaining = deadline - time.monotonic()
        if remaining < .2:
            break
        raw = fetch(url, timeout=min(TIMEOUT, remaining))
        if raw is None:
            continue
        transport = raw if isinstance(raw, dict) else {'raw': raw, 'url': url}
        raw = transport['raw']
        if access_challenge(raw):
            return {'status': 'access_challenge', 'url': transport.get('url', url), 'requested_url': url,
                    'content': '', 'error': '站点要求验证码/人工验证，未获取原文；不再重试该验证页'}
        from intelligence.web_sources import search_index
        if search_index(transport.get('url', url)):
            return {'status': 'search_index', 'url': transport.get('url', url), 'content': '',
                    'error': '实际跳转到搜索结果页，摘要不是原文'}
        text = _html_to_text(raw)
        if len(text) > 80:
            title = re.search(r'<title\b[^>]*>(.*?)</title>', raw, re.S | re.I)
            return {'status': 'ok', 'kind': 'web_original', 'url': transport.get('url', url),
                    'requested_url': url, 'title': _html_to_text(title[1])[:300] if title else '',
                    'content': text[:60000], 'total_chars': len(text),
                    'truncated': bool(transport.get('truncated') or len(text) > 60000),
                    'retrieved_at': time.time(), 'scope': '实际读取的网页文本，不保证覆盖全文或内容真实'}

    # All failed
    return {'status': 'unavailable', 'url': url, 'content': '',
            'error': '读取时间额度内未获取有效正文；只说明本轮访问结果，不推断资料不存在'}
