"""Bind explicit user text constraints to this turn's deliverable, without an LLM call."""
import re
from pathlib import Path

from intelligence.text_requirements import NUM, integer, parsed_requirements

TEXT_TYPES = {'.docx', '.txt', '.md'}
DOCUMENT_TYPES = TEXT_TYPES | {'.pdf', '.xlsx', '.csv', '.pptx'}


def phase_request(text):
    """Recognize direct user imperatives, including their task objects.

    Inspect current user clauses only. Quoted/code text is data; questions,
    conditional descriptions and explicit holds cannot authorize execution.
    This is a bounded language grammar, not arbitrary semantic inference.
    """
    plain = re.sub(r'```.*?(?:```|$)|`[^`\n]*`|“[^”]*”|「[^」]*」|『[^』]*』|‘[^’]*’|"[^"\n]*"|\'[^\'\n]*\'', ' ', text, flags=re.S)
    plain = re.sub(r'(?m)^\s*>[^\n]*', '', plain)
    planning = bool(re.search(r'(?:先|本轮|这次|现在).{0,8}(?:只|仅).{0,8}(?:规划|计划|建图)(?!书|报告|文档)', plain)
                    and re.search(r'等待|等我|确认后|暂不|再实际', plain))
    prefix = r'^(?:(?:好的?|可以|同意|我确认|确认|那就|那么|现在|本轮|这次|请你?|你|直接|马上|立即|正式|不过|但是|但|我们)\s*)*'
    action = (r'^(?:(?:开始|继续)(?:实际|正式)?(?:执行|完成)|'
              r'(?:按|按照)(?:(?:刚才|刚刚|上面|之前|原来|原有|已有|已经创建|已创建|已经确认)(?:的)?)?'
              r'(?:计划|方案|任务图)(?:开始|继续|实际|直接|正式)?(?:执行|完成)|执行计划|执行|实际完成)')
    execute = cancel = False
    for clause, delimiter in re.findall(r'([^，,。！？!?；;\n]+)([，,。！？!?；;\n]|$)', plain):
        clause = re.sub(prefix, '', clause.strip())
        if re.fullmatch(r'(?:先|暂时)?(?:不要|别|不必|不用|暂不|暂时不|还不|先不)(?:开始|继续|实际)?执行'
                        r'(?:(?:刚才的|这个|这项|任何|当前|上述|剩余)?(?:任务|工作|计划|项目|步骤|节点))?(?:了|吧)?', clause):
            planning = True
        if re.fullmatch(r'(?:取消规划|退出规划模式|结束规划)(?:吧|即可)?', clause):
            cancel = True
        if delimiter in ('?', '？') or re.search(r'是否|能否|什么|如何|怎么|为何|为什么|这句话|的意思|(?:吗|么|呢)$', clause):
            continue
        match = re.match(action, clause)
        if not match:
            continue
        tail = clause[match.end():].strip()
        # Accept ordinary task objects, not arbitrary text after a keyword
        # (e.g. "执行结果在哪里" or "开始执行的前提是...").
        target = (r'(?:一下)?(?:(?:刚才|刚刚|上述|上面|之前|原来|原有|已有|当前|这个|这项|该|全部|所有|剩余|剩下|已创建|已经创建|已规划|已经规划)(?:的)?)*'
                  r'(?:(?:任务图|任务|工作|项目|计划|方案|节点|步骤)|第[一二三四五六七八九十\d]+(?:步|个节点|项任务))?'
                  r'(?:吧|啊|呀|一下|即可|就行|就可以了)?')
        if not re.fullmatch(target, tail):
            continue
        execute = True
    # A contradictory hold in the same message wins over an execution phrase.
    return 'plan' if planning else 'cancel' if cancel else 'execute' if execute else None


def explicit_title(text):
    match = re.search(r'(?:文档|文章|报告|作文)?(?:题目|标题)\s*(?:改为|改成|是|为|叫作|叫)?\s*[：:,，]?\s*(?:[“"《]([^”"》\n]{1,160})[”"》]|([^\n，。；;]{1,160}))', text)
    return (match[1] or match[2]).strip() if match else ''


def explicit_columns(text):
    # A single explicitly enumerated header. Per-sheet schemas belong in
    # delivery_check; guessing which sheets share headers creates false failures.
    lists = re.findall(r'(?:表头|列名)\s*(?:分别)?(?:改为|改成|为|是|包括|包含|[：:])\s*[：:]?\s*([^，,。；;！!？?\n]+)', text)
    if len(lists) != 1 or '、' not in lists[0] or re.search(r'工作表|多张表|[两二三四五\d]+[个张]表', text):
        return []
    names = [part.strip(' “”，\'"《》') for part in lists[0].split('、')]
    return names if len(names) <= 50 and all(re.fullmatch(r'[\w /（）()-]{1,30}', n) for n in names) else []


