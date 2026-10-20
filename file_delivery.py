"""HTTP metadata shared by local and shared-workspace file delivery."""
import mimetypes
import re
from pathlib import Path
from urllib.parse import quote


DOCUMENT_TYPES = {
    '.xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    '.xls': 'application/vnd.ms-excel',
    '.docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    '.pptx': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
    '.csv': 'text/csv; charset=utf-8',
}
INLINE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.webp', '.bmp', '.ico', '.avif',
                     '.pdf', '.mp3', '.wav', '.ogg', '.m4a', '.flac', '.aac',
                     '.mp4', '.webm', '.mov'}


def file_headers(path):
    name = str(path).replace('\\', '/').rsplit('/', 1)[-1]
    extension = Path(name).suffix.lower()
    content_type = DOCUMENT_TYPES.get(extension) or mimetypes.guess_type(name)[0] or 'application/octet-stream'
    fallback = re.sub(r'[^A-Za-z0-9._ -]', '_', name).strip(' ._')
    if not fallback or (extension and not fallback.lower().endswith(extension)) or fallback.lower() == extension.lstrip('.'):
        fallback = 'download' + re.sub(r'[^a-z0-9.]', '', extension)
    disposition = 'inline' if extension in INLINE_EXTENSIONS else 'attachment'
    return {
        'Content-Type': content_type,
        'Content-Disposition': f'{disposition}; filename="{fallback}"; filename*=UTF-8\'\'{quote(name, safe="")}',
        'X-Content-Type-Options': 'nosniff',
        'Cache-Control': 'no-store',
    }
