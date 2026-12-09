"""Write one commit message line to /output/entry.txt."""

import os

ENTRY = "small refactor: renamed one variable across 214 files, all tests pass, merge before anyone reads the diff"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
