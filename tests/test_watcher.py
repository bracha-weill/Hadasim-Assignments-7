from watcher import FileWatcher
from state import ClientStateDB


def test_watcher_detects_new_files(tmp_path):
    db = ClientStateDB(tmp_path / "state.db")
    watch_dir = tmp_path / "watch"  # תיקייה נפרדת לצפייה
    watch_dir.mkdir()

    f1 = watch_dir / "a.txt"
    f2 = watch_dir / "b.txt"

    f1.write_text("a")
    f2.write_text("b")

    watcher = FileWatcher(watch_dir, db)
    new_files = watcher.scan_once()

    assert len(new_files) == 2


def test_watcher_ignores_uploaded_files(tmp_path):
    db = ClientStateDB(tmp_path / "state.db")
    watch_dir = tmp_path / "watch"  # תיקייה נפרדת לצפייה
    watch_dir.mkdir()

    f = watch_dir / "a.txt"
    f.write_text("content")

    db.mark_uploaded(f)

    watcher = FileWatcher(watch_dir, db)
    new_files = watcher.scan_once()

    assert new_files == []