"""Entry generator for u-kestrel-forge-one-line-2027-the-bold-bitcoin-and-ai-4dab2a0f.

Writes the competition entry to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable). Python 3 standard library only,
deterministic: the same input always produces the same bytes.
"""

import os

ENTRY = 'By 2027 Bitcoin tops $250,000 as AI agents settle payments in BTC, and the first AI-run fund beats every human hedge fund, verifiable on-chain.'

MAX_CHARS = 180


def self_check():
    """Enforce the kit gate on ENTRY before writing anything."""
    if not isinstance(ENTRY, str):
        raise ValueError("ENTRY must be a string")
    ENTRY.encode("utf-8")  # raises if not valid UTF-8-encodable text
    if ENTRY != ENTRY.strip():
        raise ValueError("ENTRY has leading or trailing whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    if "  " in ENTRY:
        raise ValueError("ENTRY contains consecutive spaces")
    # No control characters may hide inside the entry: they are invisible
    # in most renderers yet break strict single-line consumers.
    if any(ord(c) < 0x20 or ord(c) == 0x7F for c in ENTRY):
        raise ValueError("ENTRY contains a control character")
    # The scorer gates on the whole file, ENTRY plus the trailing newline.
    content = ENTRY + "\n"
    if not 1 <= len(content) <= MAX_CHARS:
        raise ValueError(
            "entry file would be %d chars, limit is %d" % (len(content), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("ENTRY must not be only whitespace")
    return ENTRY


def main():
    text = self_check()
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    if os.path.isdir(out_path):
        raise SystemExit("ENTRY_OUTPUT %r is a directory" % out_path)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
