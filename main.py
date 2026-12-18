"""One Line: The Fridge at Midnight.

Writes the single entered sentence to /output/entry.txt.
Pure standard library; deterministic; no input, no network.
The joke turns the midnight expiry-date check into a legal hunt,
and saves its absurd payoff for the final word.
"""

from pathlib import Path

LINE = (
    "At midnight I open the fridge and read expiry dates like a lawyer, "
    "hunting the loophole that makes this yogurt immortal."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.strip()
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
