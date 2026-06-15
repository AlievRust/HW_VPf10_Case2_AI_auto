from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Mapping


def _as_text(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _as_text_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item).strip() for item in value if str(item).strip()]
    text = str(value).strip()
    return [text] if text else []


@dataclass(slots=True)
class SiteBrief:
    project_summary: str
    business_direction: str
    site_goal: str
    target_audience: str
    tone_of_voice: str
    visual_style: str
    key_messages: list[str] = field(default_factory=list)
    content_blocks: list[str] = field(default_factory=list)
    cta: str = ""
    design_constraints: list[str] = field(default_factory=list)
    art_prompt: str = ""
    raw_json: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_mapping(cls, mapping: Mapping[str, Any]) -> "SiteBrief":
        data = dict(mapping)
        return cls(
            project_summary=_as_text(data.get("project_summary")),
            business_direction=_as_text(data.get("business_direction")),
            site_goal=_as_text(data.get("site_goal")),
            target_audience=_as_text(data.get("target_audience")),
            tone_of_voice=_as_text(data.get("tone_of_voice")),
            visual_style=_as_text(data.get("visual_style")),
            key_messages=_as_text_list(data.get("key_messages")),
            content_blocks=_as_text_list(data.get("content_blocks")),
            cta=_as_text(data.get("cta")),
            design_constraints=_as_text_list(data.get("design_constraints")),
            art_prompt=_as_text(data.get("art_prompt")),
            raw_json=data,
        )

    def compose_art_prompt(self) -> str:
        parts = [
            "Создай современный, чистый и убедительный макет hero-блока для главной страницы сайта.",
            f"Сфера бизнеса: {self.business_direction or 'не указана'}.",
            f"Цель сайта: {self.site_goal or 'не указана'}.",
            f"Целевая аудитория: {self.target_audience or 'не указана'}.",
            f"Тон коммуникации: {self.tone_of_voice or 'не указан'}.",
            f"Визуальный стиль: {self.visual_style or 'не указан'}.",
        ]
        if self.key_messages:
            parts.append("Ключевые сообщения: " + "; ".join(self.key_messages))
        if self.content_blocks:
            parts.append("Блоки страницы: " + "; ".join(self.content_blocks))
        if self.cta:
            parts.append(f"Основной CTA: {self.cta}")
        if self.design_constraints:
            parts.append("Ограничения: " + "; ".join(self.design_constraints))
        if self.art_prompt:
            parts.append(f"Дополнительный контекст: {self.art_prompt}")
        parts.extend(
            [
                "Сделай макет премиальным, без лишних артефактов, водяных знаков и нечитаемого текста.",
                "Нужен результат в духе актуального web design для лендинга агентства/бизнеса.",
            ]
        )
        return "\n".join(parts)

    def as_json_text(self) -> str:
        return json.dumps(self.raw_json, ensure_ascii=False, indent=2)


@dataclass(slots=True)
class ReportContext:
    source_file_name: str
    generated_at: str
    brief: SiteBrief
    image_data_uri: str
    json_pretty: str
