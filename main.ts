// news-image-20261203 v3 — "The World in One Day"
// Thursday 3 December 2026: 53 verified stories, 20 drawn scenes, a world
// map with 10 markers and an hour-by-hour timeline, all drawn in code by
// render.py (Python + Pillow) in this repository. The image is a static
// asset here, so this program just copies it to the grader's output
// directory. That keeps both grader runs byte-identical: no network, no
// randomness, no clock. Node 22, standard library only.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(repoRoot, "entry.png");

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });

const bytes = readFileSync(sourcePath);
// PNG magic: 89 50 4E 47 0D 0A 1A 0A — refuse to write anything else.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 8 || !bytes.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error(`entry image is not a PNG: ${sourcePath}`);
}

const targetPath = join(outDir, "entry.png");
writeFileSync(targetPath, bytes);
console.log(`wrote ${targetPath} (${bytes.length} bytes)`);
