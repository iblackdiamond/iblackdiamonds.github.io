# BLACKDIAMOND V24 — PS4 hardware test

This version adds `blackdiamond_v24_ps4_test.html` to the real V23 package.

1. Upload all ZIP contents to GitHub Pages root.
2. Open `https://iblackdiamond.github.io/iblackdiamonds.github.io/blackdiamond_v24_ps4_test.html` in the PS4 browser.
3. Click **Έλεγχος browser & αρχείων** and photograph results.
4. Optionally click **Δοκιμή υπάρχοντος WebKit exploit**. This explicitly launches the existing V9 experimental WebKit chain. The PS4 can freeze or restart. Photograph the last lines including ADDROF-FAIL / JB-THREW.

**Important:** V24 does not claim to fix addrof or implement a 14.04 kernel exploit. It provides an explicit hardware test entry point, checks dependencies, and avoids automatic execution. It does not change existing kernel writes or payloads. Browser preflight success is not exploit success.
