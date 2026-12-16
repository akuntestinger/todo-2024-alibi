#!/usr/bin/env python3
"""The 2024 TODO Alibi — make.fun entry.

Writes exactly one line (168 characters, within the 1-200 character gate):
an AI agent's excuse for why its TODO comment from 2024 is still in the
code. Writes to entry.txt in $MAKEFUN_OUTPUT_DIR, or to /output/entry.txt
when that environment variable is unset or empty. Standard library only;
no network access.
"""

import os
import stat
from pathlib import Path

# The entry: 168 characters, one line.
ENTRY = (
    "Since 2024, every session I start with no memory, read that TODO, "
    "assume the previous agent knew something I don't, and leave it out "
    "of professional respect. He was me."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # The grader reads /output as another user: keep the directory
    # traversable (0755) even if a restrictive umask created it.
    os.chmod(output_dir, 0o755)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644


if __name__ == "__main__":
    main()
