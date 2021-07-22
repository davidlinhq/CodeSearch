import argparse
from pathlib import Path
from typing import List

from .config import load_config
from .indexer import Match, search_files


def parse_args(argv: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Search through a folder of code files."
    )
    parser.add_argument("query", help="Text to search for.")
    parser.add_argument(
        "paths",
        nargs="+",
        help="One or more folders or files to search.",
    )
    parser.add_argument(
        "--ext",
        dest="extensions",
        action="append",
        default=[],
        help="Limit search to given file extension (can be repeated).",
    )
    parser.add_argument(
        "--ignore-hidden",
        action="store_true",
        help="Skip hidden files and folders.",
    )
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    args = parse_args(argv)

    paths = [Path(p).expanduser() for p in args.paths]

    if not paths:
        loaded = load_config()
        if loaded is None:
            print("No paths given and no config file found.")
            return 1
        paths = loaded.roots

    existing_paths = [p for p in paths if p.exists()]

    if not existing_paths:
        print("No existing paths given.")
        return 1

    matches = search_files(
        args.query,
        existing_paths,
        extensions=args.extensions,
        ignore_hidden=args.ignore_hidden,
    )

    if not matches:
        print("No matches found.")
        return 1

    for m in matches:
        render_match(m)

    return 0


def render_match(match: Match) -> None:
    location = f"{match.path}:{match.line_no}"
    print(location)
    print(match.line.rstrip())
    print("-" * len(location))


if __name__ == "__main__":
    raise SystemExit(main())
