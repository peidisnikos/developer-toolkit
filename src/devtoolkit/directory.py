"""Read-only directory summaries and duplicate-file discovery."""

import hashlib
from collections import Counter, defaultdict
from pathlib import Path


def analyze_directory(path: str | Path) -> dict[str, object]:
    """Summarize regular files below *path* without modifying anything.

    Hidden files are included. Symbolic links are ignored. Extensions are
    lowercase and extensionless files are reported as [no extension].
    """
    root = Path(path)
    if not root.exists():
        raise FileNotFoundError(f"directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"not a directory: {root}")

    extension_counts: Counter[str] = Counter()
    total_files = 0
    total_bytes = 0

    for item in root.rglob("*"):
        if item.is_symlink() or not item.is_file():
            continue
        total_files += 1
        total_bytes += item.stat().st_size
        extension_counts[item.suffix.lower() or "[no extension]"] += 1

    return {
        "path": str(root),
        "total_files": total_files,
        "total_bytes": total_bytes,
        "extensions": dict(sorted(extension_counts.items())),
    }


def _sha256(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(chunk_size), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_duplicate_files(path: str | Path) -> list[list[Path]]:
    """Return groups of files with identical contents, using SHA-256 hashes.

    The search is recursive and read-only. Symbolic links are ignored. Empty
    files are handled normally. A file is included only when its content hash
    matches another file under the selected directory.
    """
    root = Path(path)
    if not root.exists():
        raise FileNotFoundError(f"directory does not exist: {root}")
    if not root.is_dir():
        raise NotADirectoryError(f"not a directory: {root}")

    by_size: dict[int, list[Path]] = defaultdict(list)
    for item in root.rglob("*"):
        if item.is_symlink() or not item.is_file():
            continue
        by_size[item.stat().st_size].append(item)

    groups: dict[str, list[Path]] = defaultdict(list)
    for same_size_files in by_size.values():
        if len(same_size_files) < 2:
            continue
        for item in same_size_files:
            groups[_sha256(item)].append(item)

    return [
        sorted(group, key=lambda item: str(item))
        for group in groups.values()
        if len(group) > 1
    ]
