BLACKDIAMOND V13 — VERIFIED DIAGNOSTIC FIXES

1. Upload all ZIP contents to your existing GitHub Pages site root.
2. Open blackdiamond_1404_debug_v13.html on PS4.
3. Press CHECK ALL once. Photograph full log.

Actual fixes from V12: separate HEN and nexHEN verification; check missing hx_kevent.js; check nexHEN ELF magic; explicit firmware and source-file diagnostics; no misleading START or READY; no external redirects; autostart OFF.

KNOWN BLOCKERS:
- Existing hen1404.bin is 293532 bytes, SHA 0aaccf0b5c605cfd8ae346245ce52c02569bcc8aead9f68aced240bd1e2883ac, but afterglow-g.js expects 515328 bytes, SHA 345f559871cde914b8d95c99f823708e9d86f792dcb8141424b14a09911e4d46.
- No verified nexHEN kernel loader in project.
- hx_kevent.js missing in previous repository.
- WebKit 14.04 primitive failed on actual PS4 (25 attempts).

This package does NOT fix or run the kernel exploit. It does not claim HEN works. Existing index.html, exploit sources, and binaries are unchanged.
