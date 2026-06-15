from __future__ import annotations

from dataclasses import dataclass
import os
from pathlib import Path

from dotenv import load_dotenv


def _parse_user_ids(raw_value: str) -> set[int]:
    user_ids: set[int] = set()
    for chunk in raw_value.split(","):
        value = chunk.strip()
        if not value:
            continue
        try:
            user_ids.add(int(value))
        except ValueError as exc:  # noqa: PERF203 - здесь нужен понятный текст ошибки
            raise ValueError(f"Некорректный id пользователя: {value}") from exc
    return user_ids


@dataclass(slots=True)
class Settings:
    telegram_bot_token: str
    yandex_cloud_folder: str
    yandex_cloud_api_key: str
    yandex_cloud_model: str
    yandex_cloud_model_art: str
    allowed_user_ids: set[int]
    temperature: float
    log_level: str
    ai_prompt_path: Path
    art_prompt_path: Path
    report_template_path: Path


def load_settings() -> Settings:
    load_dotenv()

    required = {
        "TELEGRAM_BOT_TOKEN": os.getenv("TELEGRAM_BOT_TOKEN", "").strip(),
        "YANDEX_CLOUD_FOLDER": os.getenv("YANDEX_CLOUD_FOLDER", "").strip(),
        "YANDEX_CLOUD_API_KEY": os.getenv("YANDEX_CLOUD_API_KEY", "").strip(),
        "YANDEX_CLOUD_MODEL": os.getenv("YANDEX_CLOUD_MODEL", "").strip(),
        "YANDEX_CLOUD_MODEL_ART": os.getenv("YANDEX_CLOUD_MODEL_ART", "").strip(),
    }
    missing = [name for name, value in required.items() if not value]
    if missing:
        raise RuntimeError(
            "Не заданы обязательные переменные окружения: " + ", ".join(missing)
        )

    allowed_user_ids = _parse_user_ids(os.getenv("ALLOWED_USER_IDS", ""))
    if not allowed_user_ids:
        raise RuntimeError("ALLOWED_USER_IDS должен содержать хотя бы один id")

    temperature_raw = os.getenv("TEMPERATURE", "0.7").strip()
    log_level = os.getenv("LOG_LEVEL", "INFO").strip().upper() or "INFO"

    return Settings(
        telegram_bot_token=required["TELEGRAM_BOT_TOKEN"],
        yandex_cloud_folder=required["YANDEX_CLOUD_FOLDER"],
        yandex_cloud_api_key=required["YANDEX_CLOUD_API_KEY"],
        yandex_cloud_model=required["YANDEX_CLOUD_MODEL"],
        yandex_cloud_model_art=required["YANDEX_CLOUD_MODEL_ART"],
        allowed_user_ids=allowed_user_ids,
        temperature=float(temperature_raw),
        log_level=log_level,
        ai_prompt_path=Path("prompts/alice_ai_system.txt"),
        art_prompt_path=Path("prompts/alice_art_system.txt"),
        report_template_path=Path("templates/report.html"),
    )
