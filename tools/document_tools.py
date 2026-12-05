"""Structured Office writers with readback before publishing."""
from contextlib import contextmanager
import hashlib
import math
import os
from pathlib import Path
import re
import tempfile
from threading import Lock

from intelligence.verification import safe_path, docx_paragraphs
from tools.file_tools import _ws
from tools.registry import register_tool


@contextmanager
def staged_file(target):
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(prefix='.lab-', suffix=target.suffix, dir=target.parent)
    os.close(fd)
    temporary = Path(name)
    try:
        yield temporary
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)


@register_tool('retitle_document', '只修改已有Word的标题并保留正文和正文排版，不需要读取或重写正文、不需要写Python脚本。source_path 为工作区内原文件，title 为新标题；path 可选，指定则另存为新文件，否则覆盖原文件。', {
    'type': 'object', 'properties': {'source_path': {'type': 'string'}, 'title': {'type': 'string'},
        'path': {'type': 'string', 'description': '可选的另存文件名，必须为 .docx'}},
    'required': ['source_path', 'title']}, label='修改 Word 标题')
def retitle_document(source_path, title, path=''):
    from docx import Document
    from intelligence.verification import bounded_zip
    root = getattr(_ws, 'path', None)
    if not root:
        raise ValueError('未绑定对话工作区')
    source, target = safe_path(root, source_path), safe_path(root, path or source_path)
    if source.suffix.lower() != '.docx' or target.suffix.lower() != '.docx':
        raise ValueError('只支持 .docx 文件')
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 300 or '\n' in title or '\r' in title:
        raise ValueError('title 必须为 1 到 300 字符的单行标题')
    bounded_zip(source)
    original = docx_paragraphs(source)
    document = Document(source)
    heading = next((p for p in document.paragraphs if p.text.strip()), None)
    if not original or heading is None or heading.text != original[0]:
        raise ValueError('首段不是可直接识别的标题，未修改文件')
    heading.text = title
    document.core_properties.title = title
    with staged_file(target) as temporary:
        document.save(temporary)
        actual = docx_paragraphs(temporary)
        if actual != [title, *original[1:]]:
            raise ValueError('标题修改后正文不一致，未替换原文件')
        data = temporary.read_bytes()
    return {'ok': True, 'path': Path(path or source_path).as_posix(), 'title': title,
        'sha256': hashlib.sha256(data).hexdigest(), 'body_unchanged': True,
        'next_action': '标题已修改，正文已回读核对未变。现在 verify 检查交付要求。'}


@register_tool('write_document',
    '直接生成或覆盖普通 Word 作业/报告，无需检查 Python、编写脚本或处理引号转义。'
    'path 使用当前工作区内 .docx 相对路径；title 逐字使用用户标题；paragraphs 为正文段落。'
    '修订时传完整的新正文，随后 delivery_check(action=verify)。复杂图表排版可继续用代码工具。',
    {'type': 'object', 'properties': {
        'path': {'type': 'string', 'description': '工作区内 .docx 相对路径'},
        'title': {'type': 'string', 'description': '用户原始标题，不增删字词或空格'},
        'paragraphs': {'type': 'array', 'items': {'type': 'string'}, 'description': '正文段落，不重复标题；标题和正文直接作为文本，不执行代码'}},
     'required': ['path', 'title', 'paragraphs']}, label='生成 Word 文档')
def write_document(path, title, paragraphs):
    root = getattr(_ws, 'path', None)
    if not root:
        raise ValueError('未绑定对话工作区，不能生成文档')
    target = safe_path(root, path)
    if target.suffix.lower() != '.docx':
        raise ValueError('write_document 只生成 .docx 文件')
    if not isinstance(title, str) or not 1 <= len(title.strip()) <= 300:
        raise ValueError('title 必须为 1 到 300 字符的标题')
    if (not isinstance(paragraphs, list) or not 1 <= len(paragraphs) <= 500
            or any(not isinstance(p, str) or not p.strip() or len(p) > 20000 for p in paragraphs)
            or sum(len(p) for p in paragraphs) > 200000):
        raise ValueError('paragraphs 必须为 1 到 500 个非空文本段落，总计不超过 200000 字符')
    from docx import Document
    from docx.oxml.ns import qn
    from docx.shared import Pt
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    # Word represents CR/CRLF as line breaks, with LF on text extraction.
    title = title.replace('\r\n', '\n').replace('\r', '\n')
    paragraphs = [p.replace('\r\n', '\n').replace('\r', '\n') for p in paragraphs]
    document = Document()
    document.core_properties.author = 'lxy'
    document.core_properties.title = title
    style = document.styles['Normal']
    style.font.name = '宋体'
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    style.paragraph_format.line_spacing = 1.5
    heading = document.add_paragraph(title, style='Title')
    heading.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for text in paragraphs:
        document.add_paragraph(text)
    with staged_file(target) as temporary:
        document.save(temporary)
        actual = docx_paragraphs(temporary)
        if actual != [title, *paragraphs]:
            raise ValueError('文档回读内容不一致，未替换原文件')
        data = temporary.read_bytes()
    text = '\n'.join(actual)
    return {'ok': True, 'path': Path(path).as_posix(), 'size': len(data),
            'sha256': hashlib.sha256(data).hexdigest(), 'title': actual[0],
            'metrics': {'chars': len(re.sub(r'\s', '', text)),
                        'han_chars': len(re.findall(r'[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U0003134f]', text)),
                        'paragraphs': len(actual)},
            'next_action': '成品已生成并逐段回读一致。现在 delivery_check(action=verify) 检查原始要求及事实依据；内容真实性尚未验证。'}


