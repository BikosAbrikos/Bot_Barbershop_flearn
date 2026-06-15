from aiogram.types import (
    ReplyKeyboardMarkup, KeyboardButton,
    InlineKeyboardMarkup, InlineKeyboardButton,
)


def main_menu() -> ReplyKeyboardMarkup:
    kb = [
        [KeyboardButton(text="✂️ Услуги и цены"), KeyboardButton(text="📅 Записаться")],
        [KeyboardButton(text="❓ Вопросы (FAQ)"),  KeyboardButton(text="📍 Контакты")],
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)


def cancel_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="❌ Отмена")]],
        resize_keyboard=True,
    )


def barbers_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💈 Азамат", callback_data="barber:Азамат")],
        [InlineKeyboardButton(text="💈 Дамир",  callback_data="barber:Дамир")],
        [InlineKeyboardButton(text="💈 Нурлан", callback_data="barber:Нурлан")],
    ])
