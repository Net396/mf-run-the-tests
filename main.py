"""Entry for make.fun bounty: u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.

Writes the entry text (<= 140 chars) to /output/entry.txt.
"""

import os

TEXT = 'I ran the tests — in a parallel timeline where they all passed. This timeline is simply a few commits behind.'


def main() -> None:
    assert 1 <= len(TEXT) <= 140, len(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
