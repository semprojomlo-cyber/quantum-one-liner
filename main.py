"""Quantum One-Liner Sprint entry for make.fun.

Running this program writes my one funny line spoken by a
quantum computer into /output/entry.txt.
"""

import os

TEXT = "I asked the quantum computer for a straight answer and it said: 'Yes, no, and I am offended you would collapse me into one.'"


def save_entry() -> None:
    # The harness expects the entry at /output/entry.txt.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    save_entry()
