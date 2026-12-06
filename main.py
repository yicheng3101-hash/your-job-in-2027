"""Your Job in 2027: The Sharpest Line.

Writes a single line -- a prediction about what AI does to a plumber's
job by 2027 -- to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The gate: entry.txt must be UTF-8 text of 1 to 140 characters, not only
white space, a single line with no setup paragraph, second sentence or
explainer. This program validates that gate itself and exits non-zero
on any violation, so a bad line can never be submitted silently.
"""

import os
import sys

LINE = "By 2027, AI will diagnose the burst pipe from the water bill, and I'll still be under the sink at 2 a.m. in someone else's sewage."

MAX_CHARS = 140


def main() -> int:
    # Gate: one line, 1-140 characters, not only white space.
    if not LINE or not LINE.strip():
        print("error: line is empty or only white space", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS:
        print(
            "error: line is %d characters, over the %d cap"
            % (len(LINE), MAX_CHARS),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Round-trip: read back what was written and re-check the gate, so a
    # partial write or encoding surprise fails loudly instead of shipping.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("error: entry.txt does not match the validated line", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
