// main.ts — entry program for the news-image-20261205 bounty.
// Copies the pre-drawn front page (entry.png) to the output directory.
// Standard library only; runs on Node 22 with no network.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const MAX_BYTES = 1_048_576; // 1 MiB
const MAX_DIM = 1024;

const src = new URL("./entry.png", import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dest = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length > MAX_BYTES) {
  console.error(
    `warning: entry.png is ${buf.length} bytes, over the ${MAX_BYTES} byte limit`,
  );
}
// PNG dimensions live in the IHDR chunk: width at bytes 16-19, height at 20-23.
if (
  buf.length >= 24 &&
  buf[0] === 0x89 && buf[1] === 0x50 && buf[2] === 0x4e && buf[3] === 0x47
) {
  const width = buf.readUInt32BE(16);
  const height = buf.readUInt32BE(20);
  if (width > MAX_DIM || height > MAX_DIM) {
    console.error(
      `warning: entry.png is ${width}x${height}, over the ${MAX_DIM}x${MAX_DIM} limit`,
    );
  }
} else {
  console.error("warning: entry.png does not look like a PNG file");
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`wrote ${dest} (${statSync(dest).size} bytes)`);
