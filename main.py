"""One Line: The Funniest Excuse for Calling in Sick.

Final (v2): cut the draft's trailing clause so the diary reveal lands
last; deadpan boss-ready voice, 118 of 160 characters.
"""

import os

TEXT = (
    "I can't come in today; my emotional-support pigeon locked me in the "
    "bathroom and is reading my diary to the neighbors."
)

LIMIT = 160


def check(text):
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
