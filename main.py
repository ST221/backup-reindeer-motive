"""Entry for "Santa's Backup Reindeer: The One-Line Naming Contest".

Rudolph had an accident. The understudy is ready, and has been for some time.
"""

import os
import sys

MOST = 160  # characters the gate takes

ACCIDENT = "Rudolph fell down the stairs"
NAME = "Motive"
LINE = f"{ACCIDENT}, so leading Santa's sleigh tonight is his backup reindeer, {NAME}."


def problem(line):
    """What keeps the line from working as a name joke, or None."""
    if len(line) > MOST or len(line.splitlines()) != 1:
        return f"{len(line)} characters, one line of {MOST} allowed"
    if "backup reindeer" not in line or "Santa" not in line:
        return "nobody can tell whose reindeer this is"
    if line.count(NAME) != 1 or not line.endswith(f", {NAME}."):
        return "the name has to come once, and last"
    return None


def main():
    wrong = problem(LINE)
    if wrong:
        sys.exit(f"entry.txt not written: {wrong}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "wb") as out:
        out.write(LINE.encode("utf-8"))
    print(f"{path}: {LINE}")


if __name__ == "__main__":
    main()
