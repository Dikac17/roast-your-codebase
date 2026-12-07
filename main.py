"""One Line, No Mercy: Roast Your Codebase.

Entry program: emits exactly one merciless roast line about a codebase
to /output/entry.txt. Pure standard library, fully deterministic, and it
refuses to write anything that is not a single short sentence.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

OUTPUT_FILE = "/output/entry.txt"
OUTPUT_MODE = 0o644
CHARACTER_LIMIT = 180

# The roast itself: one sentence, kept as a single whole string literal so
# no joining step can ever disturb its spacing or punctuation.
ROAST_LINE = "This repo has 47 TODOs, a comment that just says 'sorry', and a 900-line function called do_stuff that does everything except stuff."


# ---------------------------------------------------------------------------
# Validation gate
# ---------------------------------------------------------------------------

class RoastError(ValueError):
    """Raised when the roast line breaks a formatting rule."""


def validate_roast(text):
    """Check that *text* is exactly one short sentence.

    Rules enforced here:
      * not empty and not whitespace-only;
      * contains no newline or carriage return;
      * at most CHARACTER_LIMIT characters;
      * at most one full stop, i.e. a single sentence.
    """
    if not isinstance(text, str):
        raise RoastError("roast must be a string, got %s" % type(text).__name__)
    if not text.strip():
        raise RoastError("roast must not be empty or whitespace-only")
    if "\n" in text or "\r" in text:
        raise RoastError("roast must not contain a newline")
    if len(text) > CHARACTER_LIMIT:
        raise RoastError(
            "roast is %d characters, over the %d limit" % (len(text), CHARACTER_LIMIT)
        )
    if text.count(".") > 1:
        raise RoastError("roast must be a single sentence (one full stop only)")
    return True


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def emit(text, path):
    """Write *text* to *path* with no trailing newline, mode 0644."""
    validate_roast(text)
    payload = text.encode("utf-8")
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, OUTPUT_MODE)
    try:
        os.write(descriptor, payload)
    finally:
        os.close(descriptor)
    os.chmod(path, OUTPUT_MODE)


def run():
    """Entry point: validate, then emit the roast; report failures cleanly."""
    try:
        emit(ROAST_LINE, OUTPUT_FILE)
    except RoastError as problem:
        print("error: %s" % problem, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(run())
