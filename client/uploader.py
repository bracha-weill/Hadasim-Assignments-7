from pathlib import Path
import requests
from hash import file_hash

class FileUploader:
    def __init__(self, server_url: str, state_db):
        self.server_url = server_url.rstrip("/")
        self.state_db = state_db

    def upload(self, file_path: Path) -> bool:
        #פונקציה שמעלה קובץ לשרת ומחזירה הצלחה/כישלון

        # בדיקה נוספת (הגנה כפולה-חוץ מהwatcher)
        if self.state_db.is_uploaded(file_path):
            print(f"[SKIP] Already uploaded: {file_path.name}")
            return True

        file_hash_value = file_hash(file_path)

        try:
            with file_path.open("rb") as f:
                response = requests.post(
                    self.server_url,
                    files={
                        "file": (file_path.name, f),
                    },
                    timeout=10
                )

            if response.status_code == 200:
                self.state_db.mark_uploaded(file_path)
                print(f"[OK] Uploaded: {file_path.name}")
                return True

            print(f"[FAIL] Server error {response.status_code} for {file_path.name}")
            return False

        except Exception as e:
            print(f"[ERROR] Upload failed for {file_path.name}: {e}")
            return False