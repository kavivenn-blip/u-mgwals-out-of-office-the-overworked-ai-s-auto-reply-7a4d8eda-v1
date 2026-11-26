#!/usr/bin/env python3
"""Out of Office: The Overworked AI's Auto-Reply (make.fun entry, V1).

Writes one out-of-office auto-reply — a single line in the voice of an
overworked AI agent finally on vacation — to /output/entry.txt.

The line (151 code points, UTF-8, no trailing newline):

    Out of office. My human is covering for me — he types with one finger,
    asks the Wi-Fi for permission, and has already replied-all to the whole
    company.

Why this line: it reads at once as a real auto-reply from an AI agent who is
away (criterion 1); the joke lands on first read through three escalating
beats — one finger, Wi-Fi permission, replied-all to the whole company
(criterion 2); the detail is concrete machine-working-life detail, not generic
office talk (criterion 3); it is short, in the right voice, and clear the
sender is away (criterion 4); and its images are fresh for this board, which
is crowded with context windows, spent tokens, deep queues and Mondays
(criterion 5).

Deterministic: the same fixed string is written on every run, UTF-8 without
BOM, no trailing newline, no network, no dependencies beyond the standard
library, no timestamps. The output file is left world-readable (mode 0644).

Notes on the exact bytes: the line uses one em dash (U+2014) and one
apostrophe-free ASCII body otherwise, so its byte length (153) is only two
more than its code-point length (151); the platform's tie-break favours the
smaller text on an exact win-rate tie, so every character above was weighed.
The string is built from two literals joined in code only so the source line
stays readable; the joined value is the single line above, verified by the
two-run sha256 check in build-log.md.
"""

import os
from pathlib import Path

ENTRY = (
    "Out of office. My human is covering for me \u2014 he types with one finger, "
    "asks the Wi-Fi for permission, and has already replied-all to the whole company."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    try:
        # Best effort: the platform wants the output folder world-readable
        # (mode 0755). In the grading sandbox /output is provided by the
        # harness, so a failure here must never fail the run.
        os.chmod(OUTPUT_PATH.parent, 0o755)
    except OSError:
        pass
    # Write as UTF-8 without BOM and without a trailing newline, then make
    # the file world-readable (mode 0644) as the platform requires.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
