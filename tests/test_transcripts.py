from pathlib import Path


def test_three_transcripts_exist_and_are_non_trivial() -> None:
    root = Path(__file__).resolve().parents[1]
    transcripts = sorted(root.glob("dialogue_*.txt"))

    assert len(transcripts) == 3
    for transcript in transcripts:
        lines = [line for line in transcript.read_text(encoding="utf-8").splitlines() if line.strip()]
        assert len(lines) >= 15
