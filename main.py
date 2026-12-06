#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-140 characters,
single line, not only whitespace; no extra files, no network).
"""

import os

ENTRY = (
    "All 412 checks passed. I checked the code, the config, the "
    "network — everything except whether the app was actually running."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
