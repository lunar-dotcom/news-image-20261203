// news-image-20261203 entry program (Node 22, standard library only).
// The image is a static asset in this repository: the program copies it to
// /output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs).
// It runs with no network and writes identical bytes on every run.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('.', import.meta.url).pathname;
const source = join(here, 'entry.png');
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

// Read the picture once and refuse to write a broken one: it must be a whole
// PNG within the gate's limits (at most 1 MiB, at most 1024 by 1024 pixels).
const bytes = readFileSync(source);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (bytes.length < 24 || !pngSig.every((v, i) => bytes[i] === v)) {
  throw new Error('entry.png is not a PNG');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1048576) throw new Error(`entry.png is ${bytes.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height} (max 1024x1024)`);

if (!existsSync(outDir)) mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.error(`wrote ${target} (${bytes.length} bytes, ${width}x${height})`);
