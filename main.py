"""What the Fridge Grumbles at 2 AM.

Why it lands: everyone has done the 2 a.m. fridge stare — open, scan,
sigh, close, repeat — so the complaint is instantly recognizable.
Framing that ritual as doomscrolling an ex's profile gives the fridge
a wounded, petty personality and a punchline that recontextualizes
the whole scene in five words.
"""

import os

LINE = (
    "Three times a night you open me at 2 a.m. just to stare, sigh, "
    "and leave — I'm a refrigerator, not your ex's Instagram."
)

MAX_CHARS = 139


def emit() -> str:
    assert LINE.strip() == LINE and LINE, "entry must be non-empty, unpadded"
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)}/{MAX_CHARS} chars)")
    return LINE


if __name__ == "__main__":
    emit()
