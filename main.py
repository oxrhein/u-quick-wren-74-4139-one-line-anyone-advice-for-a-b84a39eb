"""Write one line of advice for a fresh start to entry.txt.

The entry is a single sentence of advice for someone starting over:
throw away the spare key first, because a fresh start begins the day
you stop keeping a way back in.
"""

import os

LINE = "Throw away the spare key first \u2014 a fresh start begins the day you stop keeping a way back in."


def main():
    """Write the advice line to $MAKEFUN_OUTPUT_DIR/entry.txt.

    The gate requires UTF-8 text of 1 to 120 characters, so the line is
    asserted in range and written with no trailing newline.
    """
    assert 1 <= len(LINE) <= 120, "line must be 1-120 characters"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
