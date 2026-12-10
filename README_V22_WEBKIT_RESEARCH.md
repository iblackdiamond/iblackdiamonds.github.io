# BLACKDIAMOND V22 — targeted WebKit addrof coverage investigation

## Concrete source change
`core.js`: added `BD22-CARRIER-DECISION` and `BD22-CARRIER-GROWTH-BLOCKED` events around the actual `ADDROF-FAIL` validation. These distinguish a pointer failure from insufficient carrier coverage or a hard allocation cap. The exploit's allocation logic, offsets, and kernel writes were **not** changed.

## Why
The prior PS4 hardware run reported `ADDROF-FAIL` with `covered=false`, followed by `normal-clone-miss` retries. Knowing whether the carrier can grow is useful before changing memory-layout assumptions. This is a source-level improvement, not a bypass.

## Important compatibility blocker
`core.js` **still uses BigInt literal syntax** (`1n`, `40n`) and requires BigInt. The V19/V20 kernel facade removing BigInt did **not** make the WebKit primitive compatible with an engine that cannot parse BigInt. Replacing BigInt with Number in exploit grooming without hardware validation could change its behavior, so it has not been silently done.

## Public code reviewed (10 Dec 2026)
- https://github.com/hit2345/Peabl : 14.04 primary, README claims WebKit UAF and kernel read PASS, but `dipsw spray/UAF` in progress and uid0 pending; not proof of complete 14.04 jailbreak.
- https://github.com/odiecay/pwn : independently documents full chain on 14.02, not verified 14.04.
- https://github.com/well0nez/afterglow-web : original Afterglow lineage.

Do **not** substitute firmware tables or enable `stage3` on the strength of labels or static tests.

## Local verification
`node --check core.js` and `node v22_preflight.mjs`. No PS4 test performed. GoldHEN is not expected to load from this revision.
