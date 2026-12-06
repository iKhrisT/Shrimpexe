import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "warnings.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    with get_connection() as db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS warnings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                guild_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                moderator_id INTEGER NOT NULL,
                reason TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        db.commit()

def add_warning(guild_id: int, user_id: int, moderator_id: int, reason: str):
    with get_connection() as db:
        cursor = db.execute(
            "INSERT INTO warnings (guild_id, user_id, moderator_id, reason) VALUES (?, ?, ?, ?)",
            (guild_id, user_id, moderator_id, reason)
        )
        db.commit()
        return cursor.lastrowid

def get_warnings(guild_id: int, user_id: int):
    with get_connection() as db:
        return db.execute(
            """SELECT id, moderator_id, reason, created_at
               FROM warnings WHERE guild_id = ? AND user_id = ?
               ORDER BY id DESC""",
            (guild_id, user_id)
        ).fetchall()

def clear_warnings(guild_id: int, user_id: int):
    with get_connection() as db:
        cursor = db.execute(
            "DELETE FROM warnings WHERE guild_id = ? AND user_id = ?",
            (guild_id, user_id)
        )
        db.commit()
        return cursor.rowcount