class Requirements:
    def __init__(self, text):
        self.source = text
        self.hard, self.goals = parsed_requirements(text)
        self.title = explicit_title(text)
        self.columns = explicit_columns(text)
        length_request = bool(self.hard or self.goals)
        written_assignment = bool(re.search(r'作业|论文', text)) and length_request
        mentioned = (bool(re.search(r'文档|报告|文章|作文|短文|计划书|规划书|写.{0,4}篇|字数|word|\.docx\b', text, re.I))
                     or bool(self.title and length_request) or written_assignment)
        explanatory = bool(re.search(r'^(?:请问|请你解释|请告诉我|我想知道)?\s*(?:word\s*(?:是什么|怎么|如何)|如何|怎么|为什么|什么是|what is|how to)', text, re.I))
        action = bool(re.search(r'写|生成|制作|导出|整理|修改|修订|完成|交付|做.{0,3}(?:份|篇)|帮我|给我', text))
        self.workbook = bool(re.search(r'(?:创建|新建|设计|制作|生成|建立|导出|做|给我|交付|create|make|generate|design|build)[^。！？\n，,]{0,36}(?:excel|xlsx|工作簿|电子表格)|(?:excel|xlsx|工作簿|电子表格)[^。！？\n，,]{0,16}(?:模板|template)', text, re.I)) and not explanatory
        self.document = mentioned and (action or bool(self.hard or self.title or self.goals)) and not explanatory
        if self.workbook and not re.search(r'word|docx|\.md\b|正文|文章|文档|论文', text, re.I):
            self.document = False
        self.planning_only = phase_request(text) == 'plan'
        self.format = '.docx' if re.search(r'word|docx', text, re.I) else None
        self.revised_fields = set()
        self.revision = 0

    def update(self, text):
        """Only the caller's newly consumed user message may revise explicit bounds."""
        newer = Requirements(text)
        changed = False
        signal = phase_request(text)
        if signal and self.planning_only != (signal == 'plan'):
            self.planning_only = signal == 'plan'
            changed = True
        for key, value in newer.hard.items():
            self.hard[key] = value
            self.revised_fields.add(key)
            changed = True
        if newer.title:
            self.title = newer.title
            self.revised_fields.add('required_title')
            changed = True
        if newer.format:
            self.format = newer.format
            changed = True
        if newer.columns and (self.workbook or newer.workbook):
            self.columns = newer.columns
            changed = True
        if changed:
            self.source += '\n用户补充：' + text
            self.revision += 1
        self.document = self.document or newer.document
        self.workbook = self.workbook or newer.workbook
        return changed

    def specs(self, artifacts):
        if self.planning_only:
            return [], []  # Future deliverables are not due before user confirmation.
        candidates = [a['name'] for a in artifacts if Path(a['name']).suffix.lower() in TEXT_TYPES]
        # An actual text deliverable confirms explicit constraints even when the
        # initial wording was not recognized as a document request.
        if not self.document and not (candidates and (self.hard or self.title or self.goals)):
            return [], []
        if self.format:
            candidates = [n for n in candidates if Path(n).suffix.lower() == self.format]
        # A Word file plus its markdown source is one document with a primary format.
        preferred = [n for n in candidates if Path(n).suffix.lower() == '.docx']
        candidates = preferred or candidates
        if len(candidates) != 1 and self.title:
            matched = [n for n in candidates if Path(n).stem == self.title]
            if len(matched) == 1:
                candidates = matched
        if len(candidates) != 1:
            return [], ['明确的文档要求尚未绑定：没有唯一可识别的本轮交付文档' + ('（要求 '+self.format+' 格式）' if self.format else '') + '。请生成或指定对应文件。']
        spec = {'path': candidates[0], 'evidence': self.source, **self.hard,
                '_policy': {'version': 1, 'advisory_fields': [], 'suggested': {}, 'goals': self.goals}}
        if self.title:
            spec['required_title'] = self.title
        return [spec], []

    def merge(self, artifacts, declared):
        automatic, gaps = self.specs(artifacts)
        values = {s['path']: dict(s) for s in declared}
        for auto in automatic:
            old = values.get(auto['path'])
            if old:
                # Keep manually declared checks, but never let them weaken explicit bounds.
                for key, value in self.hard.items():
                    old[key] = value if key in self.revised_fields else (max(old.get(key, value), value) if key.startswith('min_') else min(old.get(key, value), value))
                if self.title:
                    old['required_title'] = self.title
                old.setdefault('_policy', auto.get('_policy', {}))
                old['_policy'] = {**old['_policy'], 'advisory_fields': [k for k in old['_policy'].get('advisory_fields', []) if k not in self.hard and k != 'required_title']}
            else:
                values[auto['path']] = auto
        if self.workbook and not self.planning_only:
            books = [a['name'] for a in artifacts if Path(a['name']).suffix.lower() == '.xlsx']
            if not books:
                gaps.append('原任务要求 Excel 工作簿，本轮尚无可交付的 .xlsx 文件。')
            elif len(books) == 1:
                spec = {'path': books[0], 'evidence': self.source}
                old = values.get(books[0], {})
                if self.columns and not old.get('sheets'):
                    spec['columns'] = list(dict.fromkeys([*self.columns, *old.get('columns', [])]))
                sample = re.search(rf'({NUM})\s*行[^。；，,\n]{{0,12}}(?:标注|标记|注明)(?:为|成)?[ “"「]*(?:示例|样例|模拟)', self.source)
                if sample and 1 <= integer(sample[1]) <= 100000:
                    spec['min_labeled_rows'] = max(integer(sample[1]), old.get('min_labeled_rows', 0))
                if len(spec) > 2:
                    automatic.append(spec)
                    values[books[0]] = {**old, **spec}
        return list(values.values()), automatic, gaps

    def public(self):
        return {'document': self.document, 'workbook': self.workbook, 'planning_only': self.planning_only, 'hard': self.hard, 'title': self.title, 'format': self.format, 'goals': self.goals, 'revision': self.revision}

    def snapshot(self):
        return {**self.public(), 'columns': self.columns, 'revised_fields': sorted(self.revised_fields)}

    @classmethod
    def restore(cls, source, snapshot):
        result = cls(source)
        for key in ('document', 'workbook', 'columns', 'hard', 'title', 'format', 'goals', 'revision'):
            if key in snapshot:
                setattr(result, key, snapshot[key])
        result.revised_fields = set(snapshot.get('revised_fields', []))
        return result
