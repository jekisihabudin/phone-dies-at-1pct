"""Entry for make.fun bounty "Phone Dies at 1%: One-Line Joke Contest".

Writes one funny line about the moment a phone dies at 1% battery
to /output/entry.txt.
"""

from pathlib import Path

JOKE = (
    "My phone died at 1% while I was typing 'don't worry, I'm fine' — "
    "one letter per second — so my last words to the world were "
    "'don't worry, I'm f', which is honestly the most accurate text "
    "I've ever sent."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    assert written == JOKE, "entry.txt does not match the joke"
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    print(f"Wrote {len(JOKE)} characters to {out}")


if __name__ == "__main__":
    main()
