# BLACKDIAMOND V62 — Source Research & Safe Browser Diagnostics

**Status:** offline tooling built and checked; no PS4 hardware test performed. No jailbreak claim.

## Contents

- `bd62_audit.py` — Python 3 standard-library ZIP auditor. Checks ZIP CRC, kernel SHA-256, ELF64 x86-64, PT_LOAD segments, gzip identity, offset/symbol counts and truncated 64-bit virtual addresses. Does **not** execute binaries or touch the PS4.
- `bd62-diagnostics.html` — standalone GitHub Pages static-asset test, logs browser APIs and HTTP results; no syscall/exploit calls.
- `bd62_audit_report.json` — report generated from the user's Starter Pack ZIP.
- `tests/test_bd62.py` — automated checks for the auditor's invariants and HTML safety.
- `RESEARCH_FINDINGS.md` — interpretation and caveats from the external 14.04 research.

## Run on Windows

```powershell
py -3 bd62_audit.py "PS4 14.04 Jailbreak Starter Pack.zip" --output my_report.json
py -3 -m unittest discover -s tests -v
```

## GitHub Pages deployment

Upload **only** `bd62-diagnostics.html` to the root of your existing GitHub Pages repo. Open `https://iblackdiamonds.github.io/bd62-diagnostics.html` once deployed. Do not overwrite `index.html`, `launch.html`, `jb-g.js`, or `afterglow-g.js`. The HTML checks whether those files are available; it does not run them.

## Safety and limitations

The package deliberately does not bundle kernel binaries, HEN binaries, exploit code, or any of the user's previous V61 bundle. It does not repair Glycerin's structurally blocked kernel lane. The expected kernel SHA-256 confirms identity with the analyzed file, **not provenance**. The kernel ELF's segments must be used for VA/file-offset translation; a single `BASE+fileOffset` formula is not valid for all segments. No kernel R/W is established.
