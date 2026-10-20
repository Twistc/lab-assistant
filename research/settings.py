"""Validated research configuration writes shared with the chat model settings."""
import json
import re
import urllib.parse

from config_files import save_json_files

LIMITS = {'max_model_calls': (2, 40), 'max_total_tokens': (1000, 250000),
          'max_seconds': (10, 3600), 'context_chars': (3000, 80000),
          'tool_keep_recent': (0, 10), 'max_rework_rounds': (0, 2)}


def save_settings(root, data):
    # Validate all input before importing/invalidating the runtime or writing files.
    patch = {}
    for name, (low, high) in LIMITS.items():
        if name not in data:
            continue
        value = data[name]
        if isinstance(value, bool) or not isinstance(value, (int, str)) or not re.fullmatch(r'[+-]?\d+', str(value).strip()):
            raise ValueError(name + ' 必须是整数')
        value = int(value)
        if not low <= value <= high:
            raise ValueError(f'{name} 必须在 {low} 到 {high} 之间')
        patch[name] = value
    for name in ('model', 'base_url', 'api_key'):
        if name in data and not isinstance(data[name], str):
            raise ValueError(name + ' 必须是文本')
    import server
    with server._config_lock:
        config_path, settings_path = root / 'model_config.json', root / 'lab_config.json'
        config = json.loads(config_path.read_text(encoding='utf-8')) if config_path.exists() else {}
        settings = json.loads(settings_path.read_text(encoding='utf-8')) if settings_path.exists() else {}
        if not isinstance(config, dict) or not isinstance(settings, dict):
            raise ValueError('配置文件必须是 JSON 对象')
        for name in ('model', 'base_url', 'api_key'):
            if data.get(name, '').strip():
                config[name] = data[name].strip()
        config.setdefault('provider', 'deepseek')
        config.setdefault('thinking', 'disabled')
        url = urllib.parse.urlparse(config.get('base_url', ''))
        if url.scheme not in ('http', 'https') or not url.hostname:
            raise ValueError('Base URL 必须是完整的 HTTP 或 HTTPS 地址')
        settings.update(patch)
        save_json_files({config_path: config, settings_path: settings})
        server._model_config = None
    return {'saved': True, 'configured': bool(config.get('api_key'))}
