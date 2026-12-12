#!/usr/bin/env python3
"""Dog-POV one-line Yelp review entry for make.fun."""

import os
import sys

ENTRY = "★★★★★ She keeps 'emergency cheese' for me, eats standing at the open fridge at midnight, and drops the last bite 'by accident' every time. Dishonest service. I return nightly."


def main() -> None:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("midnight-cheese review slipped outside the one-line gate")
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
