#!/usr/bin/env python3
"""The Monday Morning Commit Message: why production broke on Monday morning.

Writes one sentence (1-200 chars) in the voice of a git commit message
to /output/entry.txt.
Line: a Friday 17:58 "temporary" hotfix meets Monday 09:02 traffic —
214 users down, 0 tests, and one very quiet on-call channel.
"""
import os

LINE = (
    "fix(prod): Friday's 17:58 'temporary' hotfix met Monday 09:02 "
    "traffic \u2014 214 users down, 0 tests, and one very quiet on-call channel."
)


def main():
    text = LINE
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    # Self-check: must read as a commit message about Monday's break.
    assert text.startswith("fix(prod): "), "must open as a commit message"
    assert "Monday" in text and "Friday" in text, "must name both days"
    assert any(ch.isdigit() for ch in text), "must carry concrete numbers"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