_workbook_lock = Lock()


@register_tool('write_workbook', '直接制作新的 Excel 工作簿或空白模板，无需写 Python。sheets 每项为 name、headers、rows。行中允许文本、数字、布尔值、null；公式用 {"formula":"=SUM(B2:B5)"}。写后逐格回读。已有文件仅在明确要整本替换时传 expected_sha256；保留原表样式或只改部分单元格时应用编辑工具。', {
    'type': 'object', 'properties': {'path': {'type': 'string'}, 'expected_sha256': {'type': 'string'},
        'sheets': {'type': 'array', 'items': {'type': 'object', 'properties': {
            'name': {'type': 'string'}, 'headers': {'type': 'array', 'items': {'type': 'string'}},
            'rows': {'type': 'array', 'items': {'type': 'array', 'items': {}}}},
            'required': ['name', 'headers', 'rows']}}}, 'required': ['path', 'sheets']}, label='生成 Excel 工作簿')
def write_workbook(path, sheets, expected_sha256=''):
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Font
    from openpyxl.utils import get_column_letter
    root = getattr(_ws, 'path', None)
    if not root:
        raise ValueError('未绑定工作区')
    target = safe_path(root, path)
    if target.suffix.lower() != '.xlsx' or not isinstance(sheets, list) or not 1 <= len(sheets) <= 64:
        raise ValueError('请使用 .xlsx 相对路径并提供 1 至 64 张工作表')
    book = Workbook()
    book.remove(book.active)
    expected, cells, formulas = {}, 0, 0
    for spec in sheets:
        if not isinstance(spec, dict):
            raise ValueError('工作表描述必须为对象')
        name, headers, rows = (spec.get(k) for k in ('name', 'headers', 'rows'))
        if (not isinstance(name, str) or not name.strip() or len(name) > 31 or re.search(r'[:\\/?*\[\]]', name)
                or name.casefold() in {key.casefold() for key in expected}):
            raise ValueError('工作表名为空、重复、过长或有非法字符')
        if (not isinstance(headers, list) or not 1 <= len(headers) <= 256 or
                any(not isinstance(h, str) or not h.strip() for h in headers) or not isinstance(rows, list)):
            raise ValueError(f'{name} 需要有效表头和 rows 数组，空白模板可传 []')
        cells += (len(rows) + 1) * len(headers)
        if cells > 100000:
            raise ValueError('本次结构化写入超过 100000 个单元格，可用脚本分批制作')
        ws = book.create_sheet(name)
        expected[name] = []
        for index, row in enumerate([headers, *rows], 1):
            if not isinstance(row, list) or len(row) > len(headers):
                raise ValueError(f'{name} 第 {index} 行的列数超过表头或行格式无效')
            saved = []
            for col, value in enumerate(row + [None] * (len(headers) - len(row)), 1):
                formula = isinstance(value, dict)
                if formula:
                    if set(value) != {'formula'}:
                        raise ValueError(f'{name} 第 {index} 行的公式对象只接受 formula 字段')
                    value = value['formula']
                    if not isinstance(value, str) or not value.startswith('=') or not value[1:].strip():
                        raise ValueError(f'{name} 第 {index} 行公式需要以 = 开头的表达式')
                    if '#REF!' in value.upper():
                        raise ValueError(f'{name} 第 {index} 行公式含失效引用 #REF!')
                    formulas += 1
                if (value is not None and type(value) not in (bool, str, int, float)
                        or isinstance(value, float) and not math.isfinite(value)
                        or isinstance(value, str) and len(value) > 32767):
                    raise ValueError(f'{name} 第 {index} 行包含 Excel 无法保存的值')
                cell = ws.cell(index, col)
                cell.value = None if value == '' else value
                if isinstance(value, str) and not formula:
                    cell.data_type = 's'
                saved.append((cell.value, formula))
            expected[name].append(saved)
        ws.freeze_panes = 'A2'
        ws.auto_filter.ref = ws.dimensions
        for cell in ws[1]:
            cell.font = Font(bold=True)
            ws.column_dimensions[get_column_letter(cell.column)].width = min(42, max(13, len(cell.value) * 2 + 3))
    with _workbook_lock, staged_file(target) as temporary:
        if target.exists() and hashlib.sha256(target.read_bytes()).hexdigest() != expected_sha256:
            raise ValueError('已有同名工作簿，请另存；整本替换需要原文件的 SHA-256')
        if expected_sha256 and not target.exists():
            raise ValueError('准备替换的工作簿已不存在')
        book.save(temporary)
        check = load_workbook(temporary, read_only=True, data_only=False)
        try:
            if check.sheetnames != list(expected):
                raise ValueError('工作表名称回读不一致')
            for name, wanted in expected.items():
                values = [[(c.value, c.data_type == 'f') for c in row] for row in check[name].iter_rows()]
                if values != wanted:
                    raise ValueError(f'{name} 单元格回读不一致')
        finally:
            check.close()
        digest = hashlib.sha256(temporary.read_bytes()).hexdigest()
    return {'ok': True, 'path': path, 'sha256': digest, 'sheets': {n: len(r)-1 for n,r in expected.items()},
            'verified_cells': cells, 'formulas': formulas, 'formula_values_recalculated': False,
            'next_action': '已逐格回读。若需求已满足可直接回复，服务端会自动验收；存在其他要求则继续执行。'}
