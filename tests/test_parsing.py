from app.parsing import extract_json_payload


def test_extract_json_payload_handles_code_fence_and_extra_text() -> None:
    text = """
    Вот ответ:
    ```json
    {"project_summary":"Кратко","business_direction":"Студия","site_goal":"Лиды"}
    ```
    """

    payload = extract_json_payload(text)

    assert payload["project_summary"] == "Кратко"
    assert payload["site_goal"] == "Лиды"
