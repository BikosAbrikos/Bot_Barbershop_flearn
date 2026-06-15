from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from keyboards import main_menu

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message) -> None:
    await message.answer(
        "👋 Добро пожаловать в <b>BarberKZ</b>!\n\n"
        "Мы — современная барбершоп, где мастерство встречается со стилем. ✂️\n\n"
        "Выберите нужный раздел в меню ниже:",
        reply_markup=main_menu(),
    )
