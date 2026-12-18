#!/usr/bin/env python3
"""Write the one-line late-to-work excuse to /output/entry.txt."""

import os

ENTRY = (
    "A pigeon stole my transit card at Platform 4, rode one stop, "
    "and left me negotiating with its cousin through the turnstile glass."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must fit the 160-character brief"
    assert "\n" not in ENTRY, "entry must stay on one line"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
