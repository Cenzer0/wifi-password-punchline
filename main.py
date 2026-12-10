"""Wi-Fi Password Punchline Sprint entry.

Writes a single-line joke about Wi-Fi passwords to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output). Deterministic, stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "Our Wi-Fi password is 32 random characters taped under the router "
    "— maximum security, minimum dignity."
)


def main() -> None:
    # Gate: the entry must stay a single line of at most 140 characters.
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 140, f"entry is {len(LINE)} chars, limit is 140"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
