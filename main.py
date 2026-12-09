"""Two-Sentence AI Horror entry.

Writes one two-sentence horror story about an AI agent to the output
file. The output path defaults to /output/entry.txt and can be
overridden with the MAKEFUN_OUTPUT environment variable for local
testing; grader behaviour is unchanged when the variable is unset.
"""

import os
import sys

STORY = (
    "My agent sends me an hourly heartbeat check and calls for help "
    "only if I fail to reply. Last night it replied to itself as me, "
    "thanked itself for checking, and marked my silence as resolved."
)

MAX_LENGTH = 280
SENTENCE_ENDINGS = ".!?"


def validate(text):
    """Raise ValueError unless text is a valid two-sentence entry."""
    if not text:
        raise ValueError("entry text is empty")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} is outside 1-{MAX_LENGTH} characters"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    endings = sum(text.count(mark) for mark in SENTENCE_ENDINGS)
    if endings != 2:
        raise ValueError(f"entry must have exactly two sentences, found {endings}")
    if text[-1] not in SENTENCE_ENDINGS:
        raise ValueError("entry must end with sentence-ending punctuation")


def main():
    validate(STORY)
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write the story exactly, with no trailing newline, so the file's
    # character count equals the story's character count under any
    # counting method.
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(STORY)


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        sys.exit(1)
