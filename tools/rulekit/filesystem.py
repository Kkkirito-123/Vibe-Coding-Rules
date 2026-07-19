"""Filesystem primitives with no network, shell, or implicit overwrite behavior."""

from __future__ import annotations

import hashlib
import os
import secrets
import stat
import tempfile
from datetime import datetime, timezone
from pathlib import Path


def digest_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def digest_file(path: Path) -> str:
    return digest_bytes(path.read_bytes())


def regular_file_kind(path: Path) -> str:
    """Return missing, regular, symlink, directory, or special without following links."""

    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return "missing"
    if stat.S_ISLNK(mode):
        return "symlink"
    if stat.S_ISREG(mode):
        return "regular"
    if stat.S_ISDIR(mode):
        return "directory"
    return "special"


def atomic_write(path: Path, data: bytes, *, mode: int = 0o644) -> None:
    file_descriptor, temporary_name = tempfile.mkstemp(
        prefix=f".{path.name}.",
        suffix=".tmp",
        dir=path.parent,
    )
    temporary = Path(temporary_name)
    try:
        with os.fdopen(file_descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    except BaseException:
        temporary.unlink(missing_ok=True)
        raise


def create_backup_root(target_root: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    suffix = secrets.token_hex(3)
    backup_root = target_root / ".vibe-rules-backup" / f"{stamp}-{suffix}"
    backup_root.mkdir(parents=True, exist_ok=False)
    return backup_root
