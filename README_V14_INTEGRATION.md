# BLACKDIAMOND V14 — integration baseline

This package is based on the user-supplied V13 project. It is **not a working PS4 14.04 jailbreak**.

## Actual changes
- Added `hx_kevent.js` exporting `hxBridge` and `hxBridgeStatus`, but deliberately throwing `HX_BRIDGE_NOT_IMPLEMENTED`. This fixes the HTTP 404 and gives an explicit truthful failure, **not** kernel read/write.
- Changed `sp_hx_krw.js` to initialize the bridge lazily rather than at module import time; stage3/4/5 invoke the gate.
- Added `blackdiamond_1404_integration_v14.html`: one-click file and bridge preflight with autostart OFF, no redirect, no exploit.
- Kept HEN/nexHEN payloads unchanged.

## Blocking issues
1. WebKit 14.04 primitive failed on real PS4 in prior tests.
2. No verified implementation of `hxBridge()` for this project; the imported upstream hx_kevent variants export different interfaces.
3. Existing HEN binary differs from the specific expected upstream build. Hash matching does not guarantee safe execution.
4. nexHEN needs a compatible kernel exploit/loader. ELF header and file presence are not execution proof.

## Deploy
Upload the ZIP contents to the GitHub Pages publishing root beside index.html. Open `blackdiamond_1404_integration_v14.html`. Existing `index.html` is unchanged.

Do NOT remove the bridge gate or SHA guard to force execution.
