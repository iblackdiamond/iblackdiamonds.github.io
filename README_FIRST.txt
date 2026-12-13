BLACKDIAMOND — CONSOLIDATED FIX (P12)

BASED ON YOUR ACTUAL REPOSITORY ZIP (3), NOT A GENERIC TEMPLATE.

UPLOAD THESE TWO FILES INTO THE EXISTING p12-isolated/ DIRECTORY:
  launch.html   (REPLACE)
  jb-g.js       (REPLACE)

Do not replace any other P12 file. Keep original backup ZIP.

PS4 URL AFTER COMMIT:
https://iblackdiamond.github.io/iblackdiamonds.github.io/p12-isolated/launch.html

1) Click 1. ΕΛΕΓΧΟΣ ΑΡΧΕΙΩΝ. Six HTTP checks and route markers must pass.
2) Optional active hardware test: click 2. START AFTERGLOW PROBE.
   This is a REAL experimental probe; may freeze/restart PS4.
   No automatic exploit execution. No forced retry.
3) Screenshot the actual logs; do not infer kernel R/W from HTTP PASS.

What was actually fixed:
- Your old launcher had no explicit route selector; bare ?log=1 reached legacy
  kernel-table-present proof and failed.
- Your jb-g.js redirected to p12-isolated/index.html, missing from the ZIP.
- Its post-run history marker also targeted that missing file.

What was NOT fixed:
- No new kernel exploit or verified kernel offsets for 14.04.
- Existing P13 is NOT automatically merged into P12; that would be unsafe.
- Static PASS does NOT prove WebKit, Afterglow or kernel R/W execution.

This package intentionally has ONE PS4 page instead of separate V67-V69 tests.
