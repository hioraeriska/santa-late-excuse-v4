import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 the nice list crashed at 2 a.m. and rebooted "
    "with your cat in charge. He approved you, barely."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
