# BLACKDIAMOND V21 — source-level blocker audit

Based on the user-supplied V20 ZIP. No PS4 code execution claimed.

Run `npm test` for mock bridge checks, and `npm run audit` for source-level blocker report. Audit writes `V21_AUDIT_REPORT.json`.

## Findings
- `hx_kevent.js` is a registration interface, **not** a kernel exploit.
- `sp_hx_krw.js` blocks kernel functions. Never remove this guard without validated memory layouts.
- `core.js` does not register an HX provider; the WebKit-to-kernel connection is missing.
- 14.04 offset labels do not establish that addresses work on hardware.
- The legacy kernel module uses BigInt literal syntax and may fail to parse in PS4 WebKit.

**This is an audit and regression package, not a working 14.04 jailbreak.**
