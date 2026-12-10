# BLACKDIAMOND V25 — PS4 WebKit-only log capture

## Concrete fix
The V24 test link used `afterglow=run` and came from `blackdiamond_v24_ps4_test.html`. `blackdiamond_jb_v9.js` has a `SENT_HOME` gate that rejects `afterglow` runs not coming from recognized landing pages, and automatically returns to `index.html` with the message "Restored by the browser. Nothing has been run". V25 avoids that path by launching `blackdiamond_1404_launch_v9.html?v=25&log=1&bdv25=1` **without `afterglow`**.

This means V25 tests the existing WebKit chain, **not the kernel/Afterglow/HEN chain**. It does not repair `addrof`, verify firmware offsets, or prove a jailbreak. The existing WebKit chain can freeze/reboot the PS4.

## Log capture
The V25 launch page observes changes to the visible `#out` log and saves its last 28,000 characters in `localStorage` key `BD_V25_LOG` on a best-effort basis. If the browser crashes or storage is unavailable, the log can be incomplete or absent. On the V25 test page press `3 · Προβολή αποθηκευμένου log` after reopening the browser. Photograph the last lines.

## Install and test
1. Upload all ZIP contents to the same GitHub Pages directory, overwriting matching files.
2. Open `blackdiamond_v25_ps4_test.html` on PS4.
3. Press `1` for preflight; then `2` for WebKit-only test.
4. If the page reloads, reopen the V25 test page and press `3`.
5. Send the log/photo. Do not interpret HTTP 200 or preflight as exploit success.

## Limitations
No real console run was performed here. The kernel provider, WebKit primitive and HEN remain unverified. No kernel writes were enabled or guards removed.
