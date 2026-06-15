from types import SimpleNamespace

import httpx
from openai import BadRequestError

from app.models import SiteBrief
from app.yandex_client import YandexContentClient


def _make_bad_request_error(message: str) -> BadRequestError:
    request = httpx.Request("POST", "https://example.com")
    response = httpx.Response(
        400,
        request=request,
        json={"error": {"message": message, "type": "invalid_request_error"}},
    )
    return BadRequestError(message, response=response, body=response.json())


def test_generate_layout_image_uses_fallback_prompt(monkeypatch) -> None:
    client = YandexContentClient.__new__(YandexContentClient)
    client._settings = SimpleNamespace(
        yandex_cloud_folder="folder",
        yandex_cloud_model_art="aliceai-image-art-3.0/latest",
    )
    client._art_prompt = "Системный prompt"

    brief = SiteBrief.from_mapping(
        {
            "project_summary": "Лендинг",
            "business_direction": "Медицина",
            "site_goal": "Запись на прием",
            "target_audience": "Пациенты",
            "tone_of_voice": "Спокойный",
            "visual_style": "Чистый",
            "art_prompt": "Hero block",
        }
    )

    prompts: list[str] = []

    def fake_generate_image(prompt: str) -> bytes:
        prompts.append(prompt)
        if len(prompts) == 1:
            raise _make_bad_request_error("refused")
        return b"image-bytes"

    monkeypatch.setattr(client, "_generate_image", fake_generate_image)

    result = client.generate_layout_image(brief)

    assert result == b"image-bytes"
    assert len(prompts) == 2
    assert "JSON для ориентира" in prompts[0]
    assert "neutral" in prompts[1].lower()
