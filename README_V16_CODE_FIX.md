# BLACKDIAMOND V16 — verified code corrections

Changes relative to V15:
- `sp_hx_krw.js`: require nonzero aligned PAGE binding before operations.
- `armRootKq()`: explicitly checks `kevent` return code.
- `stage3()`: fails closed due to mixed absolute low addresses and PAGE-relative writes. **Not a completed exploit**; do not remove guard without firmware-specific layout proof.
- `blackdiamond_runtime_check.js`: standalone pure compatibility check; `blackdiamond_runtime_check_v16.html` shows results without attempting exploitation.
- No HEN or nexHEN binaries were altered.

Known blocker: `sp_hx_krw.js` uses BigInt literals, so old PS4 WebKit engines without BigInt cannot parse this module. The runtime checker is separate and does not import it. Real kernel read/write and nexHEN loading remain unverified.
