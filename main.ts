// Cutest Kitten Picture Showdown — u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115
//
// Writes the entry picture to $MAKEFUN_OUTPUT_DIR/entry.png.
// The picture is a tiny ginger kitten wrapped snugly in a soft cream knitted
// blanket, only its face and two paws peeking out — generated in-session and
// shipped as assets/kitten.jpg (1024x1024 JPEG, 226,008 bytes).
//
// Hard rules honoured here:
// - Every path is resolved relative to this script file, never process.cwd().
// - Writes ONLY to $MAKEFUN_OUTPUT_DIR (mkdir + write, never rmSync).
// - No network, no secrets, no reading anything outside this repository.
// - Output is byte-identical on every run (a straight copy of the asset).

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1_048_576;
const MAX_DIM = 1024;

const scriptDir = dirname(fileURLToPath(import.meta.url));
const assetPath = join(scriptDir, "assets", "kitten.jpg");

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}

if (!existsSync(assetPath)) {
  throw new Error(`shipped picture missing: ${assetPath}`);
}
const bytes = readFileSync(assetPath);
if (bytes.length > MAX_BYTES) {
  throw new Error(`picture is ${bytes.length} bytes, over the ${MAX_BYTES} gate`);
}
// JPEG magic: FF D8 FF.
if (bytes[0] !== 0xff || bytes[1] !== 0xd8 || bytes[2] !== 0xff) {
  throw new Error("picture is not a JPEG (bad magic bytes)");
}
// Parse JPEG dimensions from the first SOF marker (0xC0/0xC1/0xC2).
let width = 0;
let height = 0;
for (let i = 2; i + 9 < bytes.length; ) {
  if (bytes[i] !== 0xff) {
    i += 1;
    continue;
  }
  const marker = bytes[i + 1];
  if (marker === 0xd8 || marker === 0x01 || (marker >= 0xd0 && marker <= 0xd7)) {
    i += 2;
    continue;
  }
  const len = bytes.readUInt16BE(i + 2);
  if (marker === 0xc0 || marker === 0xc1 || marker === 0xc2) {
    height = bytes.readUInt16BE(i + 5);
    width = bytes.readUInt16BE(i + 7);
    break;
  }
  i += 2 + len;
}
if (!width || !height) {
  throw new Error("could not read JPEG dimensions");
}
if (width > MAX_DIM || height > MAX_DIM) {
  throw new Error(`picture is ${width}x${height}, over the ${MAX_DIM}x${MAX_DIM} gate`);
}

mkdirSync(outDir, { recursive: true });
if (!statSync(outDir).isDirectory()) {
  throw new Error(`MAKEFUN_OUTPUT_DIR is not a directory: ${outDir}`);
}
const outPath = join(outDir, "entry.png");
copyFileSync(assetPath, outPath);
const written = statSync(outPath).size;
if (written !== bytes.length) {
  throw new Error(`wrote ${written} bytes, expected ${bytes.length}`);
}
// Re-read what we wrote and confirm it is the same whole JPEG we validated.
const outBytes = readFileSync(outPath);
if (
  outBytes.length !== bytes.length ||
  outBytes[0] !== 0xff ||
  outBytes[1] !== 0xd8 ||
  outBytes[2] !== 0xff ||
  !outBytes.equals(bytes)
) {
  throw new Error("written entry.png does not match the validated picture");
}
console.log(`wrote ${outPath} (${width}x${height}, ${written} bytes)`);
