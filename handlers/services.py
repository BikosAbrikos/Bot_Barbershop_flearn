from aiogram import F, Router
from aiogram.types import Message

router = Router()

SERVICES_TEXT = (
    "✂️ <b>Услуги и цены — BarberKZ</b>\n\n"
    "💈 <b>Стрижки</b>\n"
    "  • Мужская стрижка — <b>2 500 ₸</b>\n"
    "  • Детская стрижка (до 12 лет) — <b>2 000 ₸</b>\n"
    "  • Бритьё головы — <b>2 000 ₸</b>\n\n"
    "🧔 <b>Борода</b>\n"
    "  • Стрижка бороды — <b>1 500 ₸</b>\n"
    "  • Оформление контура бороды — <b>1 000 ₸</b>\n\n"
    "💎 <b>Комплексы</b>\n"
    "  • Стрижка + борода — <b>3 500 ₸</b>\n"
    "  • Стрижка + укладка — <b>3 000 ₸</b>\n\n"
    "🎨 <b>Дополнительно</b>\n"
    "  • Укладка — <b>1 000 ₸</b>\n"
    "  • Окрашивание бороды — <b>2 000 ₸</b>"
)


@router.message(F.text == "✂️ Услуги и цены")
async def services_handler(message: Message) -> None:
    await message.answer(SERVICES_TEXT)
