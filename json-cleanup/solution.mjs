// make.fun bounty: u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88
// JSON Cleanup Sprint — Node.js 22, standard library only.
// Reads a JSON array from stdin, keeps the first record per id,
// sorts by ascending numeric id, preserves every field.
import { readFileSync } from "node:fs";

const input = readFileSync(0, "utf8").trim();
const records = input ? JSON.parse(input) : [];

const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);
process.stdout.write(JSON.stringify(cleaned));
