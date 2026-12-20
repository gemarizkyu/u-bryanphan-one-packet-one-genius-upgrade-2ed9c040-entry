"""Write one sentence naming the best instant-noodle upgrade to entry.txt.

Deterministic: the same sentence, byte for byte, on every run.
No randomness, no network access, no clock, no input files.
"""

import os

SENTENCE = (
    "Whisk an egg yolk with a spoon of mayonnaise in the bowl, then pour in "
    "the steaming noodles so the broth turns silky, golden and glossy, "
    "clinging like ramen-shop tonkotsu."
)


def main():
    assert 1 <= len(SENTENCE) <= 180, len(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
