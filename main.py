"""Apakah semua air sama? — make.fun entry.

Writes one line (100 characters, within the 1-140 gate) to
/output/entry.txt: is all water the same, and why? No — the H2O is
the same, but the salt in it is not: the sea is salty, rain is fresh,
and your tears are salty because of heartbreak.

The line is built to beat the familiar "same water, different fate"
and "tap vs bottled" lines: it gives a real chemical reason (dissolved
salt), proves it with two contrasts, then lands the joke on the third.
"""

from pathlib import Path

LINE = (
    "Tidak: H2O-nya sama, tapi garamnya beda — laut asin, "
    "hujan tawar, air matamu asin karena patah hati."
)


def main() -> None:
    # Gate: 1-140 characters, a single non-blank line of UTF-8 text.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and LINE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {out}")


if __name__ == "__main__":
    main()
