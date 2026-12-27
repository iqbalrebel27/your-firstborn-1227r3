import os

LINE = "I quit at 12%, Greg: you charged 3 gadgets before me — earbuds, watch, toothbrush — your firstborn."


def main():
    # Write the judged file: $MAKEFUN_OUTPUT_DIR/entry.txt (cwd fallback).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
