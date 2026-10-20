"""Read a complete, stable run snapshot for evaluation/export callers."""
from urllib.parse import parse_qsl, urlencode, urlsplit


def read_run(request, path):
    result = request(path)
    parts = urlsplit(path)
    query = dict(parse_qsl(parts.query))
    query['snapshot'] = result.get('snapshot', 0)
    seen = set()
    while any(p.get('has_more') for p in result.get('pages', {}).values()):
        cursors = tuple(result['pages'][key].get('next_before') for key in ('events', 'traces'))
        if cursors in seen:
            raise ValueError('Run pagination did not advance')
        seen.add(cursors)
        query.update(events_before=cursors[0] or 0, traces_before=cursors[1] or 0)
        page = request(parts.path + '?' + urlencode(query))
        result['events'] = page['events'] + result['events']
        result['traces'] = page['traces'] + result['traces']
        result['trace_events'] = page.get('trace_events', []) + result.get('trace_events', [])
        result['pages'] = page['pages']
    for key in ('events', 'traces'):
        if key in result.get('pages', {}):
            result['pages'][key]['returned'] = len(result[key])
    return result
