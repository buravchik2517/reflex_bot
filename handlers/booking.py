from aiogram import Router, types

router = Router()

user_data = {}

@router.message(lambda message: message.text == "Записаться")
async def start_booking(message: types.Message):
    await message.answer("Введите ваше имя:")
    user_data[message.from_user.id] = {}
