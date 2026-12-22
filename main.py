import asyncio
import logging
from maxapi import Bot, Dispatcher

from config import MAX_BOT_TOKEN
from database import init_db
from handlers import start, fridge

logging.basicConfig(level=logging.INFO)

bot = Bot(MAX_BOT_TOKEN)
dp = Dispatcher()

dp.include_router(start.dp)
dp.include_router(fridge.dp)

async def main():
    await init_db()
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())  
