"""File-type-aware checklist validation, before any checklist is persisted."""
import json
import math
from pathlib import Path
import re

COMMON = {"path", "evidence"}
TABLE = {"columns", "min_rows", "max_rows"}
TEXT = {"min_chars", "max_chars", "min_han_chars", "max_han_chars", "min_paragraphs", "max_paragraphs", "required_text", "required_title", "skip_first_paragraph", "_policy"}
SUPPORTED = {".xlsx": TABLE | {"sheets", "ranges", "min_labeled_rows"}, ".csv": TABLE,
             ".json": {"json_keys"}, ".docx": TEXT, ".txt": TEXT, ".md": TEXT,
             ".pdf": set(), ".pptx": set()}


class ContractError(ValueError):
    def __init__(self, message, *, path="", fields=()):
        super().__init__(message)
        self.path, self.fields = path, sorted(fields)

    def result(self):
        return {"status": "invalid_contract", "registered": False, "error": str(self),
                "invalid_fields": self.fields, "capabilities": capabilities(self.path)}


def capabilities(path=""):
    suffix = Path(path).suffix.lower()
    types = {k: sorted(v - {'_policy'}) for k, v in SUPPORTED.items() if not suffix or k == suffix}
    return {"types": types, "common": sorted(COMMON),
            "text_count": "min_chars/max_chars 统计正文非空白字符（包含标点），不等于纯汉字数；段落按非空段落统计。",
            "title": "skip_first_paragraph=true 明确排除第一个非空段落，不自动猜测标题。",
            "table": "min_rows/max_rows 仅适用于 XLSX/CSV，不含表头；Word 不接受表格字段。",
            "scope": "仅登记用户要求。未给严格范围的字数是目标；模型自定字数容差、段落数只作建议，不得作为失败条件。min_han_chars/max_han_chars 专指汉字。"}


