# src/handlers/base.py
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
from src.locales import get_text

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    lang = message.from_user.language_code
    text = get_text(lang, "start")
    await message.answer(text)