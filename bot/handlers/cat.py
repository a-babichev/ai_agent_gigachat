from aiogram import Router
from aiogram.types import Message
from aiogram import F

from bot.services.image_service import get_random_image

router = Router()


@router.message(F.text == '🐱 Котик')
async def cat_handler(message: Message):
    image = await get_random_image()

    if image:
        await message.answer_photo(image)
    else:
        await message.answer('Не удалось найти котика 😢')
