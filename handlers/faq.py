from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message
from openai import AsyncOpenAI

from config import OPENAI_API_KEY
from keyboards import cancel_kb, main_menu

router = Router()
_client = AsyncOpenAI(api_key=OPENAI_API_KEY)

_SYSTEM = """Ты — вежливый помощник барбершопа BarberKZ. Отвечай только на вопросы, связанные с барбершопом.

О барбершопе:
- Название: BarberKZ
- Адрес: ул. Абая 10, Алматы
- Телефон: +7 (777) 123-45-67
- Режим работы: Пн–Вс 09:00–21:00 (без выходных)
- Мастера: Азамат, Дамир, Нурлан

Услуги и цены:
- Мужская стрижка — 2 500 ₸
- Детская стрижка — 2 000 ₸
- Бритьё головы — 2 000 ₸
- Стрижка бороды — 1 500 ₸
- Оформление контура бороды — 1 000 ₸
- Стрижка + борода — 3 500 ₸
- Стрижка + укладка — 3 000 ₸
- Укладка — 1 000 ₸
- Окрашивание бороды — 2 000 ₸

Отвечай кратко и дружелюбно на том языке, на котором написан вопрос (русский или казахский).
Если вопрос не связан с барбершопом — вежливо скажи, что можешь помочь только по теме BarberKZ."""


class FAQ(StatesGroup):
    waiting = State()


@router.message(F.text == "❓ Вопросы (FAQ)")
async def faq_start(message: Message, state: FSMContext) -> None:
    await state.set_state(FAQ.waiting)
    await message.answer(
        "❓ <b>Задайте ваш вопрос</b>\n\n"
        "Я отвечу на любой вопрос о нашем барбершопе!\n"
        "Нажмите <b>❌ Отмена</b>, чтобы вернуться в меню.",
        reply_markup=cancel_kb(),
    )


@router.message(FAQ.waiting, F.text == "❌ Отмена")
async def faq_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Возврат в главное меню.", reply_markup=main_menu())


@router.message(FAQ.waiting)
async def faq_answer(message: Message) -> None:
    thinking = await message.answer("🤔 Обрабатываю вопрос…")
    try:
        response = await _client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": _SYSTEM},
                {"role": "user",   "content": message.text},
            ],
            max_tokens=400,
            temperature=0.5,
        )
        answer = response.choices[0].message.content
        await thinking.delete()
        await message.answer(
            f"💬 {answer}\n\n"
            "<i>Задайте ещё вопрос или нажмите ❌ Отмена</i>"
        )
    except Exception as exc:
        await thinking.delete()
        await message.answer(
            f"⚠️ Не удалось получить ответ от AI. Пожалуйста, попробуйте позже.\n"
            f"<i>({exc})</i>"
        )
