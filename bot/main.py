from aiogram import Bot, Dispatcher
import asyncio

from bot.config import settings
from bot.handlers import start, chat, cat


async def main():
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher()

    dp.include_router(start.router)
    dp.include_router(cat.router)
    dp.include_router(chat.router)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
