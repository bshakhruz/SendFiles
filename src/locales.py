TEXTS = {
    "uz": {
        "start": "<b>Salom!</b>\nMen fayllarni saqlash va tez yuborish botiman.\nFayl qidirish uchun istalgan chatda <code>@send_filess_bot qidiruv_so'zi</code> deb yozing.",
        "send_file": "Fayl, rasm yoki video yuboring...",
        "ask_name": "<b>Fayl qabul qilindi!</b>\nQidirish uchun unga nom bering:",
        "saved": "✅ <b>Saqlandi!</b> Endi uni inline orqali qidirishingiz mumkin.",
        "not_admin": "Kechirasiz, faqat admin fayl yuklay oladi."
    },
    "ru": {
        "start": "<b>Привет!</b>\nЯ бот для сохранения и быстрой отправки файлов.\nДля поиска напишите <code>@send_filess_bot запрос</code> в любом чате.",
        "send_file": "Отправьте файл, фото или видео...",
        "ask_name": "<b>Файл получен!</b>\nВведите имя для поиска:",
        "saved": "✅ <b>Сохранено!</b> Теперь вы можете найти его через инлайн.",
        "not_admin": "Извините, только админ может загружать файлы."
    }
}

def get_text(lang_code: str, key: str) -> str:
    """Returns text in user's language, defaults to 'ru' if not found."""
    lang = lang_code if lang_code in TEXTS else "ru"
    return TEXTS[lang].get(key, "")