from pathlib import Path
from unittest.mock import patch, MagicMock
from uploader import FileUploader
from state import ClientStateDB


@patch("requests.post")
def test_upload_success(mock_post, tmp_path: Path):
    mock_post.return_value.status_code = 200

    db = ClientStateDB(tmp_path / "state.db")
    uploader = FileUploader("http://fake-server/upload", db)

    f = tmp_path / "file.txt"
    f.write_text("content")

    result = uploader.upload(f)

    assert result is True
    assert db.is_uploaded(f)


@patch("requests.post")
def test_upload_failure(mock_post, tmp_path: Path):
    mock_post.return_value.status_code = 500

    db = ClientStateDB(tmp_path / "state.db")
    uploader = FileUploader("http://fake-server/upload", db)

    f = tmp_path / "file.txt"
    f.write_text("content")

    result = uploader.upload(f)

    assert result is False
    assert not db.is_uploaded(f)