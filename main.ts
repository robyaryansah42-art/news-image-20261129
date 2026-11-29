// THE WORLD TODAY — entry for make.fun news-image-20261129 (Node 22, stdlib only).
//
// The front page is drawn by draw_frontpage.py and shipped in this repo as
// entry.png. This program copies it to the output directory the grader
// provides and reports any gate limit it breaks, so a local run shows the
// problem before submitting.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);

const bytes = readFileSync(SRC);
const problems = checkPicture(bytes, { maxBytes: 1048576, maxSide: 1024 });
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: ${p}`);
} else {
  const dims = pngDims(bytes);
  console.error(`main.ts: entry.png OK (${bytes.length} bytes, ${dims.w}x${dims.h})`);
}
const dest = join(OUT_DIR, "entry.png");
copyFileSync(SRC, dest);
// The grader runs this program twice and compares the two outputs byte for
// byte, so confirm the copy landed exactly: re-read it and compare.
const copied = readFileSync(dest);
if (!copied.equals(bytes)) {
  console.error("main.ts: copied entry.png differs from the repository file");
  process.exit(1);
}

// ---- gate-limit checks, written for this entry ----

/** Every gate limit the picture bytes break, as one line each; [] when fine. */
function checkPicture(b, limits) {
  const found = [];
  if (b.length > limits.maxBytes) {
    found.push(`too big: ${b.length} bytes (max ${limits.maxBytes})`);
  }
  const dims = pngDims(b);
  if (dims === null) {
    found.push("not a PNG (first bytes are not the PNG signature)");
  } else if (dims.w > limits.maxSide || dims.h > limits.maxSide) {
    found.push(`too large: ${dims.w}x${dims.h} pixels (max ${limits.maxSide}x${limits.maxSide})`);
  } else if (dims.w < 1 || dims.h < 1) {
    found.push(`empty picture: ${dims.w}x${dims.h} pixels`);
  }
  return found;
}

/** Width and height from a PNG's IHDR chunk, or null when not a PNG. */
function pngDims(b) {
  const SIG = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24) return null;
  for (let i = 0; i < 8; i++) if (b[i] !== SIG[i]) return null;
  if (b.toString("ascii", 12, 16) !== "IHDR") return null;
  return { w: b.readUInt32BE(16), h: b.readUInt32BE(20) };
}
