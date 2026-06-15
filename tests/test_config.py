from app.config import _parse_user_ids


def test_parse_user_ids_accepts_comma_separated_values() -> None:
    assert _parse_user_ids("1, 2,3") == {1, 2, 3}


def test_parse_user_ids_rejects_invalid_values() -> None:
    try:
        _parse_user_ids("1,abc")
    except ValueError as exc:
        assert "abc" in str(exc)
    else:  # pragma: no cover - защита от ложноположительного прохождения
        raise AssertionError("Ожидалась ошибка ValueError")
