from pathlib import Path

from codesearch.cli import main


def test_main_handles_missing_paths(tmp_path: Path, monkeypatch) -> None:
    missing = tmp_path / "does-not-exist"
    argv = ["needle", str(missing)]

    exit_code = main(argv)
    assert exit_code == 1

