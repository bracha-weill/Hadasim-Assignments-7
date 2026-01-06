from pathlib import Path
from hash import file_hash


def test_same_content_same_hash(tmp_path: Path):
    f1 = tmp_path / "a.txt"
    f2 = tmp_path / "b.txt"

    f1.write_text("hello world")
    f2.write_text("hello world")

    assert file_hash(f1) == file_hash(f2)


def test_different_content_different_hash(tmp_path: Path):
    f1 = tmp_path / "a.txt"
    f2 = tmp_path / "b.txt"

    f1.write_text("hello")
    f2.write_text("world")

    assert file_hash(f1) != file_hash(f2)