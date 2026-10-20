"""Stage JSON updates before replacing files; caller holds the shared config lock.

Individual replacements are atomic. If a later replacement fails, restore the
earlier files. This is exception recovery, not a multi-file crash transaction.
"""
import json
import os
from pathlib import Path
import tempfile


def _stage(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=path.name + '.', suffix='.tmp', delete=False) as file:
        staged = Path(file.name)
        try:
            file.write(content)
            file.flush()
            os.fsync(file.fileno())
        except BaseException:
            file.close()
            staged.unlink(missing_ok=True)
            raise
    return staged


def save_json_files(updates):
    staged, previous, changed = {}, {}, []
    try:
        for name, data in updates.items():
            # Preserve a symlink used to mount configuration in a persistent volume.
            path = Path(name).resolve()
            previous[path] = path.read_bytes() if path.exists() else None
            staged[path] = _stage(path, json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'))
        for path, temporary in staged.items():
            temporary.replace(path)
            changed.append(path)
    except Exception:
        for path in reversed(changed):
            if previous[path] is None:
                path.unlink(missing_ok=True)
            else:
                rollback = _stage(path, previous[path])
                try:
                    rollback.replace(path)
                finally:
                    rollback.unlink(missing_ok=True)
        raise
    finally:
        for temporary in staged.values():
            temporary.unlink(missing_ok=True)
