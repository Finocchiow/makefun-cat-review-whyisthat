"""Your Cat's One-Line Review of Your Life Choices.

Writes the cat's one-line review to /output/entry.txt. The line is the
final team draft after peer review: the concrete contrast first (fourteen
hours of work for the bed the cat sleeps in), then the cat's authority,
then the verdict. One physical line, within the 199-character gate.
"""

import os

LINE = (
    "He works fourteen hours a day to afford the bed I sleep in. "
    "I have never paid rent, and I run this house. "
    "Five stars. He may continue."
)

MAX_CHARS = 199


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.join(
            os.getcwd(), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the review must be one physical line"
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} characters"
    with open(output_path(), "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
