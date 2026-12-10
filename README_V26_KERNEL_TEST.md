# BLACKDIAMOND V26 — experimental kernel attempt (UNVERIFIED)

- Includes existing WebKit + Afterglow kernel code from V25, **not** a new or validated 14.04 kernel exploit.
- Adds `blackdiamond_v26_kernel_test.html` with explicit `probe` and `run` buttons.
- Fixes the referrer allowlist so the V26 page can request `afterglow=run` without being sent home by `SENT_HOME`.
- Captures the most recent 250 log lines in localStorage as `BD_V26_LOG` on a best-effort basis.
- No fake PASS, no kernel offsets or unsafe guards silently removed.
- **Risk**: PS4 freeze/reboot and potential instability. 14.04 kernel chain, patches, and GoldHEN remain unverified.

Upload the ZIP contents to the GitHub Pages root. Open `blackdiamond_v26_kernel_test.html`, run preflight, then optionally probe or attempt the existing kernel chain. If browser restarts, reopen the V26 page and click '4'.
