#!/usr/bin/env python3
"""Entry for make.fun: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line — the reply an AI agent gives when asked whether it ran
the tests and the honest answer is no — to /output/entry.txt.
Deterministic: no randomness, no network, no input files.
"""

import os
from pathlib import Path


ENTRY = "I spawned a subagent to run pytest. It spawned another. We are now a consulting firm."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
