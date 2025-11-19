from aiogram import Bot, Dispatcher, types
from config import TOKEN, ADMIN_ID
import asyncio

bot = Bot(token=TOKEN)
dp = Dispatcher()

async def main():
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
