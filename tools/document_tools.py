"""Deterministic basic Word generation; prose is data, never Python source."""
import hashlib
import os
from pathlib import Path
import re
import tempfile

from intelligence.verification import safe_path, docx_paragraphs
from tools.file_tools import _ws
from tools.registry import register_tool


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
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.lab-retitle-', suffix='.tmp', dir=target.parent)
    os.close(fd)
    try:
        document.save(temporary)
        actual = docx_paragraphs(Path(temporary))
        if actual != [title, *original[1:]]:
            raise ValueError('标题修改后正文不一致，未替换原文件')
        data = Path(temporary).read_bytes()
        os.replace(temporary, target)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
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
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.lab-document-', suffix='.tmp', dir=target.parent)
    os.close(fd)
    try:
        document.save(temporary)
        actual = docx_paragraphs(Path(temporary))
        if actual != [title, *paragraphs]:
            raise ValueError('文档回读内容不一致，未替换原文件')
        data = Path(temporary).read_bytes()
        os.replace(temporary, target)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    text = '\n'.join(actual)
    return {'ok': True, 'path': Path(path).as_posix(), 'size': len(data),
            'sha256': hashlib.sha256(data).hexdigest(), 'title': actual[0],
            'metrics': {'chars': len(re.sub(r'\s', '', text)),
                        'han_chars': len(re.findall(r'[\u3400-\u4dbf\u4e00-\u9fff\U00020000-\U0003134f]', text)),
                        'paragraphs': len(actual)},
            'next_action': '成品已生成并逐段回读一致。现在 delivery_check(action=verify) 检查原始要求及事实依据；内容真实性尚未验证。'}
