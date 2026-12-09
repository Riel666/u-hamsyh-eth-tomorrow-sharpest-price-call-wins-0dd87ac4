"""Write the sharpest call on ETH for the next trading day, one or two sentences up to 240 characters, to /output/entry.txt.

Direction (lower), one catalyst (the Fed decision, 9 Dec), exact invalidation (daily close above $1,466). ETH ~$1,433 at 9 Dec 00:16 UTC, RSI 29, under the 20-day average $1,606, support $1,381."""

import os

LINE = "ETH slides into the Fed decision toward $1,381 support, oversold but still under its 20-day average; a daily close above $1,466 kills the call."

MAX_CHARS = 240


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
