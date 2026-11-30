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
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
