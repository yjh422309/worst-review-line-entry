"""make.fun entry: The Worst Sentence in a Code Review.

Writes the one-line entry (LINE) to entry.txt in the output dir.
"""
import os

LINE = "Nit: the function you named `finalFix_v2_REAL` is neither final, a fix, nor real, and it's in all three release branches now."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
