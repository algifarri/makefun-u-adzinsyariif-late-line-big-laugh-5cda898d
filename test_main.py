# SPDX-License-Identifier: MIT
"""Local test for the Late Line, Big Laugh entry.

Run: python3 -m pytest test_main.py -q  (or: python3 test_main.py)
"""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

EXPECTED = "I left on time, but my satnav took me to the job I quit in 2019."


def test_entry_is_one_valid_line():
    assert 1 <= len(EXPECTED) <= 140
    assert EXPECTED.strip()
    assert "\n" not in EXPECTED
    assert "late" in EXPECTED.lower() or "on time" in EXPECTED.lower()


def test_main_writes_entry(tmp_path, monkeypatch):
    out = tmp_path / "entry.txt"
    monkeypatch.setattr("main.OUTPUT_PATH", str(out))
    import main

    main.main()
    text = out.read_text(encoding="utf-8")
    assert text.strip() == EXPECTED
    assert 1 <= len(text.strip()) <= 140


if __name__ == "__main__":
    subprocess.run(
        [sys.executable, "-m", "pytest", __file__, "-q"], check=False
    )
