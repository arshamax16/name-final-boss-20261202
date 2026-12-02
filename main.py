"""Write the final boss name to /output/entry.txt.

The entry is one boss name and nothing else: no trailing newline,
no title, no punctuation beyond the name itself.
"""

from pathlib import Path

BOSS_NAME = "The Final Dirge"

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    name = BOSS_NAME.strip()
    if not 1 <= len(name) <= 60:
        raise ValueError("boss name must be 1-60 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(name, encoding="utf-8")


if __name__ == "__main__":
    main()
