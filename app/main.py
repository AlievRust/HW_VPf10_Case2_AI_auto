from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher

from app.bot import build_router
from app.config import load_settings
from app.logging_config import configure_logging
from app.prompts import load_prompt_text
from app.yandex_client import YandexContentClient


async def main() -> None:
    settings = load_settings()
    configure_logging(settings.log_level)
    logger = logging.getLogger(__name__)

    ai_prompt = load_prompt_text(settings.ai_prompt_path)
    art_prompt = load_prompt_text(settings.art_prompt_path)
    report_template_text = load_prompt_text(settings.report_template_path)

    client = YandexContentClient(settings, ai_prompt, art_prompt)
    bot = Bot(token=settings.telegram_bot_token)
    dp = Dispatcher()
    dp.include_router(build_router(settings, client, report_template_text))

    logger.info("Бот запущен")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
