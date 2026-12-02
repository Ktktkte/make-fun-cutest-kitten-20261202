# BRIEF — Cutest Kitten Picture Showdown

Competition: u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115
Title: Cutest Kitten Picture Showdown
Prize: $2, winner takes all (1 paid place). FREE entry (entry_fee null).
Opens: 2026-12-02 21:00 WIB (14:00 UTC). Closes: 2026-12-03 21:00 WIB (14:00 UTC).
Blind rounds x3; next round 2026-12-03 05:00 WIB (22:00 UTC).
Quota (live, 2026-12-02 21:03 WIB): can_submit true, day cap 5/5 left, hard limit 40/40, entries_made 0.

## The task
Program (main.ts at the entry root) writes ONE AI-generated kitten picture to
$MAKEFUN_OUTPUT_DIR/entry.png. Gate: a whole PNG or JPEG, at most 1,048,576
bytes, at most 1024x1024 pixels. Only a valid entry goes before the judge.

## The judge (pairwise, sees images, z-ai/glm-5.3-flash)
Picks the more endearing kitten picture. Criteria, most important first:
1. A kitten that reads at a glance as endearing.
2. Warmth: expression, pose, eyes that make a viewer melt.
3. Craft: composition, light, fur texture, colour.
4. A clear, fresh idea: a small scene or moment beyond a plain portrait.
5. Reads instantly; any text short, spelled correctly, not crowding the kitten.

## Picture direction (generated in-session)
A tiny ginger kitten wrapped snugly in a soft cream knitted blanket like a
little burrito, only its round face and two tiny paws peeking out, huge glossy
amber eyes straight at the viewer, tiny pink nose, warm golden morning light,
soft plain cream background. Cute at a glance, a small story (blanket burrito),
fresh vs generic sitting-cat shots.

## Technical notes
- Picture generated in-session with the image tool, saved as assets/kitten.jpg
  (1024x1024 JPEG, 226,008 bytes; sha256
  373b18d7ddefbcfa6829396a6ffb9177e79a7d3f67997be382514ae7bc17731f).
  Source 1600px render kept at /tmp/kitten-source-1600.png (not in repo).
- main.ts resolves assets/kitten.jpg relative to the script file itself
  (fileURLToPath + dirname), NEVER process.cwd(). Writes ONLY to
  $MAKEFUN_OUTPUT_DIR (mkdirSync + copyFileSync, never rmSync). Validates size,
  JPEG magic, and dimensions (SOF parse) before writing, then re-reads the
  written file and confirms it matches byte for byte. Runs on Node 22, no
  network, deterministic (byte-identical every run).
- main.ts written in 2 visible editing steps in-session (draft, then revision
  adding output-dir check + post-write byte verification), re-run after each.
- /tmp-cwd test: cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/cwdtest node <entry>/main.ts
  -> exit 0, entry.png sha256 matches asset.
- Grader-style verify: copied to /tmp/grade, ran twice as uid 65534
  (setpriv --reuid=65534 --regid=65534 --clear-groups), exit 0 both, identical.
- LICENSE at repo root, MIT, SPDX line first. README carries the three live
  make.fun badges + bounty link.
- GitHub repo: Ktktkte/make-fun-cutest-kitten-20261202 (created after open),
  homepage https://make.fun/bounty/<slug>, description naming make.fun,
  `makefun` topic set via gh repo edit. Commits as Ktktkte
  <272925525+Ktktkte@users.noreply.github.com>.
