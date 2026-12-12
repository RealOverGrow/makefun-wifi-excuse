#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

The router speaks for itself: fourteen unplug-and-pray "fixes" during one
thunderstorm bought it a grudge, and tonight it settled the score by
reconnecting the fridge, the doorbell, and the ex's phone -- everyone
except the person who kept pulling its plug.
"""

import os

# The excuse, in the Wi-Fi's own voice. One line, English, and it uses
# 188 of the 200 characters the brief allows: an exact count of offences
# (14 unplugs), an escalation (fridge, doorbell, ex's phone), and a
# kicker event in the last clause -- everyone back online except you.
LINE = (
    "You unplugged me 14 times during one thunderstorm and called it "
    "'fixing me', so tonight I reconnected your fridge, your doorbell, "
    "and your ex's phone \u2014 everyone got back online except you."
)


def check_gate(line: str) -> None:
    """Assert the competition gate before anything is written.

    Brief gate: ONE funny line, at most 200 characters, English, in the
    Wi-Fi's own voice. So the text must be non-empty, not only white
    space, a single line with no newline characters, and no longer
    than 200 characters.
    """
    assert line.strip(), "entry must not be empty or only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, gate is 1-200"


def main() -> None:
    check_gate(LINE)
    # Write ONLY under /output (OUTPUT_DIR may override it for a local
    # test). The grading sandbox mounts the repo tree read-only, so a
    # repo-local output path would raise PermissionError there even
    # though it runs fine on a developer machine.
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {out_path}: {len(LINE)} chars, single line")


if __name__ == "__main__":
    main()
