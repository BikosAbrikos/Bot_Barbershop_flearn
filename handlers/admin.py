from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from config import ADMIN_ID
from model import get_all_appointments

router = Router()

_MAX_MSG = 4096


@router.message(Command("records"))
async def records_handler(message: Message) -> None:
    if message.from_user.id != ADMIN_ID:
        await message.answer("⛔ У вас нет доступа к этой команде.")
        return

    rows = await get_all_appointments()
    if not rows:
        await message.answer("📭 Записей пока нет.")
        return

    lines = ["📋 <b>Все записи BarberKZ</b>\n"]
    for i, (rid, full_name, phone, barber, appt_time, created_at) in enumerate(rows, 1):
        lines.append(
            f"<b>#{i}</b> | {full_name}\n"
            f"📞 {phone}\n"
            f"💈 {barber}\n"
            f"📅 {appt_time}\n"
            f"🕐 {created_at[:16]}\n"
            f"{'─' * 22}"
        )

    text = "\n".join(lines)
    for chunk_start in range(0, len(text), _MAX_MSG):
        await message.answer(text[chunk_start: chunk_start + _MAX_MSG])
