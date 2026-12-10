# BLACKDIAMOND V23 — WebKit parser compatibility + source verification

## Actual source fix
- In `core.js`, replace the **BigInt literal syntax** `1n << 40n` with `BigInt(1) << BigInt(40)`.
- This preserves the *exact* BigInt values used in serialized-state heap grooming and removes a JavaScript parse-time syntax requirement.
- This does **not** make an engine without `BigInt` support able to run the exploit; `establishPrimitive` still checks for BigInt and fails closed.
- Do not replace BigInt grooming values with Number: that would change structured-clone data types and exploit behavior.

## Verified source constraints
- `hx_kevent.js` still needs an independently working provider.
- `sp_hx_krw.js` still blocks unverified kernel stages.
- WebKit `addrof` and kernel exploit are **not verified** on PS4 14.04.
- No HEN or kernel writes are enabled in V23.

## Run checks
`node --check core.js`
`node test_v23_compat.cjs`

The tests validate source invariants and BigInt equivalence on Node.js; they do not prove PS4 compatibility or exploitation.

## Public leads (not confirmed end-to-end on user's console)
- https://github.com/hit2345/Peabl : 14.04 primary, README claims WebKit UAF and kernel read, but later stages in progress.
- https://github.com/well0nez/afterglow-web : original Afterglow lineage, not a validated 14.04 port.
- https://github.com/idntusemodz/PhantomHEN-Webkit : explicitly targets 14.00/14.02.
