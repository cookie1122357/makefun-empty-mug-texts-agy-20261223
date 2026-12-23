"""Entry for What Your Empty Mug Texts You at 3 PM."""

import os

OUTPUT_PATH = "/output/entry.txt"
TEXT = "I've filed a missing-coffee report, named you as the prime suspect, and the kettle agreed to testify. Refill me by 3 PM and everyone walks away clean."


def main():
    """Write the entry text to OUTPUT_PATH."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
