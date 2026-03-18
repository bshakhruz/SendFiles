#!/usr/bin/env python3
# main.py
import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from src.config import Config
from src.handlers import base, upload, inline
from src.storage import init_db

async def main():
    # Setup logging
    logging.basicConfig(level=logging.INFO)

    # Initialize the database
    await init_db()
    
    # Initialize Bot with HTML parse mode
    bot = Bot(
        token=Config.TELEGRAM_BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    # Initialize Dispatcher
    dp = Dispatcher()
    
    # Include all routers (handlers)
    dp.include_router(base.router)
    dp.include_router(upload.router)
    dp.include_router(inline.router)
    
    # Drop pending updates and start polling
    await bot.delete_webhook(drop_pending_updates=True)
    print("Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot stopped.")