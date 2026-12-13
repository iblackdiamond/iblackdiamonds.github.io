# BLACKDIAMOND V64 — GitHub repository inventory audit (2026-12-13)

Repository: https://github.com/iblackdiamond/iblackdiamonds.github.io
Branch: `main`; recursive Git tree count: **114 blobs**, **0 directory entries**, not truncated.
Tree SHA: `4c68ad2dbbaaee596efdabf84c7d2346ea9c23fb`.
Latest observed commit: `4c68ad2dbbaaee596efdabf84c7d2346ea9c23fb` (2026-12-13 09:27:14 UTC).

## Findings

- V63: **6/6 files present**, independently compared by calculating Git blob SHA-1 over each original V63 ZIP member, **6/6 exact matches**.
- V61: `v61-diagnostics.html`, `v61-manifest.json`, `README_V61.md` present, **3/3 exact Git blob SHA-1 matches**.
- V62: **0/6 present**. All six original V62 ZIP members are included here, unchanged.
- `p12-isolated/`: **0/9 present**. All nine original V61 P12 ZIP members are included here, unchanged. This directory was deliberately removed in an earlier repository commit, so do not restore unless you want the separate experimental P12 test. It is not necessary for the V62 or V63 safe diagnostic pages.
- Stale reference: `v61-diagnostics.html` and `v60-full-test.html` refer to files in `p12-isolated/`, so those links currently point to missing paths. V61's HTTP availability checker will report these as failures.
- Stale manifest: `v61-manifest.json` lists packaged P12 paths that do not exist in current repo; the manifest is a historical ZIP manifest, not an up-to-date repository manifest.
- Stale layout: `README (2).md` and `SHA256_MANIFEST.json` refer to `diagnostics/`, `docs/`, `payloads/`, and `experimental/14.04v2-unverified/` directories, none present in the current Git tree. Their referenced files mostly exist at root; do not blindly move core files or payloads.
- Root `README.md` is only `BLACKDIAMOND V43 Tools` (23 bytes), so the landing page's `SOURCE NOTES` link provides essentially no documentation; the substantive READMEs exist under other names.
- The root runtime files (`launch.html`, `jb-g.js`, `core.js`, `mem.js`, `int64.js`, `ps4_offsets.js`, `afterglow-g.js`, `hen1404.bin`, `patchset.bin`) are present. Presence alone is not runtime compatibility, safety, successful exploitation, or HEN functionality.
- Root `afterglow-g.js` is ~68.6 KB whereas the developer's separately supplied P13 ZIP includes a ~164.4 KB `afterglow-g.js`. Do NOT overwrite blindly: they are different codebases/versions and the upstream research later determined Glycerin's AIO race structurally nonviable.
- GitHub Pages live HTTP status could **not** be independently verified from the browser tool, so publishing/rendering must be checked on the actual site. Git tree presence only confirms committed files.

## What to upload

### Recommended (safe diagnostics / research)

Upload these six from the ZIP preserving their path; `tests/test_bd62.py` is only for local Python tests and can be omitted from GitHub Pages:

```
bd62-diagnostics.html
bd62_audit_report.json
bd62_audit.py
RESEARCH_FINDINGS.md
README_V62.md
tests/test_bd62.py
```

Open `https://iblackdiamonds.github.io/bd62-diagnostics.html` after GitHub Pages deployment.

### Optional (experimental P12; may freeze/restart PS4)

Restore `p12-isolated/` **only if you intentionally want the older P12 isolated probe page**. Its presence makes the old V60/V61 references resolvable, but it does not validate the exploit. Do not mix P12 JS files into the root runtime files or trigger P12 automatically.

## No overwrite needed

Do not re-upload the six V63 files or the three V61 files: the stored Git blobs match the supplied originals exactly. Do not replace root `afterglow-g.js` or `jb-g.js` as part of this package.

## Suggested cleanup later

Fix `README.md` (currently a 23-byte placeholder) and label old layout manifests as historical, instead of treating absent directories `docs/` / `payloads/` / `experimental/` as proof that required runtime assets are missing. Add GitHub Pages HTTP checks to verify deployment, cache, and missing links. No GitHub writes were made by the assistant in this audit.
