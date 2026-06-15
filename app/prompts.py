from __future__ import annotations

from pathlib import Path


def load_prompt_text(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Файл промпта не найден: {path}")

    for encoding in ("utf-8-sig", "utf-8", "cp1251"):
        try:
            return path.read_text(encoding=encoding).strip()
        except UnicodeDecodeError:
            continue

    return path.read_text(encoding="utf-8", errors="replace").strip()
