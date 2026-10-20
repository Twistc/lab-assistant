"""Recognize search indexes and access challenges without treating them as evidence."""
import re
from urllib.parse import urlsplit


def search_index(url):
    try:
        parsed = urlsplit(url)
    except (ValueError, TypeError):
        return False
    host = (parsed.hostname or '').lower()
    return bool(
        host in {'www.sogou.com', 'sogou.com', 'weixin.sogou.com'} and parsed.path in {'/web', '/weixin'}
        or host in {'www.bing.com', 'cn.bing.com', 'www.baidu.com', 'baidu.com', 'duckduckgo.com',
                    'html.duckduckgo.com', 'lite.duckduckgo.com'}
        and parsed.path in {'/search', '/s', '/html/', '/lite/', '/'})


def access_challenge(raw):
    # Use page-specific markers; an article merely mentioning CAPTCHA is valid.
    return bool(re.search(r'SourceVerifyCode|id=["\']seccodeForm["\']|id=["\']challenge-form["\']|'
                          r'<title[^>]*>\s*(?:Just a moment|Access Denied|验证中心|安全验证)', raw, re.I)
                or '此验证码用于确认这些请求是您的正常行为而不是自动程序发出的' in raw)
