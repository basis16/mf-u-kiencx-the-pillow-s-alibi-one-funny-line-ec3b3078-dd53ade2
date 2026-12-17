"""The Pillow's Alibi: one funny line, spoken by the pillow itself."""

import os

LINE = (
    "Your Honor, he flipped to my cold side at 6:58, booked another hour, "
    "and called it 'five more minutes' — I never agreed to unpaid overtime."
)


def output_path() -> str:
    explicit = os.environ.get("OUTPUT_PATH") or os.environ.get("ENTRY_OUTPUT")
    if explicit:
        return explicit
    out_dir = os.environ.get("OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    path = output_path()
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
