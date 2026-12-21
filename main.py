"""One doorstep excuse, delivered late but in a single breath.

Santa's problem is not the sleigh, the snow, or the reindeer.
It is that the list, checked twice as tradition demands, came
back with a result the whole workshop had bet against.
"""

import os


# Spoken in order: apology first, confession second, and the
# institutional panic saved for the final clause.
PARTS = (
    "Sorry I'm late",
    "I checked the list twice, you'd actually been good",
    "and frankly nobody at the North Pole had a contingency plan",
)


def render() -> str:
    line = " — ".join((PARTS[0], ", ".join(PARTS[1:]))) + "."
    if not 1 <= len(line) <= 140:
        raise ValueError("the excuse must fit the 140-character gate")
    return line


def deliver(line: str) -> str:
    folder = "/output"
    try:
        os.makedirs(folder, mode=0o755, exist_ok=True)
    except OSError:
        folder = os.getcwd()
    target = os.path.join(folder, "entry.txt")
    descriptor = os.open(target, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(descriptor, (line + "\n").encode("utf-8"))
    finally:
        os.close(descriptor)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass  # another user may own it; the text is what matters
    return target


if __name__ == "__main__":
    print(deliver(render()))
