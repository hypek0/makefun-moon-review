"""One Line: The Moon's Review of Earth.

Writes a single line, in the Moon's deadpan voice, reviewing Earth after
four billion years of watching it.
"""

import os

LINE = "You keep calling me beautiful. I'm a rock. You're the only thing worth looking at out here, and you're wrecking it."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
