"""SOL Tomorrow: The Sharpest One-Line Call.

Writes one exact SOL/USD price call for tomorrow (2026-12-10) to
/output/entry.txt. Pure stdlib, deterministic, no network at runtime.

Grounding (checked 2026-12-09, ~23:45 WIB): SOL trades near $62.60,
up about 5% on the day off a $59.70 open, range $58.93-$63.27.
The call: the rally traps perp shorts; funding turns positive and
shorts buy back to cover, pushing price toward the 7-day midpoint
near $63.85 and beyond, to $66.90.
"""

import os
from pathlib import Path

# One sentence, one exact level, one catalyst: a perp short squeeze.
# Mechanism: shorts squeezed by today's 5% rally buy back to cover,
# and funding payments force the remaining shorts out by the open.
ENTRY = (
    "SOL reaches $66.90 tomorrow as perp shorts squeezed by today's "
    "5% rally rush to buy back, funding payments forcing the last "
    "shorts out by the open."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: UTF-8 text, 1 to 160 characters, not only whitespace.
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, outside 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single sentence on one line"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
