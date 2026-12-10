# BLACKDIAMOND V19 — PS4 WebKit parse-safe bridge

## Changes
- `sp_hx_krw.js` is now parse-safe on engines without BigInt syntax.
- `sp_hx_krw_legacy_bigint.js` preserves the old experimental implementation for audit; **do not load on PS4**.
- `bd64_compat.js` retained from V18.
- `sp_hx_krw.js` exports checked 64-bit arithmetic and **userland** read8/write8 adapter for a registered provider.
- Kernel stage3/stage4/kread8/kwrite8 deliberately fail closed: no verified 14.04 kernel chain has been supplied.
- HEN/nexHEN payloads and index.html unchanged.

## IMPORTANT
This package does NOT provide a working jailbreak. A registered provider only proves that an object with expected methods exists. Userland read/write is not kernel access. No hardware testing performed.
