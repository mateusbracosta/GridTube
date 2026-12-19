"""Full backups: the catalog plus a copy of the video library, kept in a folder on disk."""
import json
import os
import re
import shutil
from pathlib import Path


FORMAT = {"format": "gridtube-full-backup", "version": 1}
MANIFEST = "gridtube-backup.json"
CATALOG = "catalog.jsonl"
MEDIA = "library"
PARTIAL = ".partial"
NAME = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}-\d{2}-\d{2}")
CHUNK = 8 * 1024 ** 2
# Room kept free on the destination besides the files themselves.
SPARE_BYTES = 256 * 1024 ** 2


class Cancelled(Exception):
    pass


def tree_files(source):
    """Yield (relative path, size) for every regular file under source, skipping links."""
    for folder, directories, files in os.walk(source, followlinks=False):
        directories[:] = sorted(name for name in directories if not os.path.islink(os.path.join(folder, name)))
        for name in sorted(files):
            path = os.path.join(folder, name)
            try:
                if os.path.islink(path) or not os.path.isfile(path):
                    continue
                size = os.path.getsize(path)
            except OSError:
                continue
            yield Path(os.path.relpath(path, source)), size


def unchanged(source, target):
    try:
        first, second = source.stat(), target.stat()
    except OSError:
        return False
    return first.st_size == second.st_size and int(first.st_mtime) == int(second.st_mtime)


def pending_files(source, target):
    """List the files that still need copying and their total size."""
    files = [(relative, size) for relative, size in tree_files(source)
             if not unchanged(source / relative, target / relative)]
    return files, sum(size for _, size in files)


def copy_files(source, target, files, progress, cancelled):
    """Copy files, reporting bytes as they go. Files that vanish meanwhile are skipped."""
    copied = 0
    skipped = 0
    for relative, _ in files:
        if cancelled():
            raise Cancelled
        origin, destination = source / relative, target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        staged = destination.with_name(destination.name + PARTIAL)
        try:
            with open(origin, "rb") as reader, open(staged, "wb") as writer:
                while chunk := reader.read(CHUNK):
                    if cancelled():
                        raise Cancelled
                    writer.write(chunk)
                    progress(len(chunk))
            shutil.copystat(origin, staged)
            staged.replace(destination)
            copied += 1
        except FileNotFoundError:
            staged.unlink(missing_ok=True)
            skipped += 1
        except BaseException:
            staged.unlink(missing_ok=True)
            raise
    return copied, skipped


def require_space(folder, needed):
    folder.mkdir(parents=True, exist_ok=True)
    if shutil.disk_usage(folder).free < needed + SPARE_BYTES:
        raise ValueError("full_backup_no_space")


def read_manifest(folder):
    try:
        manifest = json.loads((folder / MANIFEST).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(manifest, dict) or {key: manifest.get(key) for key in FORMAT} != FORMAT:
        return None
    if not (folder / CATALOG).is_file() or not (folder / MEDIA).is_dir():
        return None
    return manifest


def list_backups(root):
    if not root.is_dir():
        return []
    backups = []
    for folder in sorted(root.iterdir(), reverse=True):
        if folder.is_dir() and not folder.is_symlink() and NAME.fullmatch(folder.name):
            manifest = read_manifest(folder)
            if manifest:
                backups.append({"name": folder.name, "created": manifest.get("created"),
                                "videos": manifest.get("videos"), "files": manifest.get("files"),
                                "bytes": manifest.get("bytes")})
    return backups


def backup_folder(root, name):
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError("full_backup_missing")
    folder = root / name
    if folder.is_symlink() or read_manifest(folder) is None:
        raise ValueError("full_backup_missing")
    return folder


def remove_partials(root):
    if root.is_dir():
        for folder in root.glob(f"*{PARTIAL}"):
            if folder.is_dir() and not folder.is_symlink():
                shutil.rmtree(folder, ignore_errors=True)
