// Keep the first record per id, then sort by ascending numeric id.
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
