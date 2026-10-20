"""Ground text constraints in quoted requirements, separating goals from rules.

This is a conservative parser, not a general semantic understanding claim.
Unrecognized constraints remain visible advice and cannot force file rewrites.
"""
import re

NUM = r"(?:[0-9]+|[零〇一二两三四五六七八九十百千万]+)"
UNIT = r"(?:个\s*)?(?:非空白字符|字符|汉字|字|段落|段|characters?|chars|paragraphs?)"
SCALAR = re.compile(rf"(?P<n>{NUM})\s*(?P<u>{UNIT})", re.I)
RANGE = re.compile(rf"(?P<a>{NUM})\s*(?:到|至|[-~～—])\s*(?P<b>{NUM})\s*(?P<u>{UNIT})", re.I)
TEXT_BOUNDS = {f"{b}_{u}" for b in ("min", "max") for u in ("chars", "han_chars", "paragraphs")}
# Explicit bound nouns and prohibitive comparators have the same semantics as
# "at least/at most". Keep the match adjacent to the number: mentioning an upper
# bound elsewhere must not turn a later approximate length into a hard rule.
MIN_PREFIX = re.compile(r'(?:至少|不少于|不低于|最少|(?:不得|不能|不要)(?:少于|低于)|下限(?:为|是|设为|设置为)?|at least)\s*[：:]?\s*$', re.I)
MAX_PREFIX = re.compile(r'(?:最多|至多|不超过|不多于|(?:不得|不能|不要)(?:超过|多于)|上限(?:为|是|设为|设置为)?|at most|no more than)\s*[：:]?\s*$', re.I)
NEGATED_BOUND = re.compile(r'(?:不要|不必|无需|无须|不用|不需要|不要求|不设置|不设|没有|取消)(?:把|将|再|按|严格|必须|要求|设置|指定|限制|字数|上限|下限|固定|为|是|设|标准|控制|在|长度|的|\s|[：:])*$')


def integer(value):
    if value.isascii() and value.isdigit():
        return int(value)
    digits = dict(zip("零〇一二两三四五六七八九", (0,0,1,2,2,3,4,5,6,7,8,9)))
    if not any(c in value for c in "十百千万"):
        return int(''.join(str(digits[c]) for c in value))
    total = section = number = 0
    for char in value:
        if char in digits:
            number = digits[char]
        elif char == '万':
            total += (section + number) * 10000; section = number = 0
        else:
            section += (number or 1) * {'十':10,'百':100,'千':1000}[char]; number = 0
    return total + section + number


def unit_name(unit):
    if re.search(r'段|paragraph', unit, re.I): return 'paragraphs'
    return 'han_chars' if '汉字' in unit else 'chars'


def parsed_requirements(source):
    hard, goals, ranges = {}, [], []
    def add(key, number):
        if key in hard:
            hard[key] = max(hard[key],number) if key.startswith('min_') else min(hard[key],number)
        else:
            hard[key] = number
    for match in RANGE.finditer(source):
        prefix = source[max(0,match.start()-48):match.start()]
        if NEGATED_BOUND.search(prefix):
            # Suppress the entire range, including its trailing scalar/suffix.
            ranges.append(match.span())
            continue
        if re.search(r'约|左右|大概|about|roughly', prefix, re.I):
            continue
        unit = unit_name(match['u'])
        add('min_'+unit,integer(match['a']));add('max_'+unit,integer(match['b']))
        ranges.append(match.span())
    for match in SCALAR.finditer(source):
        if any(a<=match.start()<b for a,b in ranges): continue
        n, unit = integer(match['n']), unit_name(match['u'])
        prefix = source[max(0,match.start()-48):match.start()]
        suffix = source[match.end():match.end()+4]
        minimum, maximum = MIN_PREFIX.search(prefix), MAX_PREFIX.search(prefix)
        qualifier = minimum or maximum
        # "不要超过100字" is a maximum. "不要设置上限为100字" cancels
        # a maximum. Only negation preceding the bound phrase cancels it.
        before = prefix[:qualifier.start()] if qualifier else prefix
        if NEGATED_BOUND.search(before):
            continue
        if minimum or suffix.startswith('以上'):
            add('min_'+unit,n)
        elif maximum or suffix.startswith('以内'):
            add('max_'+unit,n)
        elif re.search(r'(?:恰好|正好|严格(?:为|等于)?|exactly)\s*$',prefix,re.I):
            add('min_'+unit,n);add('max_'+unit,n)
        else:
            goals.append({'target':n,'unit':'unspecified_chars' if match['u']=='字' else unit,'quote':match[0]})
    return hard,goals


def ground(spec, source=None):
    """Only trusted caller-supplied source determines hard text bounds."""
    if not spec['path'].lower().endswith(('.docx','.txt','.md')): return spec
    source = source if source is not None else spec['evidence']
    value = {k:v for k,v in spec.items() if k!='_policy'}
    hard,goals = parsed_requirements(source)
    advisory = [key for key in TEXT_BOUNDS if key in value and hard.get(key)!=value[key]]
    # Topic wording is not an explicit instruction to include an exact string.
    if 'required_text' in value and not (re.search(r'包含|出现|提及|include|contain|mention',source,re.I)
                                      and all(t in source for t in value['required_text'])):
        advisory.append('required_text')
    if 'required_title' in value:
        from intelligence.requirements import explicit_title
        if value['required_title'] != explicit_title(source):
            advisory.append('required_title')
    suggested = {k:value[k] for k in advisory}
    value.update(hard)  # Explicit requirements cannot be weakened by model interpretation.
    advisory = [k for k in advisory if k not in hard]
    value['_policy'] = {'version':1,'advisory_fields':sorted(advisory),'suggested':suggested,'goals':goals}
    return value


def effective(spec):
    advice = set(spec.get('_policy',{}).get('advisory_fields',[]))
    return {k:v for k,v in spec.items() if k!='_policy' and k not in advice}
