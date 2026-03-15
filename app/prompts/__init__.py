from pathlib import Path

_BASE_PATH = Path(__file__).resolve().parent / "templates"


def get_prompt(name: str) -> str:
    path = _BASE_PATH / f"{name}.txt"
    return path.read_text(encoding="utf-8")
