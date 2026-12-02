# SPDX-License-Identifier: MIT
"""Late Line, Big Laugh entry.

Writes exactly one funny excuse for being late to work to
/output/entry.txt.

The line: the narrator did leave on time — the satnav just took
them to a job they quit years ago, so the lateness is the
navigation's fault, delivered deadpan to the boss.
"""

import os

LINE = "I left on time, but my satnav took me to the job I quit in 2019."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-140 characters.
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Round-trip check: what the grader reads must be exactly the line.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        assert f.read().strip() == text


if __name__ == "__main__":
    main()
