from aiogram import F, Router
from aiogram.types import Message

router = Router()

CONTACTS_TEXT = (
    "📍 <b>Контакты BarberKZ</b>\n\n"
    "🏠 <b>Адрес:</b>\n"
    "   ул. Абая 10, Алматы\n\n"
    "📞 <b>Телефон:</b>\n"
    "   +7 (777) 123-45-67\n\n"
    "🕐 <b>Режим работы:</b>\n"
    "   Пн–Вс: 09:00 — 21:00\n"
    "   (без выходных)\n\n"
    "📱 <b>Instagram:</b> @barberkz\n\n"
    "💈 Ждём вас!"
)


@router.message(F.text == "📍 Контакты")
async def contacts_handler(message: Message) -> None:
    await message.answer(CONTACTS_TEXT)
