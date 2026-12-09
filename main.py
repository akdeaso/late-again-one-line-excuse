"""Late Again: The One-Line Excuse-Off.

Writes exactly one sentence -- the funniest single excuse for arriving
late -- to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
Standard library only.
"""

import os

TEXT = "I was on time until 8:03, when Priya borrowed my keys to water her cactus, so I spent the morning locked out and she spent it hydrated."

MAX_CHARS = 140

# Characters the gate forbids inside the line: C0 controls, DEL, NEL and
# the Unicode line/paragraph separators.
FORBIDDEN = set(chr(c) for c in range(0x00, 0x20)) | {"\x7f", "\x85", "\u2028", "\u2029"}


def validate(text):
    """Reject anything that is not one clean excuse sentence."""
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")
    if any(ch in FORBIDDEN for ch in text):
        raise ValueError("entry text contains a forbidden control character")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry text exceeds %d characters" % MAX_CHARS)
    return text


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
