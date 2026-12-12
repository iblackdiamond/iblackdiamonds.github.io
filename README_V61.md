# BLACKDIAMOND V61 — GitHub Pages Diagnostics

## What changed (actual fixes)
- Replaced V60 file-check handler with **sequential** XMLHttpRequest checks.
- Prevented double counting of a request when both `readystatechange` and `timeout/error` fire.
- Added timeout, HTTP status, failure reporting and best-effort `localStorage` persistence.
- Added clear last report and save-as-text controls.
- Preserved the V60 files and the isolated P12; no changes to `afterglow-g.js`, `jb-g.js`, kernel offsets, payload binaries, or kernel safety guards.
- Added a SHA-256 manifest of packaged files.

## Source and verification limitations
The separately inspected GitHub repository `iblackdiamond/iblackdiamonds.github.io` contains 93 files on `main` and no Glycerin-named source. This V61 package is built from the **user's V60 ZIP**, not an export of that 93-file repository. Uploading the whole ZIP to an existing repository could overwrite different versions of the same files. **For a low-risk deployment upload only** `v61-diagnostics.html`, `v61-manifest.json` and optionally `README_V61.md` to the repository root. Existing repo files will then be tested as served.

The V61 checks verify HTTP file availability, NOT syntax, exploit correctness, kernel R/W, Glycerin fixes or HEN.
The included P12 module is experimental and may cause PS4 freezes/reboots if launched separately.

## GitHub Pages
For repository `iblackdiamond/iblackdiamonds.github.io` (if Pages is enabled at root), URL:
https://iblackdiamonds.github.io/v61-diagnostics.html

For repository `iblackdiamond/xblackdiamond2`:
https://iblackdiamond.github.io/xblackdiamond2/v61-diagnostics.html

GitHub write access from ChatGPT was denied (403). No upload was made.

## PC checks
Extract ZIP, optionally run `node --check v57-glycerin-diagnostics.js` if Node is installed.
