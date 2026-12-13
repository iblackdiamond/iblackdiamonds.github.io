BLACKDIAMOND CLEAN CORE V1 — ROUTE FIX (PC-reviewed)

Patch for the existing clean-core-v1 folder. Upload these 3 files INTO clean-core-v1, replacing jb-g.js and launch.html. The original launch.html is retained as experimental-launch.html (DO NOT open on PS4 unless intentionally accepting crash risk).

Changes:
- jb-g.js: two redirects to index.html replaced with blackdiamond-clean-core-v1.html.
- launch.html: safe landing, no JavaScript exploit import.
- experimental-launch.html: original launcher preserved unchanged for source reference only.

This does NOT fix a kernel exploit or establish WebKit/kernel R/W. Existing 8/8 HTTP checks can still pass; they test availability only. The firmware 14.04 kernel=NONE flag remains unchanged.

PC checks: Node syntax check on jb-g.js; HTML parse; ZIP CRC; redirect target exists.
