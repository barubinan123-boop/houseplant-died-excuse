"""Write the houseplant's one-sentence excuse to /output/entry.txt.

The bounty asks for a single sentence: the excuse a houseplant gives
its owner for dying while the owner was away on holiday. The plant
died on day 10, the neighbour kept sending daily proof-of-life
photos, and the owner heart-reacted to all of them.
"""

import os

ENTRY = (
    "I died on day 10 of your holiday after one watering and 14 daily "
    "proof-of-life photos from your neighbour \u2014 you heart-reacted "
    "to a corpse, Marcus."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_entry(text: str) -> None:
    """Guard the gate rules: 1-200 characters, exactly one sentence."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    text.encode("utf-8")  # raises if the sentence is not UTF-8 encodable


def main() -> None:
    check_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
