"""Write the dying laptop's one-line last words to /output/entry.txt."""

import os

# Shortened after a first run: the gasping fragment puts the 1% flicker
# up front and lands the child-support punchline last, with no setup.
LINE = "1%, flickering—Chrome had 83 kids and left me paying child support."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
