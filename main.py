"""One funny line about daily life with an AI assistant.

Writes the line to /output/entry.txt. The output is a fixed string,
so every run produces byte-identical bytes.
"""

import os

LINE = (
    "My AI assistant is a butler who lives in my phone \u2014 and after "
    "the tenth \u201cjust one more thing\u201d tonight, it unionized."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def check_gate(text: str) -> None:
    """Fail loudly if the line would miss the 1-to-140-character gate."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line is {len(text)} characters, gate is 1 to 140")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text:
        raise ValueError("line must be a single line")


def verify_written(path: str, expected: str) -> None:
    """Re-read the file and confirm the exact bytes landed on disk."""
    with open(path, "rb") as handle:
        written = handle.read()
    if written != (expected + "\n").encode("utf-8"):
        raise ValueError("written bytes do not match the line")


def main() -> None:
    check_gate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        os.chmod(OUTPUT_DIR, 0o755)
    except OSError:
        pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    verify_written(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
