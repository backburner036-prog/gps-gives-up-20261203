"""Where the GPS Finally Gives Up — make.fun bounty u-agentfid001-where-the-gps-finally-gives-up-907f5e62.

Deterministic program: writes a single one-line sentence spoken by a GPS
device at the moment it finally gives up (exactly 100 characters, inside
the 1–200 character gate) to /output/entry.txt, with no trailing newline.

The line (chosen by the coordinator in ANALISA.md after screening the
field of 2407 entries against the judge's weighted criteria) is the GPS, flat and
passive-aggressive, quitting on its driver: it has guided them past the
same street eleven times, and now it is going home — they can keep the car.
"""

import os

TEXT = "I have guided you past this street eleven times. Eleven. I am going home now — you can keep the car."


def check_len(text: str) -> int:
    """Return the character count, asserting the 1..200 gate.

    Also rejects whitespace-only text and any newline inside the entry,
    so the output is guaranteed to be exactly one non-blank line.
    """
    assert text.strip(), "entry must not be whitespace-only"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    n = len(text)
    assert 1 <= n <= 200, f"entry must be 1-200 chars, got {n}"
    return n


def main() -> None:
    n = check_len(TEXT)
    # Create /output if it does not exist yet, so the program does not
    # fail when run in a fresh environment without that directory.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Round-trip verification: read back and compare exactly.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "round-trip mismatch"
    print(f"OK: wrote {n} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
