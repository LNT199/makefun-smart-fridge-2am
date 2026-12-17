import os
from pathlib import Path

ENTRY = (
    "Dad, this is your fourth 2 a.m. opening, the cheese still hasn't "
    "moved, so I've sent Mum the photo — she just replied: Again?"
)


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
