from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Iterator, List


TEXT_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".tsx",
    ".jsx",
    ".md",
    ".txt",
    ".json",
    ".yaml",
    ".yml",
}


@dataclass
class Match:
    path: Path
    line_no: int
    line: str


def iter_files(
    roots: Iterable[Path],
    *,
    extensions: Iterable[str] | None = None,
    ignore_hidden: bool = True,
) -> Iterator[Path]:
    wanted_ext = {e.lower() for e in extensions} if extensions else None

    for root in roots:
        if root.is_file():
            paths = [root]
        else:
            paths = root.rglob("*")

        for path in paths:
            if path.is_dir():
                continue

            if ignore_hidden and any(part.startswith(".") for part in path.parts):
                continue

            ext = path.suffix.lower()
            if wanted_ext is not None:
                if ext not in wanted_ext:
                    continue
            else:
                if ext and ext not in TEXT_EXTENSIONS:
                    continue

            yield path


def search_files(
    query: str,
    roots: Iterable[Path],
    *,
    extensions: Iterable[str] | None = None,
    ignore_hidden: bool = True,
) -> List[Match]:
    query_lower = query.lower()
    matches: List[Match] = []

    for path in iter_files(roots, extensions=extensions, ignore_hidden=ignore_hidden):
        try:
            lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
        except OSError:
            continue

        for idx, line in enumerate(lines, start=1):
            if query_lower in line.lower():
                matches.append(Match(path=path, line_no=idx, line=line))

    return matches

