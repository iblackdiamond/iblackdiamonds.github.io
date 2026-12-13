BLACKDIAMOND 14.04 — AFTERGLOW TEST B ROUTE FIX V3

Ανέβασε τα 3 αρχεία στον ίδιο φάκελο clean-core-v1:
  jb-g.js  (αντικατάσταση)
  experimental-launch.html  (αντικατάσταση — cache bust)
  hardware-test.html  (αντικατάσταση)

Διατηρείς τα υπόλοιπα αρχεία (core.js, mem.js, afterglow-g.js κλπ.).

Άνοιξε: https://iblackdiamond.github.io/iblackdiamonds.github.io/clean-core-v1/hardware-test.html
Πάτησε TEST B. Επιστροφή και Φόρτωση logs.

Τι αλλάζει:
- Το ακριβές ?afterglow=probe παρακάμπτει ΜΟΝΟ το opt-in full-chain.
- Το κανονικό full chain εξακολουθεί να απαιτεί unsafe_full=1.
- Νέα logs: FW1404-PROBE-ROUTE, AG-HANDOFF, AG-PROBE-START, AG-PROBE-RETURN.
- Επιστροφή από probe ΔΕΝ εμφανίζεται ως επιτυχία exploit.

ΠΡΟΣΟΧΗ: το Afterglow probe εκτελεί πραγματικό κώδικα και μπορεί να παγώσει ή να επανεκκινήσει το PS4. Δεν έχει επιβεβαιωθεί kernel exploit ή kernel R/W.
