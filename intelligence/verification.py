"""Bounded declarative artifact checks. Never executes uploaded/generated code."""
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

from intelligence.contracts import ContractError, SUPPORTED, has_requirements, normalize

MAX_BYTES = 25_000_000
MAX_CELLS = 300000
MAX_XML_BYTES = 10_000_000
WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


class CheckLimit(ValueError):
    """The checker cannot conclude, rather than the file being defective."""


def safe_path(workspace, name):
    if not isinstance(name, str) or not name or len(name) > 300 or Path(name).is_absolute() or re.match(r"^[A-Za-z]:", name):
        raise ValueError("文件必须使用工作区内相对路径")
    root = Path(workspace).resolve()
    path = root / name.replace("\\", "/")
    if ".." in Path(name.replace("\\", "/")).parts or path.is_symlink() or not path.resolve().is_relative_to(root):
        raise ValueError("文件超出工作区")
    return path


def contract_spec(workspace, spec):
    value = normalize(spec)
    safe_path(workspace, value["path"])
    return value


def bounded_zip(path):
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        if len(entries) > 10000 or sum(x.file_size for x in entries) > 100_000_000:
            raise CheckLimit("压缩内容超出验收资源上限，尚未验证")
        if archive.testzip():
            raise ValueError("压缩文件内容损坏")
        return {x.filename for x in entries}


def check_table(headers, rows, spec, errors, prefix=""):
    missing = set(spec.get("columns", [])) - {str(v) for v in headers}
    if missing:
        errors.append(prefix + "缺少列：" + "、".join(sorted(missing)))
    for key, mismatch in (("min_rows", rows < spec.get("min_rows", 0)),
                          ("max_rows", rows > spec.get("max_rows", math.inf))):
        if mismatch:
            errors.append(prefix + f"数据行数 {rows} 不满足 {key}={spec[key]}（不含表头）")


def docx_paragraphs(path):
    with zipfile.ZipFile(path) as archive:
        if archive.getinfo("word/document.xml").file_size > MAX_XML_BYTES:
            raise CheckLimit("Word 正文超出单次验收大小，尚未验证")
        xml = archive.read("word/document.xml")
    # Reject entity declarations, including UTF-16/32, before ElementTree expands them.
    if re.search(br"<!\s*(DOCTYPE|ENTITY)\b", xml.replace(b"\x00", b""), re.I):
        raise CheckLimit("Word XML 含自定义实体声明，自动检查不处理此类文件")
    root = ET.fromstring(xml)
    body = root.find(WORD_NS + "body")
    if root.tag != WORD_NS + "document" or body is None:
        raise ValueError("Word 正文 XML 结构不正确")
    paragraphs = []
    for p in body.iter(WORD_NS + "p"):
        text = "".join((n.text or "") if n.tag == WORD_NS + "t" else "\t" if n.tag == WORD_NS + "tab" else "\n"
                       for n in p.iter() if n.tag in {WORD_NS+"t", WORD_NS+"tab", WORD_NS+"br"})
        if text.strip():
            paragraphs.append(text)
    return paragraphs


def check_text(paragraphs, spec, result):
    if not paragraphs:
        raise ValueError("正文没有可检查的文本")
    selected = paragraphs[1:] if spec.get("skip_first_paragraph") else paragraphs
    text = "\n".join(selected)
    metrics = {"chars": len(re.sub(r"\s", "", text)), "paragraphs": len(selected),
               "han_chars": len(re.findall(r"[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U0003134f]", text)),
               "total_paragraphs": len(paragraphs), "skipped_first": bool(spec.get("skip_first_paragraph"))}
    result["metrics"] = metrics
    from intelligence.text_requirements import effective
    policy = spec.get('_policy',{})
    spec = effective(spec)
    for unit in ("chars", "han_chars", "paragraphs"):
        for bound in ("min", "max"):
            key = bound + "_" + unit
            if key in spec and (metrics[unit] < spec[key] if bound == "min" else metrics[unit] > spec[key]):
                result["errors"].append(f"{key}={spec[key]} 未满足，实际 {metrics[unit]}")
    for phrase in spec.get("required_text", []):
        if phrase not in text:
            result["errors"].append("正文缺少要求的文本：" + phrase)
    if spec.get('required_title') and paragraphs[0].strip().lstrip('#').strip() != spec['required_title']:
        result['errors'].append('文档标题不符合原要求：' + spec['required_title'])
    result["checks"].append(f"正文非空白字符 {metrics['chars']}（含标点），汉字 {metrics['han_chars']}，非空段落 {metrics['paragraphs']}")
    if policy.get('advisory_fields'):
        result['warnings'].append('模型自拟的 '+ '、'.join(policy['advisory_fields'])+' 仅作建议，不是用户硬性条件')
    for goal in policy.get('goals',[]):
        result['warnings'].append(f"原要求“{goal['quote']}”按目标记录，未擅自设定容差；实际 {metrics['chars']} 个含标点字符、{metrics['han_chars']} 个汉字、{metrics['paragraphs']} 段")
    result["limitations"].append("仅统计文本和已登记要求；未评估论证质量、事实准确性或排版。字符数包含标点，不等于纯汉字数")


