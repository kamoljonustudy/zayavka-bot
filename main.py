import asyncio
from aiogram import types, Bot, Dispatcher
from aiogram.filters import Command

TOKEN = '8271300652:AAGT5SN_zm3Ni_GW_THGlGRAJLRxW5XSvcA'
chanel = '@foronlyzayavkalar'
user_data = {}

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message()
async def message_handle(message: types.Message):
    user_id = message.from_user.id
    if user_id not in user_data or message.text == '/start':
        await start(message)
    elif 'name' not in user_data[user_id]:
        await ask_phone(message)
    elif 'phone' not in user_data[user_id]:
        await ask_age(message)
    elif 'age' not in user_data[user_id]:
        await total_info(message)


@dp.message(Command('start'))
async def start(message: types.Message):
    user_id = message.from_user.id
    user_data[user_id] = {}
    print(user_data)
    await message.answer(f"Assalomu aleykum!! Botimizga hush kelibsiz. \nIltimos ismingizni kiriting:")


async def ask_phone(message: types.Message):
    user_id = message.from_user.id
    name = message.text
    user_data[user_id]['name'] = name
    button = [
        [types.KeyboardButton(text='Share contact', request_contact=True)]
    ]
    keyboard = types.ReplyKeyboardMarkup(keyboard=button, one_time_keyboard=True, resize_keyboard=True)
    print(user_data)
    await message.answer(f"Iltimos telefon raqamingizni jo'nating: ", reply_markup=keyboard)


async def ask_age(message: types.Message):
    user_id = message.from_user.id
    if message.contact is not None:
        phone = message.contact.phone_number
    else:
        phone = message.text
    user_data[user_id]['phone'] = phone
    print(user_data)
    await message.answer(f"Iltimos yoshingizni kiriting: ")


from db_telegram import save_info


async def total_info(message: types.Message):
    user_id = message.from_user.id
    age = message.text
    user_data[user_id]['age'] = age
    message_text = (f"Ism: {user_data[user_id]['name']}\n"
                    f"Telefon raqam: {user_data[user_id]['phone']}\n"
                    f"Yosh: {user_data[user_id]['age']}")
    await message.answer(f"Zayavkangiz qabul qilindi!!\n{message_text}")
    await bot.send_message(chanel, message_text)
    telegram_id = user_id
    name = user_data[user_id]['name']
    phone = user_data[user_id]['phone']
    age = user_data[user_id]['age']
    save_info(telegram_id, name, phone, age)
    del user_data[user_id]
    print(user_data)


async def main():
    await dp.start_polling(bot)


print("The bot is running")
asyncio.run(main())