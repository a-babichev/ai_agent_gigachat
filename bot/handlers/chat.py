import logging

from aiogram import Router
from aiogram.types import Message

from bot.services.ai_service import ai_service

router = Router()


@router.message()
async def chat_handler(message: Message):
    await message.chat.do('typing')

    try:
        answer = await ai_service.ask(
            chat_id=message.chat.id,
            text=message.text,
        )

        await message.answer(answer[:4000])

    except Exception:
        logging.exception("Ошибка в chat_handler")
        await message.answer('Ошибка 😢')
