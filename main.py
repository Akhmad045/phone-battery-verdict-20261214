"""What Your Phone Battery Really Thinks of You Wins entry.

Writes the entry text to /output/entry.txt and asserts the kit gate
(UTF-8, 1-200 characters) with exact read-back.
"""
import os

TEXT = "3% left, and somehow I'm still the only one here who warned you — at 20%, 10%, and during that 47-minute 'quick scroll'."
GATE = 200

def main() -> None:
    assert 1 <= len(TEXT) <= GATE, len(TEXT)
    assert TEXT.strip() == TEXT and TEXT.strip()
    data = TEXT.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    with open("/output/entry.txt", "rb") as fh:
        written = fh.read()
    assert written == data and written.decode("utf-8") == TEXT
    print(f"wrote {len(data)} bytes, {len(TEXT)} chars")

if __name__ == "__main__":
    main()
