"""Emit the Nightshift tagline as a plain-text entry file.

This program exists for one job: put the competition entry — a single
tagline for Nightshift — into a file the grading harness can read. The
tagline lives here as one literal string so the output is fully
determined by the source, with no input, no network traffic, no clock
reads, and nothing read back from disk.

The destination directory comes from the MAKEFUN_OUTPUT_DIR environment
variable when it is set; otherwise the program falls back to /output.
The entry is written to a file called entry.txt inside that directory,
terminated with a single newline.
"""

import os

# The entry: one tagline for Nightshift, thirteen words.
TAGLINE = (
    "Nightshift totals agent payments on x402, on-chain, "
    "then owns its errors in public."
)

# Where the output file lands when the environment says nothing.
DEFAULT_OUTPUT_DIR = "/output"

# The name of the file the harness looks for.
OUTPUT_FILENAME = "entry.txt"


def output_directory():
    """Pick the directory that will hold entry.txt.

    The harness points us at its working directory through the
    MAKEFUN_OUTPUT_DIR variable. A blank value is treated the same as
    an absent one, so the program never tries to write into nowhere.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    chosen = configured.strip() or DEFAULT_OUTPUT_DIR
    return chosen


def entry_text():
    """Return the exact bytes-worth of text that goes into the file.

    The tagline plus one trailing newline — nothing before it, nothing
    after it, and no extra blank line.
    """
    return TAGLINE + "\n"


def write_entry(directory):
    """Create the output directory if needed and write entry.txt.

    Returns the full path of the file that was written, so the caller
    can report where the entry ended up.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    text = entry_text()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main():
    """Run the entry writer and announce the file it produced."""
    directory = output_directory()
    path = write_entry(directory)
    print("Wrote entry to " + path)


if __name__ == "__main__":
    main()
