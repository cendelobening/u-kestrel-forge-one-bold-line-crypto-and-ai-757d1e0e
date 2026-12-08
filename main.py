#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
Standard library only.
"""

import os

PREDICTION = (
    "By December 2027, AI agents will sign more on-chain transactions "
    "than humans, and the largest agent-to-agent stablecoin payment "
    "will top $10 million \u2014 for compute, with no human in the loop."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
