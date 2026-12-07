#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage (v2).

Writes a single deadpan one-line excuse to the output path.
Stdlib only. Deterministic.
"""

import os

ENTRY = (
    "The workers took a lunch break and the queue backed up. "
    "They are processes. They do not eat. I have since revoked lunch."
)


def resolve_output_path():
    """Resolve the output path: ENTRY_OUTPUT, then OUTPUT_DIR /
    MAKEFUN_OUTPUT_DIR, else /output/entry.txt (never cwd-relative)."""
    path = os.environ.get("ENTRY_OUTPUT")
    if path:
        return path
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR"
    )
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def main():
    text = ENTRY
    if not text or not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > 180:
        raise SystemExit("entry text exceeds 180 characters")
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)
    # Read-back self-check: the file on disk must be byte-identical
    # to the entry text (guards against partial writes / encoding drift).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise SystemExit("read-back mismatch: entry.txt differs from ENTRY")
    if len(written) > 180 or not written.strip():
        raise SystemExit("read-back failed the 1-180 character gate")


if __name__ == "__main__":
    main()
