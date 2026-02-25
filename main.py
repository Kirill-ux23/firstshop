import asyncio
from aiogram import Dispatcher, Bot
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import CommandStart
from aiogram.types.web_app_info import WebAppInfo

bot = Bot(token='8331295054:AAGrnmZc6Im8-eey2pHtahOadSFUeFp5Vc4')
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    markup = ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text='Открыть страницу магазина', web_app=WebAppInfo(url='https://kirill-ux23.github.io/firstshop/?v=1.1'))]

    ],
        resize_keyboard=True
    )
    await message.answer('Добро пожаловать в наш магазин!', reply_markup=markup)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())
