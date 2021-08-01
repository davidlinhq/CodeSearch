from pathlib import Path

from codesearch.indexer import iter_files, search_files


def test_iter_files_skips_hidden(tmp_path: Path) -> None:
    visible = tmp_path / "visible.py"
    visible.write_text("print('x')\n", encoding="utf-8")

    hidden_dir = tmp_path / ".hidden"
    hidden_dir.mkdir()
    (hidden_dir / "secret.py").write_text("print('secret')\n", encoding="utf-8")

    files = list(iter_files([tmp_path]))
    assert visible in files
    for path in files:
        assert ".hidden" not in path.parts


def test_search_files_simple_match(tmp_path: Path) -> None:
    path = tmp_path / "sample.py"
    path.write_text("first line\nneedle here\nlast line\n", encoding="utf-8")

    matches = search_files("needle", [tmp_path])
    assert len(matches) == 1
    m = matches[0]
    assert m.path == path
    assert m.line_no == 2
    assert "needle" in m.line

