"""Optional structured search transports. Credentials never enter tool results."""
import hashlib
import json
import os
from pathlib import Path
import urllib.error
import urllib.parse
import urllib.request


def configuration():
    path = Path(__file__).resolve().parents[1] / 'search_config.json'
    value = json.loads(path.read_text(encoding='utf-8-sig')) if path.exists() else {}
    if not isinstance(value, dict):
        raise ValueError('搜索配置必须是对象')
    provider = value.get('provider', 'builtin')
    if provider not in {'builtin', 'tavily', 'searxng'}:
        raise ValueError('未知搜索接口类型')
    endpoint = value.get('base_url') or ('https://api.tavily.com' if provider == 'tavily' else '')
    if not isinstance(endpoint, str):
        raise ValueError('搜索地址必须是字符串')
    if provider != 'builtin':
        parsed = urllib.parse.urlsplit(endpoint)
        if parsed.scheme not in {'https', 'http'} or not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment:
            raise ValueError('搜索接口需要无账号和查询参数的 HTTP(S) 地址')
    key = value.get('api_key') or os.environ.get(value.get('api_key_env') or 'LAB_SEARCH_API_KEY', '')
    if not isinstance(key, str):
        raise ValueError('搜索凭据格式错误')
    return {'provider': provider, 'endpoint': endpoint.rstrip('/'), 'key': key,
            'fallback': value.get('fallback', True) is True}


def identity(config):
    return hashlib.sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()[:16]


def search(config, query, n, timeout):
    provider, endpoint = config['provider'], config['endpoint']
    if provider == 'tavily':
        if not config['key']:
            return None, 'not_configured: search API key missing'
        payload = {'query': query, 'max_results': n, 'include_answer': False, 'include_raw_content': False}
        request = urllib.request.Request(endpoint+'/search', data=json.dumps(payload).encode(),
            headers={'Authorization': 'Bearer '+config['key'], 'Content-Type': 'application/json'})
    elif provider == 'searxng':
        request = urllib.request.Request(endpoint+'/search?'+urllib.parse.urlencode({'q': query, 'format': 'json'}),
            headers={'Accept': 'application/json', **({'Authorization': 'Bearer '+config['key']} if config['key'] else {})})
    else:
        return None, 'not_configured'
    try:
        with urllib.request.urlopen(request, timeout=max(.2, timeout)) as response:
            raw = response.read(1_000_001)
        if len(raw) > 1_000_000:
            return None, 'response_too_large'
        value = json.loads(raw)
        rows = value.get('results') if isinstance(value, dict) else None
        if not isinstance(rows, list):
            return None, 'invalid_response'
        result = []
        for row in rows:
            if not isinstance(row, dict):
                continue
            url = row.get('url', '')
            if isinstance(url, str) and urllib.parse.urlsplit(url).scheme in {'http','https'}:
                result.append({'url': url, 'title': str(row.get('title', ''))[:500],
                               'snippet': str(row.get('content', ''))[:1800]})
        return result[:n], None
    except urllib.error.HTTPError as error:
        return None, 'http_'+str(error.code)
    except (OSError, ValueError):
        return None, 'transport_or_response_error'
