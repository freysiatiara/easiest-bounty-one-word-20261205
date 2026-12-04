"""One-word bounty entry.

Writes exactly one word to the output file. The output path comes from
MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

WORD = "Petrichor"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    if not WORD or any(c.isspace() for c in WORD):
        raise ValueError("WORD must be exactly one non-empty word")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
