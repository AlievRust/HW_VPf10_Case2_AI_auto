from __future__ import annotations

import asyncio
import io
import logging
from pathlib import Path

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import BufferedInputFile, Document, Message

from app.config import Settings
from app.report import build_report_context, build_report_html, render_pdf_bytes
from app.yandex_client import YandexContentClient

logger = logging.getLogger(__name__)


def build_router(
    settings: Settings,
    client: YandexContentClient,
    report_template_text: str,
) -> Router:
    router = Router()

    @router.message(CommandStart())
    async def start_handler(message: Message) -> None:
        if not _is_allowed(message, settings):
            await message.answer("Доступ к боту ограничен.")
            return
        await message.answer(
            "Пришлите текстовый файл с транскрипцией диалога менеджера и клиента. "
            "Я подготовлю PDF-отчет и макет стартовой страницы."
        )

    @router.message(Command("help"))
    async def help_handler(message: Message) -> None:
        if not _is_allowed(message, settings):
            await message.answer("Доступ к боту ограничен.")
            return
        await message.answer(
            "Загрузите `.txt` файл с диалогом. "
            "Бот покажет этапы обработки и вернет готовый PDF."
        )

    @router.message(F.document)
    async def document_handler(message: Message) -> None:
        if not _is_allowed(message, settings):
            await message.answer("Доступ к боту ограничен.")
            logger.warning("Попытка доступа от запрещенного пользователя: %s", _user_id(message))
            return

        document = message.document
        if document is None:
            return

        if not _is_txt_document(document):
            await message.answer("Пожалуйста, отправьте именно текстовый файл `.txt`.")
            return

        status = await message.answer("📥 Получаю файл и читаю транскрипт...")
        try:
            transcript_text = await _download_text_document(message, document)
            await status.edit_text("🧠 Обрабатываю текст диалога через Alice AI...")
            brief = await asyncio.to_thread(client.analyze_transcript, transcript_text)

            await status.edit_text("🎨 Генерирую картинку макета через Alice Art...")
            image_bytes = await asyncio.to_thread(client.generate_layout_image, brief)

            await status.edit_text("📄 Собираю PDF-отчет...")
            context = build_report_context(document.file_name or "transcript.txt", brief, image_bytes)
            html_text = build_report_html(context, report_template_text)
            pdf_bytes = await asyncio.to_thread(render_pdf_bytes, html_text)

            file_name = _build_pdf_name(document.file_name)
            await message.answer_document(
                BufferedInputFile(pdf_bytes, filename=file_name),
                caption="Готово. PDF-отчет сформирован.",
            )
            await status.edit_text("✅ Обработка завершена.")
        except Exception:  # noqa: BLE001 - нужен единый пользовательский ответ на любой сбой пайплайна
            logger.exception("Ошибка обработки файла %s", document.file_name)
            await status.edit_text("❌ Не удалось обработать файл. Попробуйте еще раз.")
            await message.answer("Не удалось подготовить отчет. Я уже сохранил ошибку в логах.")
            return

    return router


def _is_allowed(message: Message, settings: Settings) -> bool:
    user_id = _user_id(message)
    return user_id is not None and user_id in settings.allowed_user_ids


def _user_id(message: Message) -> int | None:
    user = message.from_user
    return user.id if user is not None else None


def _is_txt_document(document: Document) -> bool:
    file_name = (document.file_name or "").lower()
    return file_name.endswith(".txt")


def _build_pdf_name(source_file_name: str | None) -> str:
    stem = Path(source_file_name or "report.txt").stem
    return f"{stem}_report.pdf"


async def _download_text_document(message: Message, document: Document) -> str:
    bot = message.bot
    file = await bot.get_file(document.file_id)
    buffer = io.BytesIO()
    await bot.download_file(file.file_path, destination=buffer)
    payload = buffer.getvalue()
    for encoding in ("utf-8-sig", "utf-8", "cp1251"):
        try:
            return payload.decode(encoding)
        except UnicodeDecodeError:
            continue
    return payload.decode("utf-8", errors="replace")
