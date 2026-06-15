from __future__ import annotations

import base64
import logging

from app.config import Settings
from app.models import SiteBrief
from app.parsing import extract_json_payload

logger = logging.getLogger(__name__)


class YandexContentClient:
    def __init__(self, settings: Settings, ai_prompt: str, art_prompt: str) -> None:
        from openai import OpenAI

        self._settings = settings
        self._ai_prompt = ai_prompt
        self._art_prompt = art_prompt
        self._client = OpenAI(
            api_key=settings.yandex_cloud_api_key,
            base_url="https://ai.api.cloud.yandex.net/v1",
            project=settings.yandex_cloud_folder,
        )

    def analyze_transcript(self, transcript_text: str) -> SiteBrief:
        response = self._client.responses.create(
            model=f"gpt://{self._settings.yandex_cloud_folder}/{self._settings.yandex_cloud_model}",
            temperature=self._settings.temperature,
            instructions=self._ai_prompt,
            input=self._build_analysis_input(transcript_text),
            max_output_tokens=1400,
        )
        output_text = getattr(response, "output_text", "") or ""
        payload = extract_json_payload(output_text)
        return SiteBrief.from_mapping(payload)

    def generate_layout_image(self, brief: SiteBrief) -> bytes:
        prompt = self._compose_image_prompt(brief)
        response = self._client.images.generate(
            model=f"art://{self._settings.yandex_cloud_folder}/{self._settings.yandex_cloud_model_art}",
            prompt=prompt,
            size="1024x1024",
        )
        encoded = response.data[0].b64_json
        logger.info("Изображение макета получено из Alice Art")
        return base64.b64decode(encoded)

    def _build_analysis_input(self, transcript_text: str) -> str:
        normalized = transcript_text.strip()
        return (
            "Проанализируй диалог менеджера и клиента. "
            "Верни только валидный JSON по заданной в системном промпте схеме.\n\n"
            f"Транскрипт:\n{normalized}"
        )

    def _compose_image_prompt(self, brief: SiteBrief) -> str:
        return "\n\n".join(
            [
                self._art_prompt,
                "Ниже структурированный бриф для визуала:",
                brief.compose_art_prompt(),
                "JSON для ориентира:",
                brief.as_json_text(),
            ]
        )
