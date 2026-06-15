from pathlib import Path

from app.prompts import load_prompt_text


def test_load_prompt_text_reads_utf8_file(tmp_path: Path) -> None:
    prompt_path = tmp_path / "prompt.txt"
    prompt_path.write_text("Привет, промпт", encoding="utf-8")

    assert load_prompt_text(prompt_path) == "Привет, промпт"
