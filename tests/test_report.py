from app.models import SiteBrief
from app.report import build_report_context, build_report_html


def test_build_report_html_contains_expected_sections() -> None:
    brief = SiteBrief.from_mapping(
        {
            "project_summary": "Сайт для бренда",
            "business_direction": "Электроника",
            "site_goal": "Продажи",
            "target_audience": "Покупатели",
            "tone_of_voice": "Уверенный",
            "visual_style": "Современный",
            "key_messages": ["Надежность"],
            "content_blocks": ["Каталог"],
            "cta": "Купить",
            "design_constraints": ["Без лишнего текста"],
            "art_prompt": "Лаконичный макет",
        }
    )
    context = build_report_context("dialogue.txt", brief, b"fake-png-bytes")

    html = build_report_html(context, "${project_summary} ${image_data_uri} ${json_pretty}")

    assert "Сайт для бренда" in html
    assert "data:image/png;base64" in html
    assert "Электроника" in html