def verify_file(workspace, name, spec=None):
    result = {"path": name, "status": "unverified", "declared": spec is not None,
              "checks": [], "errors": [], "limitations": [], "warnings": []}
    try:
        if spec is not None:
            spec = contract_spec(workspace, spec)
            if spec["path"] != Path(name.replace("\\", "/")).as_posix():
                raise ContractError("清单路径与待验收文件不一致", path=name)
        spec = spec or {}
        path = safe_path(workspace, name)
        if not path.is_file():
            raise ValueError("要求的文件不存在")
        if path.stat().st_size > MAX_BYTES:
            raise CheckLimit("文件超过 25 MB，未自动验收")
        data = path.read_bytes()
        result["sha256"] = hashlib.sha256(data).hexdigest()
        suffix = path.suffix.lower()
        if suffix not in SUPPORTED:
            if data[:2] == b"PK" and not suffix:
                raise ValueError("压缩/Office 文件缺少扩展名，请补充正确后缀")
            result["limitations"].append("此文件类型未配置自动内容验收")
            return result
        if not data:
            raise ValueError("文件为空")
        errors = result["errors"]
        incomplete = False
        if suffix == ".xlsx":
            entries = bounded_zip(path)
            if "xl/workbook.xml" not in entries:
                raise ValueError("文件不是有效的 XLSX 工作簿")
            from openpyxl import load_workbook
            from openpyxl.utils.cell import range_boundaries
            wb = load_workbook(path, read_only=True, data_only=False, keep_links=False)
            try:
                if len(wb.worksheets) > 100:
                    raise CheckLimit("工作表数量超出验收上限")
                if not wb.worksheets:
                    raise ValueError("工作簿没有工作表")
                result["checks"].append("工作簿可打开")
                missing = set(spec.get("sheets", [])) - set(wb.sheetnames)
                if missing:
                    errors.append("缺少工作表：" + "、".join(sorted(missing)))
                selected = spec.get("sheets") or [wb.sheetnames[0]]
                cell_count = labeled_rows = 0
                label = re.compile(r'示例|样例|模拟|虚构|\b(?:example|sample|fictional)\b', re.I)
                for ws in wb.worksheets:
                    if (ws.max_row or 0) * (ws.max_column or 0) > MAX_CELLS:
                        raise CheckLimit("工作表超过单次验收的单元格上限")
                    headers, rows = [], 0
                    for i, cells in enumerate(ws.iter_rows()):
                        row = [cell.value for cell in cells]
                        cell_count += len(row)
                        if cell_count > MAX_CELLS:
                            raise CheckLimit("工作簿超过单次验收的单元格上限")
                        if i == 0:
                            headers = row
                        elif any(v is not None for v in row):
                            rows += 1
                            if spec.get('min_labeled_rows') and (not spec.get('sheets') or ws.title in selected):
                                if label.search(ws.title) or any(isinstance(v, str) and label.search(v) for v in row):
                                    labeled_rows += 1
                        if any(c.data_type == 'f' and '#REF!' in str(c.value).upper() for c in cells):
                            errors.append(ws.title + " 存在 #REF! 公式引用")
                    if ws.title in selected:
                        check_table(headers, rows, spec, errors, ws.title + "：")
                if labeled_rows < spec.get('min_labeled_rows', 0):
                    errors.append(f"要求至少 {spec['min_labeled_rows']} 行在表内标注为示例，实际识别到 {labeled_rows} 行")
                for rule in spec.get("ranges", []):
                    if rule["sheet"] not in wb.sheetnames:
                        errors.append("数值区域所在工作表不存在")
                        continue
                    a, b, c, d = range_boundaries(rule["cells"])
                    for row in wb[rule["sheet"]].iter_rows(min_col=a, min_row=b, max_col=c, max_row=d, values_only=True):
                        for v in row:
                            if isinstance(v, str) and v.startswith("="):
                                incomplete = True
                            elif type(v) not in (int, float) or not math.isfinite(v) or not rule["min"] <= v <= rule["max"]:
                                errors.append(rule["sheet"] + "!" + rule["cells"] + " 存在空值、非数值或超范围值")
                if incomplete:
                    result["limitations"].append("声明的数值区域包含公式，尚未计算，无法确认该范围要求")
                result["limitations"].append("未重算 Excel 公式；结构/范围通过不代表业务数据真实或公式计算正确")
                result["checks"].append("工作表、表头、行数和已声明的数值区域检查")
            finally:
                wb.close()
        elif suffix == ".csv":
            rows = csv.reader(io.StringIO(data.decode("utf-8-sig"), newline=""))
            headers = next(rows, [])
            count = 0
            for row in rows:
                count += 1
                if count > 100000:
                    raise CheckLimit("CSV 超过验收行数上限")
                if len(row) != len(headers):
                    errors.append(f"第 {count+1} 行列数与表头不一致")
                    break
            check_table(headers, count, spec, errors)
            result["checks"].append("UTF-8 CSV 可解析，列数一致")
        elif suffix == ".json":
            value = json.loads(data)
            if spec.get("json_keys") and (not isinstance(value, dict) or set(spec["json_keys"]) - set(value)):
                errors.append("JSON 缺少要求的顶层字段")
            result["checks"].append("JSON 可解析")
        elif suffix in (".docx", ".pptx"):
            entries = bounded_zip(path)
            if ("word/document.xml" if suffix == ".docx" else "ppt/presentation.xml") not in entries:
                raise ValueError("Office 文件格式与后缀不匹配")
            result["checks"].append("Office 容器完整")
            if suffix == ".docx":
                check_text(docx_paragraphs(path), spec, result)
        elif suffix in (".txt", ".md"):
            text = data.decode("utf-8-sig")
            check_text([p for p in re.split(r"\r?\n\s*\r?\n", text) if p.strip()], spec, result)
        elif suffix == ".pdf":
            from pypdf import PdfReader
            if not PdfReader(path).pages:
                raise ValueError("PDF 没有页面")
            result["checks"].append("PDF 可解析")
        result["errors"] = list(dict.fromkeys(errors))[:20]
        result["status"] = "failed" if errors else "unverified" if incomplete else "contract_pass" if has_requirements(spec) else "basic_pass"
    except ContractError as error:
        result.update(status="invalid_contract", errors=[str(error)], invalid_fields=error.fields,
                      capabilities=error.result()["capabilities"])
    except (ImportError, CheckLimit) as error:
        result["status"] = "failed" if result["errors"] else "unverified"
        result["limitations"].append("验收依赖未安装，请运行 setup.bat" if isinstance(error, ImportError) else str(error))
    except Exception as error:
        result["status"] = "failed"
        result["errors"].append(str(error)[:240] if isinstance(error, ValueError) else "文件校验失败：" + type(error).__name__)
    return result


def verify(workspace, artifacts, specs):
    declared = {s["path"]: s for s in specs}
    all_names = list(dict.fromkeys(list(declared) + [a["name"] for a in artifacts]))
    names = all_names[:30]
    files = [verify_file(workspace, n, declared.get(n)) for n in names]
    status = ("invalid_contract" if any(f["status"] == "invalid_contract" for f in files) else
              "failed" if any(f["status"] == "failed" for f in files) else
              "unverified" if len(all_names) > len(names) or any(f["status"] == "unverified" and
                  (f["declared"] or Path(f["path"]).suffix.lower() in SUPPORTED) for f in files) else
              "contract_pass" if any(f["status"] == "contract_pass" for f in files) else
              "basic_pass" if any(f["status"] == "basic_pass" for f in files) else "unverified" if files else "not_applicable")
    return {"status": status, "files": files, "contract_count": len(specs),
            "omitted_count": len(all_names) - len(names),
            "coverage": "仅检查已登记标准；不代表覆盖全部用户需求" if specs else "未登记业务验收标准"}
