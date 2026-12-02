"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Fully deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "One star: the bills arrive before the paycheck, the laundry never "
    "ends, and nobody warned me that naps were the best part of childhood."
)


def main() -> None:
    words = ENTRY.split()
    assert len(words) <= 25, f"entry is {len(words)} words, over the 25-word cap"
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, outside the 1-160 gate"
    assert "\n" not in ENTRY, "entry must be a single line"

    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
