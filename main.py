import os
from pathlib import Path

ENTRY = (
    "★☆☆☆☆ I'm the healer: he charges the dragon at 4 HP, ignores my "
    "17 potions, dies in front of the guild he muted, and calls it "
    "'lag' — next respawn, I'm reviewing him to the dragon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
