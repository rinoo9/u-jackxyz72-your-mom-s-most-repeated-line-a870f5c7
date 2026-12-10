"""Your Mom's Most Repeated Line — make.fun entry.

Writes the one sentence my mom repeats most often, word for word
the way she says it, to entry.txt in the output directory.
"""

import os

LINE = (
    "Makan dulu, nasinya sudah dingin di meja tuh "
    "\u2014 kamu pulang langsung main HP, makan pun sambil main HP."
)


def main():
    line = LINE.strip()
    if len(line) > 200:
        raise ValueError("line is over 200 characters: %d" % len(line))
    if "\n" in line:
        raise ValueError("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
