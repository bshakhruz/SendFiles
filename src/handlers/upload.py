# src/handlers/upload.py
from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State
from src.locales import get_text
from src.storage import save_file

router = Router()

class UploadState(StatesGroup):
    waiting_for_name = State()

@router.message(F.document | F.photo | F.video)
async def handle_incoming_file(message: Message, state: FSMContext):
    lang = message.from_user.language_code
    
    # REMOVED the admin check here so everyone can upload!

    if message.document:
        file_id = message.document.file_id
        file_type = "document"
    elif message.photo:
        file_id = message.photo[-1].file_id
        file_type = "photo"
    elif message.video:
        file_id = message.video.file_id
        file_type = "video"
    else:
        return

    await state.update_data(file_id=file_id, file_type=file_type)
    await state.set_state(UploadState.waiting_for_name)
    
    await message.answer(get_text(lang, "ask_name"))

@router.message(UploadState.waiting_for_name, F.text)
async def handle_file_name(message: Message, state: FSMContext):
    lang = message.from_user.language_code
    data = await state.get_data()
    
    user_id = message.from_user.id  # <-- Get the user's ID
    file_id = data['file_id']
    file_type = data['file_type']
    file_name = message.text

    # Save to DB with user_id
    await save_file(user_id, file_id, file_name, file_type)
    
    await state.clear()
    await message.answer(get_text(lang, "saved"))