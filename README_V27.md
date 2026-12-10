# BLACKDIAMOND V27 — firmware consistency + real PS4 logging

## Actual changes
- Fixed misleading 14.04 metadata claiming fallback to a 14.02 HEN binary. 14.04 runtime selects hen1404.bin, and existing size checks remain.
- Fixed the V26 log button: the launch page previously wrote BD_V25_LOG only, while V26 tried to read BD_V26_LOG. V27 writes both BD_V27_LOG and BD_V26_LOG from the visible live log, best-effort.
- Added the V27 landing page to the existing same-origin referrer allowlist.
- Preserved existing WebKit and kernel implementation; no kernel addresses, memory writes, or validation guards changed.

## Test
Upload the archive contents to GitHub Pages root, open blackdiamond_v27_kernel_test.html, run preflight, then probe. If you choose full attempt, note it remains experimental and may crash the console. After a reload, click last log. Send ADDROF-COVERAGE, ADDROF-FAIL and AG-RESULT.

## Honest status
No 14.04 WebKit addrof, kernel read/write, or GoldHEN execution is verified by this package. This is a logging/firmware consistency fix, not a working jailbreak claim.
