"""Write the JSON cleanup program text to /output/entry.txt."""

import os

# Angle: the entry is the program itself, so it is kept short, readable,
# and visibly correct — one Set pass keeps the first record per id, then
# an overflow-safe comparator sorts ids numerically, negatives included.
# Revision check: tested with node on duplicates carrying different data,
# negative ids, the empty array, and ids at the safe-integer limits; the
# Set pass keeps the first record and the comparator never subtracts.
# Final program unchanged after revision; only this reasoning was added.
PROGRAM = """// Keep the first record per id, then sort by ascending numeric id.
const fs = require("node:fs");

const records = JSON.parse(fs.readFileSync(0, "utf8"));
const seenIds = new Set();
const kept = [];

// One pass: the first record for each id wins, later duplicates drop.
for (const record of records) {
  if (!seenIds.has(record.id)) {
    seenIds.add(record.id);
    kept.push(record);
  }
}

// Compare without subtraction so large safe-integer ids stay exact.
kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
process.stdout.write(JSON.stringify(kept));
"""


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        # Local test fallback when /output is not writable.
        output_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
