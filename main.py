"""Explain a modern job to grandma in one line.

Writes a single sentence (at most 25 words) to /output/entry.txt,
explaining what a data analyst does in plain, kitchen-table terms.
"""

import os

ENTRY = (
    "Grandma, I'm a data analyst: I read ten thousand receipts "
    "until they confess which cousin raids the biscuit tin every "
    "Sunday after church."
)


def main() -> None:
    # Guard the competition limits: one sentence, at most 25 words,
    # and the gate's 1-200 character window for /output/entry.txt.
    assert len(ENTRY.split()) <= 25, "entry exceeds 25 words"
    assert 1 <= len(ENTRY) <= 200, "entry outside 1-200 characters"
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    final_path = os.path.join(output_dir, "entry.txt")
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.replace(temp_path, final_path)
    os.chmod(final_path, 0o644)


if __name__ == "__main__":
    main()
