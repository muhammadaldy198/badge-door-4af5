"""Gate checks for the late-excuse entry text (run: python3 test_main.py)."""

from main import ENTRY_TEXT


def test_gate() -> None:
    # Gate verbatim: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY_TEXT) <= 200, len(ENTRY_TEXT)
    assert 1 <= len(ENTRY_TEXT.encode("utf-8")) <= 200
    assert ENTRY_TEXT.strip(), "entry text must not be only white space"
    # One sentence, one line, pivot as the final informative token.
    assert "\n" not in ENTRY_TEXT
    assert ENTRY_TEXT.endswith("yawning"), ENTRY_TEXT[-30:]
    assert ENTRY_TEXT.count(".") == 0, "one sentence: no full-stop tail after the pivot"
    # Spoken pass: short enough to say in one breath (design ceiling 120).
    assert len(ENTRY_TEXT) <= 120, len(ENTRY_TEXT)


if __name__ == "__main__":
    test_gate()
    print(f"PASS gate: {len(ENTRY_TEXT)} chars, ends with pivot 'yawning'")
