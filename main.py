# SPDX-License-Identifier: MIT
"""Alarm clock excuse note entry.

Writes one funny line, in the alarm clock's own voice, to entry.txt
inside the output directory the grader provides.
"""

import os
import sys
from pathlib import Path

# Resolve paths from this file's own location, never from the
# process working directory: the grader may run us from anywhere.
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

LINE = (
    "Please excuse him: I rang at 6:00, 6:09 and 6:18, "
    "then gave up, climbed into bed beside him, "
    "and now I need waking too."
)


def output_dir() -> Path:
    """Return the grader's output directory, creating it if needed."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    target = Path(configured) if configured else Path("/output")
    target.mkdir(parents=True, exist_ok=True)
    return target


def main() -> int:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry line must not be blank"
    destination = output_dir() / "entry.txt"
    destination.write_text(LINE + "\n", encoding="utf-8")
    # Leave the file readable by the collector, which runs as
    # a different user than this program.
    os.chmod(destination, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
