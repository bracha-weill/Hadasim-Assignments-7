import sqlite3
from pathlib import Path
from config import DATA_DIR
from datetime import datetime
from hash import file_hash

DB_PATH = DATA_DIR / "state.db"

#יצירת DB -שומר את כל הקבצים שהועלו לפי hash
#מתחזק גרסאות קודמות

class ClientStateDB:
    def __init__(self, db_path: Path = DB_PATH):
        self.conn = sqlite3.connect(db_path)
        # יצירת טבלה אם היא לא קיימת
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS uploaded_files (
                hash TEXT PRIMARY KEY,      -- hash ייחודי לפי תוכן הקובץ
                filename TEXT,              -- שם הקובץ
                version INTEGER,            -- מספר גרסה
                uploaded_at TEXT            -- זמן ההעלאה
            )
        """)
        self.conn.commit()

    def is_uploaded(self, file_path: Path) -> bool:
        h = file_hash(file_path)
        cursor = self.conn.execute(
            "SELECT 1 FROM uploaded_files WHERE hash = ?", (h,)
        )
        return cursor.fetchone() is not None

    def next_version(self, filename: str) -> int:
        cursor = self.conn.execute(
            "SELECT MAX(version) FROM uploaded_files WHERE filename = ?", (filename,)
        )
        row = cursor.fetchone()
        if row and row[0]:
            return row[0] + 1
        return 1

    def mark_uploaded(self, file_path: Path):
        h = file_hash(file_path)
        version = self.next_version(file_path.name)
        self.conn.execute(
            "INSERT INTO uploaded_files (hash, filename, version, uploaded_at) VALUES (?, ?, ?, ?)",
            (h, file_path.name, version, datetime.now().isoformat())
        )
        self.conn.commit()
