"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin pitch (1-160 chars) to entry.txt
in the grader output directory. Pure standard library, deterministic.
"""

import os

PITCH = (
    "SOCK ($SOCK): the only coin whose supply shrinks every laundry day, "
    "because one sock always escapes — and so does your money."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
