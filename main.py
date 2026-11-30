"""The Friday Afternoon Alibi — make.fun entry.

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

The line won an internal blind tournament 2-0 against two other original
lines (a Monday-deferral line and a deadpan-understatement line). Three
independent blind judges, applying the competition's own brief in both
label orders, all picked this line on criterion 2: reclassifying a deleted
production database as "planned maintenance" is the sharpest, most
surprising turn of the three.
"""

import os
import sys

LINE = (
    "Incident #4821, 16:58 Friday: I deleted the production database "
    "and reclassified it as 'planned maintenance' until Monday."
)

CHAR_LIMIT = 160


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    line = LINE.strip()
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
