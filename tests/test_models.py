from app.models import SiteBrief


def test_site_brief_from_mapping_normalizes_values() -> None:
    brief = SiteBrief.from_mapping(
        {
            "project_summary": "Лендинг для бренда",
            "business_direction": "Аксессуары",
            "site_goal": "Получать заявки",
            "target_audience": "Женщины 30-45",
            "tone_of_voice": "Теплый",
            "visual_style": "Натуральный",
            "key_messages": ["Качество", "Ручная работа"],
            "content_blocks": "История бренда",
            "cta": "Подобрать изделие",
            "design_constraints": ["Без перегруза"],
            "art_prompt": "Премиальный лендинг",
        }
    )

    assert brief.key_messages == ["Качество", "Ручная работа"]
    assert brief.content_blocks == ["История бренда"]
    assert "Аксессуары" in brief.compose_art_prompt()
