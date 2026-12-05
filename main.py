"""Indonesia in One Line - make.fun entry.

Board: Indonesia in One Line
Slug: u-rainaaprilia-indonesia-in-one-line-13ce195d

This program writes a single line capturing Indonesia in one breath:
17,000 islands, a volcano sunrise, the world's best rendang shared with
a family that just adopted you, and a reef dive before dinner.

Gate: the entry must be 1-280 chars; this entry is 173 chars (plus a
trailing newline in entry.txt), so it sits comfortably inside the cap.
"""

import os

ENTRY_TEXT = "Indonesia: 17,000 islands where you can greet the sunrise on a volcano, lunch on the world's best rendang with a family that just adopted you, and dive a reef before dinner."

OUTPUT_FILENAME = "entry.txt"


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_FILENAME)
    # The trailing newline is part of the entry contract: entry.txt holds
    # the entry text plus exactly one trailing newline.
    text_to_write = ENTRY_TEXT + "\n"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text_to_write)


if __name__ == "__main__":
    main()
