import aiosqlite
from pathlib import Path

DB_PATH = Path("bot_data.db")

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                name TEXT,
                portions TEXT,
                restrictions TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def save_user(user_id: int, name: str = None, portions: str = None, restrictions: str = None):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            INSERT INTO users (user_id, name, portions, restrictions)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                name = COALESCE(excluded.name, name),
                portions = COALESCE(excluded.portions, portions),
                restrictions = COALESCE(excluded.restrictions, restrictions)
        """, (user_id, name, portions, restrictions))
        await db.commit()

async def get_user(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("SELECT name, portions, restrictions FROM users WHERE user_id = ?", (user_id,)) as cursor:
            row = await cursor.fetchone()
            if row:
                return {"name": row[0], "portions": row[1], "restrictions": row[2]}
            return None
