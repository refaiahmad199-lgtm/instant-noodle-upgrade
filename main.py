"""Emit the noodle upgrade as a single plain-text file."""

import os

UPGRADE = (
    "Toast the dry seasoning in a teaspoon of hot oil for 20 seconds, "
    "pour it sizzling over the drained noodles, then fold in crushed "
    "peanuts and lime zest."
)


def emit():
    folder = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(UPGRADE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    emit()
