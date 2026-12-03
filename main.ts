// Cutest Kitten Picture Showdown — v2
// A small grey tabby kitten peeking out of a plain cardboard box,
// big amber eyes, one paw hooked over the rim, warm plain background.
// The picture is drawn programmatically in-session (draw_kitten_v2.py)
// and shipped as assets/kitten-v2.jpg; this program only copies that
// shipped picture out as entry.png. No network, no extra writes.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Gate from the competition rules: at most 1 MiB, at most 1024x1024 px.
const MAX_BYTES = 1_048_576;

function main(): void {
  const outDir = process.env.MAKEFUN_OUTPUT_DIR;
  if (!outDir) throw new Error("MAKEFUN_OUTPUT_DIR is not set");

  // Resolve the asset relative to THIS script file, never process.cwd(),
  // so the program works from any working directory (e.g. /tmp).
  const here = dirname(fileURLToPath(import.meta.url));
  const src = join(here, "assets", "kitten-v2.jpg");
  const bytes = readFileSync(src);

  // Sanity-check the shipped picture: JPEG magic bytes + size gate.
  if (bytes[0] !== 0xff || bytes[1] !== 0xd8 || bytes[2] !== 0xff) {
    throw new Error(`asset is not a JPEG: ${src}`);
  }
  if (bytes.length > MAX_BYTES) {
    throw new Error(`asset too large: ${bytes.length} bytes > ${MAX_BYTES}`);
  }

  // Write ONLY to $MAKEFUN_OUTPUT_DIR. Never touch the script's own dir.
  mkdirSync(outDir, { recursive: true });
  const dest = join(outDir, "entry.png");
  writeFileSync(dest, bytes);
  console.log(`wrote ${dest} (${bytes.length} bytes) from ${src}`);
}

main();
