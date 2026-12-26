"""Entry for "Santa's Backup Reindeer: The One-Line Naming Contest".

There is only ever one Rudolph. There have been several.
"""

import os
import sys

GATE = 160  # characters the contest takes

NAME = "Rudolph"
LINE = (
    f"Santa's backup reindeer is named {NAME}, same as the last four, "
    "and the children must never know."
)


def faults(line):
    """Every reason the line would fail as an entry; empty when it is fine."""
    found = []
    if not 1 <= len(line) <= GATE:
        found.append(f"{len(line)} characters, the gate takes 1 to {GATE}")
    if len(line.splitlines()) != 1:
        found.append("more than one line")
    if not line.startswith(f"Santa's backup reindeer is named {NAME},"):
        found.append("the name does not come first")
    if not line.endswith("must never know."):
        found.append("something follows the secret")
    return found


def main():
    found = faults(LINE)
    if found:
        sys.exit("entry.txt not written: " + "; ".join(found))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(LINE.encode("utf-8"))
    print(f"{path}: {LINE}")


if __name__ == "__main__":
    main()
