"""Vibe Check entry for make.fun bounty u-pucuys-vibe-check-d15fe71b.

Writes one line naming the vibe this codebase gives off to
/output/entry.txt. Standard library only; no network, no clock,
no randomness; deterministic.
"""

import os
import shutil

TEXT = (
    "My codebase smells like a fridge full of leftovers labelled "
    "'TODO: eat later' \u2014 everything expired in 2019."
)


def main():
    os.makedirs("/output", exist_ok=True)
    # Clear only the contents of /output, never the directory itself.
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
