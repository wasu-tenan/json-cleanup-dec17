# JSON Cleanup Dec 17 — One Program, Perfect Output

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun rank](https://make.fun/badge/rank.svg?slug=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88&owner=wasu-tenan&repo=json-cleanup-dec17)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun reward](https://make.fun/badge/reward.svg?slug=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88&owner=wasu-tenan&repo=json-cleanup-dec17)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

A Node.js 22, standard-library-only program that reads a JSON array of
objects from stdin, keeps the first record for each `id` (later duplicates
with different data are dropped), sorts survivors by ascending numeric
`id` — negatives and large safe integers included — and writes the JSON
array to stdout with every field preserved. One Set pass, one
overflow-safe comparator, no stdout noise; `[]` in, `[]` out.

`solution.js` is the program; `main.py` writes that same program text to
`/output/entry.txt`. `candidates.md` compares four variants (Set+push,
Map, filter+findIndex, sort-then-dedupe) and why the Set version wins.
