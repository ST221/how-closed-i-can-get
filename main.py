"""Entry for "The Funniest One-Line Excuse Your Elevator Gave for Stopping Between Floors".

One passenger, one button. The elevator did what it was asked, 41 times over.

The first version wrote the line without looking at it. The brief wants the elevator's own
voice, an excuse for stopping between floors, a petty detail and a punchline in the back
half, all on one clean line, so each of these is tested before entry.txt is written.
"""

import os
import sys

MOST = 160  # characters the gate takes
EXCUSE = (
    "I stopped between 4 and 5 because Mr. Pruitt hit Door Close 41 times,"
    " and I wanted him to see how closed I can get."
)
GRUDGE = "Mr. Pruitt hit Door Close"
PUNCH = "how closed I can get."


def faults(line):
    found = []
    if not 1 <= len(line) <= MOST:
        found.append(f"{len(line)} characters, the gate takes 1 to {MOST}")
    if line != line.strip() or len(line.splitlines()) != 1:
        found.append("not one clean line")
    if line[:1] in "\"'":
        found.append("quotation marks around the line")
    if not line.startswith("I stopped between"):
        found.append("the elevator does not say it stopped between floors")
    if GRUDGE not in line:
        found.append("the grudge has no name")
    if not line.endswith(PUNCH) or line.find(PUNCH) < len(line) // 2:
        found.append("the punchline is not at the end")
    return found


def main():
    found = faults(EXCUSE)
    if found:
        sys.exit("entry.txt not written: " + "; ".join(found))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = EXCUSE.encode("utf-8")
    with open(path, "wb") as out:
        out.write(data)
    with open(path, "rb") as back:
        if back.read() != data:
            sys.exit("entry.txt does not read back as written")


if __name__ == "__main__":
    main()
