import os
from pathlib import Path

MESSAGE = (
    "Four stars for honesty: at 2:14 he whispered 'last one, I promise' "
    "to a packet he bought in a twelve-pack. We are nine deep. "
    "The other three heard."
)

def main() -> None:
    assert 1 <= len(MESSAGE) <= 199
    assert "\n" not in MESSAGE
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(MESSAGE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
