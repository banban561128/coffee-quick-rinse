"""One-line excuse a coffee machine gives for being slow on Monday.

Creative logic:
- The machine speaks in first person and confesses, rather than blaming
  the user or the beans: it skipped the "quick rinse" it was asked for.
- Specific numbers carry the joke: 8:49 on Monday is the exact moment
  before a 9 o'clock meeting, and a 40-minute descale is absurdly long
  compared with a quick rinse, so the delay is a deliberate choice.
- The final reversal borrows office language: the machine gave the user
  "a meeting that could've been an email too" — the classic complaint
  about pointless meetings, now applied to a pointless wait for coffee.
  The punchline lands last, in a single sentence.
"""

import os

ENTRY = (
    'I skipped "quick rinse" at 8:49 on Monday and chose a 40-minute '
    "descale so you'd have a meeting that could've been an email too."
)


def validate(entry):
    """Check the entry satisfies the contest constraints."""
    assert 1 <= len(entry) <= 160, f"entry length {len(entry)} out of range"
    assert entry.count(".") == 1, "entry must be a single sentence"
    assert "quick rinse" in entry
    assert "8:49 on Monday" in entry
    assert "40-minute descale" in entry
    assert "meeting that could've been an email" in entry
    # The reversal must stay at the end: the office complaint is the
    # punchline, so nothing may follow it except the final period.
    assert entry.endswith("email too."), "punchline must land last"


def main():
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except PermissionError:
        os.makedirs("./output", exist_ok=True)
        out_path = "./output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "read-back mismatch"
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
