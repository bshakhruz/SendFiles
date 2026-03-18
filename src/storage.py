# src/storage.py
import os
import aiosqlite

DB_FILE = "data/files.db"

async def init_db():
    """Initialize the database and create tables if they don't exist."""
    os.makedirs("data", exist_ok=True)
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                file_id TEXT NOT NULL,
                name TEXT NOT NULL,
                type TEXT NOT NULL
            )
        """)
        await db.commit()

async def save_file(user_id: int, file_id: str, name: str, file_type: str):
    """Save a new file to the database linked to a specific user."""
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute(
            "INSERT INTO files (user_id, file_id, name, type) VALUES (?, ?, ?, ?)",
            (user_id, file_id, name, file_type)
        )
        await db.commit()

async def search_files(user_id: int, search_text: str) -> list:
    """Search files for a specific user. Returns up to 50 results."""
    async with aiosqlite.connect(DB_FILE) as db:
        # LIKE %search_text% allows partial matching. 
        # If search_text is empty, it returns all files for that user.
        query = """
            SELECT file_id, name, type 
            FROM files 
            WHERE user_id = ? AND name LIKE ? 
            LIMIT 50
        """
        async with db.execute(query, (user_id, f"%{search_text}%")) as cursor:
            return await cursor.fetchall()