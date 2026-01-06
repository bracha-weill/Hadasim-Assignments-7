from pathlib import Path
from state import ClientStateDB


def test_file_not_uploaded_initially(tmp_path: Path):
    db = ClientStateDB(tmp_path / "state.db")
    f = tmp_path / "file.txt"
    f.write_text("data")

    assert db.is_uploaded(f) is False


def test_mark_file_as_uploaded(tmp_path: Path):
    db = ClientStateDB(tmp_path / "state.db")
    f = tmp_path / "file.txt"
    f.write_text("data")

    db.mark_uploaded(f)

    assert db.is_uploaded(f) is True


def test_version_increment(tmp_path: Path):
    db = ClientStateDB(tmp_path / "state.db")

    f = tmp_path / "file.txt"

    f.write_text("v1")
    db.mark_uploaded(f)

    f.write_text("v2")
    db.mark_uploaded(f)

    cursor = db.conn.execute(
        "SELECT MAX(version) FROM uploaded_files WHERE filename = ?", ("file.txt",)
    )
    version = cursor.fetchone()[0]

    assert version == 2