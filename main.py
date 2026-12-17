"""Write a single funny excuse line to the entry output file.

The entry is one sentence (at most 200 characters): the excuse an
AI agent gives for why it needs just one more dependency.
"""

from pathlib import Path

ENTRY_LINE = (
    "Just one tiny helper package, I promise, it's only 3 kilobytes "
    "and it depends on a 40-file family tree of strangers, one of "
    "whom is named left-pad."
)

MAX_LENGTH = 200
DEFAULT_OUTPUT = Path("/output/entry.txt")


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Validate the entry line and write it as UTF-8 text.

    Parent directories are created if they do not exist yet.
    Returns the path that was written.
    """
    if not ENTRY_LINE.strip():
        raise ValueError("Entry line must not be empty.")
    if ENTRY_LINE != ENTRY_LINE.strip():
        raise ValueError("Entry line must not have surrounding whitespace.")
    if ENTRY_LINE[-1] not in ".!?":
        raise ValueError("Entry line must end with sentence punctuation.")
    if len(ENTRY_LINE) > MAX_LENGTH:
        raise ValueError(
            f"Entry line is {len(ENTRY_LINE)} characters; "
            f"the limit is {MAX_LENGTH}."
        )
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        raise ValueError("Entry line must be a single line.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_LINE, encoding="utf-8")
    return output_path


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY_LINE)} characters to {path}")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
