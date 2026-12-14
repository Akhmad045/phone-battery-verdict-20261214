"""Phone battery verdict entry.

The battery speaks as a deadpan witness: it warned the owner at
20 percent, at 10 percent, and through the 47-minute quick scroll.
"""

import os

VERDICT = (
    "3% left, and somehow I'm still the only one here who warned you "
    "— at 20%, 10%, and during that 47-minute 'quick scroll'."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if len(text.split()) > MAX_WORDS:
        raise ValueError("brief: more than 25 words")
    if text != text.strip() or not text.strip():
        raise ValueError("gate: stray surrounding whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("gate: control characters are not allowed")
    return text.encode("utf-8")


def main():
    payload = validate(VERDICT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("battery verdict written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
