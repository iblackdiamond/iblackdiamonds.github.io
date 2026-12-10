# BLACKDIAMOND V15 — Custom hxBridge integration

- `hx_kevent.js` now implements `registerHxProvider()`, `hxBridge()`, and `hxBridgeStatus()`.
- It validates the full interface expected by `sp_hx_krw.js` and rejects missing methods rather than faking memory reads/writes or kernel access.
- `sp_hx_krw.js` now calls `requireBridge()` in `armRootKq()` before using the bridge, preventing a null-reference crash.
- **No WebKit primitive, kevent UAF, kernel read/write, or nexHEN loader has been invented or verified.** Registration validates API shape only; it does not prove execution on 14.04.
- Existing `index.html`, payloads and exploit scripts are otherwise unchanged. Do not execute kernel stages until a hardware-verified provider is integrated.
