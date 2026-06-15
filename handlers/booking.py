from aiogram import Bot, F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import CallbackQuery, Message

from config import ADMIN_ID
from keyboards import barbers_kb, cancel_kb, main_menu
from model import save_appointment

router = Router()


class Booking(StatesGroup):
    full_name  = State()
    phone      = State()
    barber     = State()
    appt_time  = State()


# ── entry point ──────────────────────────────────────────────────────────────

@router.message(F.text == "📅 Записаться")
async def booking_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Booking.full_name)
    await message.answer(
        "📝 <b>Запись на приём</b>\n\n"
        "Шаг 1/4 — Введите ваше <b>имя и фамилию</b>:",
        reply_markup=cancel_kb(),
    )


# ── step 1: full name ────────────────────────────────────────────────────────

@router.message(Booking.full_name, F.text == "❌ Отмена")
async def cancel_from_name(message: Message, state: FSMContext) -> None:
    await _cancel(message, state)


@router.message(Booking.full_name)
async def get_full_name(message: Message, state: FSMContext) -> None:
    await state.update_data(full_name=message.text)
    await state.set_state(Booking.phone)
    await message.answer("Шаг 2/4 — Введите ваш <b>номер телефона</b>:")


# ── step 2: phone ────────────────────────────────────────────────────────────

@router.message(Booking.phone, F.text == "❌ Отмена")
async def cancel_from_phone(message: Message, state: FSMContext) -> None:
    await _cancel(message, state)


@router.message(Booking.phone)
async def get_phone(message: Message, state: FSMContext) -> None:
    await state.update_data(phone=message.text)
    await state.set_state(Booking.barber)
    await message.answer(
        "Шаг 3/4 — Выберите <b>мастера</b>:",
        reply_markup=barbers_kb(),
    )


# ── step 3: barber (inline callback) ────────────────────────────────────────

@router.message(Booking.barber, F.text == "❌ Отмена")
async def cancel_from_barber(message: Message, state: FSMContext) -> None:
    await _cancel(message, state)


@router.callback_query(Booking.barber, F.data.startswith("barber:"))
async def get_barber(callback: CallbackQuery, state: FSMContext) -> None:
    barber = callback.data.split(":")[1]
    await state.update_data(barber=barber)
    await state.set_state(Booking.appt_time)
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer(
        f"✅ Мастер <b>{barber}</b> выбран!\n\n"
        "Шаг 4/4 — Введите желаемые <b>дату и время</b>:\n"
        "<i>Пример: 20 июня, 14:00</i>"
    )
    await callback.answer()


# ── step 4: date/time ────────────────────────────────────────────────────────

@router.message(Booking.appt_time, F.text == "❌ Отмена")
async def cancel_from_time(message: Message, state: FSMContext) -> None:
    await _cancel(message, state)


@router.message(Booking.appt_time)
async def get_appt_time(message: Message, state: FSMContext, bot: Bot) -> None:
    data = await state.get_data()
    await state.clear()

    await save_appointment(
        user_id=message.from_user.id,
        username=message.from_user.username,
        full_name=data["full_name"],
        phone=data["phone"],
        barber=data["barber"],
        appt_time=message.text,
    )

    await message.answer(
        "✅ <b>Запись подтверждена!</b>\n\n"
        f"👤 Имя: {data['full_name']}\n"
        f"📞 Телефон: {data['phone']}\n"
        f"💈 Мастер: {data['barber']}\n"
        f"📅 Дата и время: {message.text}\n\n"
        "Ждём вас в <b>BarberKZ</b>! ✂️",
        reply_markup=main_menu(),
    )

    username_tag = f"@{message.from_user.username}" if message.from_user.username else "без username"
    try:
        await bot.send_message(
            ADMIN_ID,
            "🔔 <b>Новая запись!</b>\n\n"
            f"👤 Клиент: {data['full_name']} ({username_tag})\n"
            f"📞 Телефон: {data['phone']}\n"
            f"💈 Мастер: {data['barber']}\n"
            f"📅 Дата и время: {message.text}",
        )
    except Exception:
        pass  # admin ID not configured — silently skip


# ── helpers ──────────────────────────────────────────────────────────────────

async def _cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Запись отменена.", reply_markup=main_menu())
