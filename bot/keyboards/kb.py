from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='🐱 Котик')],
            [KeyboardButton(text='🌤 Погода')],
        ],
        resize_keyboard=True,
    )
