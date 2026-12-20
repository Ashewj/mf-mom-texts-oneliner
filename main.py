from pathlib import Path

MAX_LENGTH = 120
OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"


def build_entry() -> str:
    return "Hi honey its Mom. I just learned 2 text!! You're my favorite, DO NOT tell your sister. Wait. What is a group chat?"


def validate_entry(text: str) -> None:
    if not text.strip():
        raise ValueError("Entry text must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"Entry text must be at most {MAX_LENGTH} characters")


def write_entry(text: str) -> None:
    validate_entry(text)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(text, encoding="utf-8", newline="")


def main() -> None:
    write_entry(build_entry())


if __name__ == "__main__":
    main()