def normalize(spec):
    if not isinstance(spec, dict):
        raise ContractError("验收清单必须为对象")
    name = spec.get("path")
    if (not isinstance(name, str) or not name or len(name) > 300 or Path(name).is_absolute()
            or re.match(r"^[A-Za-z]:", name) or ".." in Path(name.replace("\\", "/")).parts):
        raise ContractError("文件必须使用工作区内相对路径")
    name = Path(name.replace("\\", "/")).as_posix()
    allowed = SUPPORTED.get(Path(name).suffix.lower())
    if allowed is None:
        raise ContractError("此文件类型暂不支持登记验收清单；可保留文件并说明未自动验收", path=name)
    invalid = set(spec) - allowed - COMMON
    if invalid:
        raise ContractError("此文件类型不支持字段：" + "、".join(sorted(invalid)) + "；清单未保存，请改用适配字段", path=name, fields=invalid)
    if not isinstance(spec.get("evidence"), str) or not spec["evidence"].strip():
        raise ContractError("验收标准需要引用当前任务的原始需求", path=name)
    if len(json.dumps(spec, ensure_ascii=False)) > 12000:
        raise ContractError("验收标准过长", path=name)
    value = {**spec, "path": name, "evidence": spec["evidence"].strip()}
    if 'min_labeled_rows' in value and (type(value['min_labeled_rows']) is not int or not 1 <= value['min_labeled_rows'] <= 100000):
        raise ContractError('min_labeled_rows 需要 1 至 100000 之间的整数', path=name)
    for unit, limit in (("rows", 100000), ("chars", 1000000), ("han_chars", 1000000), ("paragraphs", 100000)):
        for key in ("min_"+unit, "max_"+unit):
            if key in value and (type(value[key]) is not int or not 0 <= value[key] <= limit):
                raise ContractError(key + f" 必须为 0 到 {limit} 的整数", path=name)
        if value.get("min_"+unit, 0) > value.get("max_"+unit, limit):
            raise ContractError(unit + " 的下限不能大于上限", path=name)
    if "skip_first_paragraph" in value and type(value["skip_first_paragraph"]) is not bool:
        raise ContractError("skip_first_paragraph 必须为布尔值", path=name)
    if 'required_title' in value and (not isinstance(value['required_title'], str) or not 1 <= len(value['required_title']) <= 200):
        raise ContractError('required_title 必须为非空标题文本', path=name)
    if '_policy' in value:
        policy = value['_policy']
        if (not isinstance(policy,dict) or set(policy) != {'version','advisory_fields','suggested','goals'} or policy['version']!=1
                or not isinstance(policy['advisory_fields'],list) or any(k not in TEXT-{'_policy','skip_first_paragraph'} for k in policy['advisory_fields'])
                or not isinstance(policy['suggested'],dict) or not isinstance(policy['goals'],list)):
            raise ContractError('无效的要求来源记录',path=name)
    for key in ("columns", "sheets", "json_keys", "required_text"):
        if key in value:
            if (not isinstance(value[key], list) or not 1 <= len(value[key]) <= 100 or
                    any(not isinstance(x, str) or not x.strip() or len(x) > 200 for x in value[key])):
                raise ContractError(key + " 必须是非空的有限名称数组", path=name)
            value[key] = sorted(set(value[key]))
    if "ranges" in value:
        ranges = value["ranges"]
        if not isinstance(ranges, list) or not 1 <= len(ranges) <= 20:
            raise ContractError("数值区域需为 1 到 20 项", path=name)
        for rule in ranges:
            if not isinstance(rule, dict) or set(rule) != {"sheet", "cells", "min", "max"}:
                raise ContractError("数值区域需要 sheet、cells、min、max", path=name)
            match = re.fullmatch(r"([A-Z]{1,3})([1-9][0-9]{0,5}):([A-Z]{1,3})([1-9][0-9]{0,5})", str(rule["cells"]))
            if not isinstance(rule["sheet"], str) or not rule["sheet"].strip() or not match:
                raise ContractError("数值区域需要工作表名称和 A2:D100 形式的范围", path=name)
            def column(s):
                result = 0
                for ch in s:
                    result = result*26 + ord(ch)-64
                return result
            a, b, c, d = column(match[1]), int(match[2]), column(match[3]), int(match[4])
            if c < a or d < b or c > 16384 or d > 100000 or (c-a+1)*(d-b+1) > 10000:
                raise ContractError("数值区域反向或超出单次验收能力", path=name)
            if any(type(rule[k]) not in (int, float) or not math.isfinite(rule[k]) for k in ("min", "max")) or rule["min"] > rule["max"]:
                raise ContractError("数值上下限无效", path=name)
        value["ranges"] = sorted(ranges, key=lambda r: (r["sheet"], r["cells"], r["min"], r["max"]))
    return value


def correction_fields(old, new):
    """Only remove old unsupported fields; preserve every effective constraint."""
    allowed = SUPPORTED.get(Path(old.get("path", "")).suffix.lower(), set()) | COMMON
    from intelligence.text_requirements import ground, effective
    invalid = set(old) - allowed
    supported_old = {k:v for k,v in old.items() if k not in invalid}
    grounded_old = supported_old if '_policy' in supported_old else ground(supported_old)
    advisory = set(grounded_old.get('_policy',{}).get('advisory_fields',[]))
    if not invalid and not advisory:
        raise ContractError("已有清单有效，不能同轮改动；需求变化请在下一轮明确说明")
    preserved = effective(normalize(grounded_old))
    corrected = effective(normalize(new))
    if any(corrected.get(key) != value for key, value in preserved.items()):
        raise ContractError("纠错可以移除不适用字段、补充原需求的检查，但不能改变文件、依据或已有有效要求")
    return sorted(invalid | advisory)


def has_requirements(spec):
    from intelligence.text_requirements import effective
    return bool(set(effective(spec)) - COMMON - {"skip_first_paragraph"})
