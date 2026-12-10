# BLACKDIAMOND 14.04 V17 — source fixes (NOT a working jailbreak)

Changes from V16:
- `gad()` initializes the bridge before accessing `P`, validates the gadget index.
- Stage3 unverified, unreachable legacy code is explicitly commented out, retaining a fail-closed guard.
- `registerHxProvider()` snapshots the gadget table and memory interface, reducing accidental mutation.
- Original `index.html`, HEN and nexHEN binaries unchanged.

Limitations: `sp_hx_krw.js` still uses BigInt syntax; not PS4 WebKit compatible without a verified 64-bit refactor. The bridge has no real kernel provider. No 14.04 kernel chain has been demonstrated. No console test was run.
