BLACKDIAMOND — CONSOLIDATED SOURCE REVIEW V1 (2026-12-13)

UPLOAD THESE FOUR FILES TO clean-core-v1/ IN ONE GITHUB COMMIT:
  mem.js
  jb-g.js
  ps4_offsets.js
  launch.html
Do not upload README unless you want it for reference.

BASELINE: current GitHub files checked by SHA before packaging:
  jb-g.js: 3c575743417caca4ad3cb0173ae07ea8da025f30
  mem.js: 52222cd48a61b920260f19a6fe02ce144a4d3e80
  ps4_offsets.js: ab13805e3dadd6bf482067c9ff128e8bede8606c
  launch.html: 284d762cdd336a2b58c494b43b6be0a9b7e43acc

SOURCE FINDINGS:
1. mem.js read8/write8 call restore() in finally; write8 has no independent
   read-back verification. A successful function return does NOT prove memory R/W.
2. mem.js numeric addresses already reject unsafe integers (previous update).
   This batch adds a fail-fast guard for missing/invalid carrier and access size.
   No new memory writes or probe operations have been added.
3. jb-g.js already distinguishes carrier installation from R/W proof (previous
   update). This batch blocks 14.04 full-chain execution BEFORE the WebKit UAF
   when ?stop=primitive is not explicitly selected. It does NOT disable the
   explicit experimental primitive-only path; that path remains potentially
   unstable and is NOT recommended as a routine test.
4. ps4_offsets.js retains inherited 14.00 offsets as probe-only; it now clearly
   states no verified 14.04 kernel vector and removes the suggestion to run
   afterglow=probe. Inherited offsets are NOT validated 14.04 offsets.
5. launch.html stays static/safe and fixes obsolete PRIMITIVE-OK explanatory text.

UNMODIFIED: core.js, int64.js, afterglow-g.js, experimental-launch.html.
No claim of a functional 14.04 jailbreak, kernel R/W, HEN, or PS4 hardware PASS.
Only offline source checks performed. Do NOT run experimental-launch.html.
