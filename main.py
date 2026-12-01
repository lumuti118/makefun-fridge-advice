"""make.fun entry: Your Fridge's Worst Advice.

Writes the one-liner entry to OUTPUT_DIR/entry.txt (UTF-8, no trailing
newline), exactly as submitted for the bounty.

The line is a single sentence of terrible advice from a smart fridge:
133 characters, inside the competition's 1-280 character gate.
"""

import os

ENTRY = """The smoke alarm is only jealous because I make things golden and it just screams, so unplug it and let me finish your toast in peace."""


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
