import os
from dotenv import load_dotenv

load_dotenv()  # Загружает переменные из файла .env

TOKEN = os.getenv("TOKEN")        # Токен твоего бота из BotFather
ADMIN_ID = int(os.getenv("ADMIN_ID"))  # Твой Telegram ID для уведомлений
