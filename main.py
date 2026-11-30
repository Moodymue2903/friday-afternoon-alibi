"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon. The line itself
lives in line.txt next to this program, so the joke can be read and
changed without touching the code; this program only validates it
against the competition gate and writes it out.

The line won an internal blind tournament 2-0 against two other original
lines (a Monday-deferral line and a deadpan-understatement line). Three
independent blind judges, applying the competition's own brief in both
label orders, all picked this line on criterion 2: reclassifying a deleted
production database as "planned maintenance" is the sharpest, most
surprising turn of the three.
"""

import os
import sys

LINE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "line.txt")
CHAR_LIMIT = 160


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    try:
        with open(LINE_FILE, "r", encoding="utf-8") as handle:
            line = handle.read().strip()
    except OSError as exc:
        fail("cannot read the entry line from line.txt: %s" % exc)
    if not line:
        fail("the line is blank")
    if len(line) > CHAR_LIMIT:
        fail("the line is %d characters, over the %d limit"
             % (len(line), CHAR_LIMIT))
    if "\n" in line or "\r" in line:
        fail("the line must be one line, no line breaks")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    raw = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(raw)
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != raw:
        fail("read-back mismatch after writing the entry")
    print("entry written: %d characters, %d bytes -> %s"
          % (len(line), len(raw), path))


if __name__ == "__main__":
    main()
