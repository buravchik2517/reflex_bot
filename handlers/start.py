from aiogram import Router, types

router = Router()

@router.message(commands=["start"])
async def cmd_start(message: types.Message):
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=[
            [types.KeyboardButton(text="Записаться")],
            [types.KeyboardButton(text="Мои записи")],
            [types.KeyboardButton(text="Контакты")]
        ],
        resize_keyboard=True
    )
    await message.answer("Привет! Я бот для записи на массаж.", reply_markup=keyboard)

def register_handlers(dp):
    dp.include_router(router)
