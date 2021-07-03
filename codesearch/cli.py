import argparse
from pathlib import Path
from typing import List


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

    # For now just validate input and print it back.
    paths = [Path(p).expanduser() for p in args.paths]
    existing_paths = [p for p in paths if p.exists()]

    if not existing_paths:
        print("No existing paths given.")
        return 1

    print(f"query: {args.query}")
    for p in existing_paths:
        print(f"- {p}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

