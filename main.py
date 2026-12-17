"""Write the JSON cleanup program (Node.js 22 source) to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

PROGRAM = r'''// First record per id, sorted by numeric id, fields exact; [] -> [].
// JSON.parse rounds 12345678901234567890 and turns 1.50 into 1.5,
// so such numbers keep source text; ids stay numbers to sort.
const exact = (key, value, { source }) =>
  typeof value === "number" && key !== "id" && String(value) !== source
    ? JSON.rawJSON(source)
    : value;

const chunks = [];
process.stdin.on("data", (chunk) => chunks.push(chunk));
process.stdin.on("end", () => {
  const records = JSON.parse(Buffer.concat(chunks).toString(), exact);
  // One O(n) pass: keep each id's first record whole, drop later
  // duplicates whatever they carry.
  const seenIds = new Set();
  const kept = [];
  for (const record of records) {
    if (!seenIds.has(record.id)) {
      seenIds.add(record.id);
      kept.push(record);
    }
  }
  // Numeric order (-7, 2, 10), not string order (-7, 10, 2).
  kept.sort((a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0));
  process.stdout.write(JSON.stringify(kept));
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
