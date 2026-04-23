from aiogram import Router
from aiogram.types import Message
from aiogram.filters import Command

from bot.keyboards.kb import main_keyboard

router = Router()


@router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer(
        '''
Приветствую, путник!👋
Я бот Бабич, подобно реке, несущей случайные изображения котиков🐱🌊,
или как ветер, предвещающий погоду🌬☁️,
или же просто собеседник, готовый к беседе о всяких мирах🌍✨.
Как в старом коане:
© "Если котик спит, видит ли он дождь?"🐾🌧🤔"
''',
        reply_markup=main_keyboard(),
    )
