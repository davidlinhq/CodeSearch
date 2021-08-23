from .indexer import Match


def format_match(match: Match) -> str:
    location = f"{match.path}:{match.line_no}"
    line = match.line.rstrip()
    separator = "-" * len(location)
    return f"{location}\n{line}\n{separator}"

