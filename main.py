#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun entry.

This program writes exactly one line of at most 280 characters to
``entry.txt`` inside the output directory. The line says, in plain words,
what the entrant would spend their last $100 on and why: a concrete buy,
with real amounts and a real moment, and one honest detail at the end.

The program is deterministic: it always writes the same fixed line, takes
no input, uses no network, and imports only the standard library. The
output directory comes from the ``MAKEFUN_OUTPUT_DIR`` environment variable
when it is set, and defaults to ``/output`` otherwise. Nothing but
``entry.txt`` is ever written into that directory.
"""

import os
import sys

# The entry line. One line, well under 280 characters: a concrete spend
# (a $24 cake, a thrift-store dress, gas for the drive) on a real moment
# (a daughter's birthday party), closing on the honest detail that she
# should never know it was the last $100.
ENTRY = (
    "I'd spend my last $100 on my daughter's birthday: a $24 cake, "
    "a thrift-store dress, and gas to get her to the party \u2014 because "
    "she should never know it was my last $100."
)


def main():
    """Write the entry line to ``entry.txt`` in the output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    # A single line: the entry plus one trailing newline, nothing else.
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print("wrote %s (%d characters)" % (target, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
