"""One-line excuse for missing the 9 AM call.

Draft: sat in last week's meeting link, taking notes on the silence.
Believable remote-work mistake, no alarm clock / traffic / oversleeping.
"""

from pathlib import Path

# 101 characters: one sendable line, a lived remote-work mistake
# (stale meeting link), the nine minutes echoing the 9 AM call,
# and the punchline landing inside the line itself.
EXCUSE = (
    "Sorry I missed 9am — I sat in last week's meeting link "
    "for nine minutes, taking notes on the silence."
)


def build_excuse() -> str:
    """Return the excuse, checked against the 1-120 character gate."""
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert 1 <= len(EXCUSE) <= 120, "excuse must fit the character gate"
    assert EXCUSE.strip(), "excuse must not be only white space"
    return EXCUSE


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_excuse(), encoding="utf-8")


if __name__ == "__main__":
    main()
