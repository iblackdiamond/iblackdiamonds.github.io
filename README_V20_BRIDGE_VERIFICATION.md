# BLACKDIAMOND V20 — Bridge verification

This release adds an automated, offline bridge contract test for the existing V19 code.

Run on PC: `npm test` (Node.js required), or `node test_bridge_v20.mjs`.

The test uses an in-memory MOCK provider and checks:
- 64-bit carry/borrow and address serialization
- provider registration and immutable gadget snapshot
- userland read/write round-trip across 64-bit addresses
- no false kernel or firmware verification
- kernel operations still fail closed

**No real PS4 primitive is supplied. No WebKit exploit, kernel exploit, or GoldHEN execution is established.** V19 kernel functions remain deliberately blocked. HEN binaries and index.html unchanged.

Next requirement for a real 14.04 chain: a tested WebKit primitive and validated kernel implementation, with console logs showing each stage independently.
