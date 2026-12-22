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
async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                name TEXT,
                portions TEXT,
                restrictions TEXT,
                subscription_until TIMESTAMP,
                free_until TIMESTAMP,
                last_active TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.commit()

async def update_last_active(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "UPDATE users SET last_active = CURRENT_TIMESTAMP WHERE user_id = ?",
            (user_id,)
        )
        await db.commit()

async def set_free_period(user_id: int, days: int = 7):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            UPDATE users 
            SET free_until = datetime('now', '+' || ? || ' days')
            WHERE user_id = ?
        """, (days, user_id))
        await db.commit()

async def set_subscription(user_id: int, days: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            UPDATE users 
            SET subscription_until = datetime('now', '+' || ? || ' days')
            WHERE user_id = ?
        """, (days, user_id))
        await db.commit()

async def has_access(user_id: int) -> bool:
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute("""
            SELECT 
                CASE 
                    WHEN subscription_until > datetime('now') THEN 1
                    WHEN free_until > datetime('now') THEN 1
                    ELSE 0
                END
            FROM users WHERE user_id = ?
        """, (user_id,)) as cursor:
            row = await cursor.fetchone()
            return bool(row and row[0])
