import os
from dotenv import load_dotenv

load_dotenv()

MAX_BOT_TOKEN = os.getenv("MAX_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not MAX_BOT_TOKEN:
    raise ValueError("Не указан MAX_BOT_TOKEN")
if not GEMINI_API_KEY:
    raise ValueError("Не указан GEMINI_API_KEY")
