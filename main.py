"""Write the JSON cleanup program (Node.js 22 source) to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

PROGRAM = r'''// JSON cleanup (Node.js 22, stdlib only): keep the first record per
// id, sort by ascending numeric id, keep every field.
// [{"id":2,"a":1},{"id":-1},{"id":2,"a":9}] -> [{"id":-1},{"id":2,"a":1}]

function cleanRecords(records) {
  // One O(n) pass: the first record per id is kept whole; later
  // duplicates are dropped, whatever data they carry.
  const seenIds = new Set();
  const kept = [];
  for (const record of records) {
    if (!seenIds.has(record.id)) {
      seenIds.add(record.id);
      kept.push(record);
    }
  }
  // Numeric compare, never string order: -7 < 2 < 10.
  return kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
}

// Event-based stdin needs no import: runs as CommonJS or ES module.
const chunks = [];
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(Buffer.concat(chunks).toString());
  process.stdout.write(JSON.stringify(cleanRecords(records))); // [] -> []
});
'''


def main():
    assert 1 <= len(PROGRAM) <= 1000, len(PROGRAM)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PROGRAM)


if __name__ == "__main__":
    main()
