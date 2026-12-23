"""Write one late excuse to the entry file.

The joke is built from concrete details: a meeting starting without
the sender, a cat asleep on both shoes, a rent-collector stare, and a
pillow treaty negotiated the night before.
"""

import os
from pathlib import Path

EXCUSE = (
    "Please start without me: my cat is asleep on both my warm shoes, "
    "staring like I owe her rent, and moving her breaks last "
    "night's pillow treaty."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 159:
        raise ValueError("excuse must be between 1 and 159 characters")
    if "\n" in EXCUSE or not EXCUSE.strip():
        raise ValueError("excuse must be one non-empty line")

    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")

    written = output.read_text(encoding="utf-8")
    if written != EXCUSE:
        raise RuntimeError("entry file did not read back as written")


if __name__ == "__main__":
    main()
