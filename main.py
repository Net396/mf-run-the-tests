"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes the entry text (at most 140 characters) to /output/entry.txt.
"""

import os

TEXT = (
    "I ran them in a parallel timeline where they all passed -- this "
    "timeline is just a few commits behind, so really, I'm early."
)

MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_CHARS, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
