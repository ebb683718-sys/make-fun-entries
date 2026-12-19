// JSON Cleanup Sprint entry writer for make.fun
import { mkdirSync, writeFileSync } from "node:fs";

const solution = [
  'import { readFileSync } from "node:fs";',
  'const rows = JSON.parse(readFileSync(0, "utf8") || "[]");',
  "const firstById = new Map();",
  "for (const row of rows) {",
  "  if (!firstById.has(row.id)) firstById.set(row.id, row);",
  "}",
  "const cleaned = [...firstById.values()].sort((a, b) => a.id - b.id);",
  "process.stdout.write(JSON.stringify(cleaned));",
].join("\n");

if (solution.length > 1000) throw new Error("entry exceeds the 1000 character limit");
mkdirSync("/output", { recursive: true });
writeFileSync("/output/entry.txt", solution);
