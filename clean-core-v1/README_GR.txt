BLACKDIAMOND 14.04 — p39 PROBE INTEGRATION V9

Το V7 TEST A διατηρείται. Το TEST B φορτώνει ΠΡΙΝ το WebKit primitive
την p39 του developer από το idntusemodz.github.io και μετά εκκινεί
το δικό μας jb-g.js σε afterglow=probe mode. Δεν τρέχει full chain.

Ανέβασε: jb-g.js, experimental-launch.html, hardware-test.html,
p39-probe-v9.html στον φάκελο clean-core-v1.

Άνοιξε hardware-test.html?v=9. TEST A = παλιό V7.
TEST B = πειραματικό p39 probe. Μπορεί να κολλήσει, να επανεκκινήσει
ή να εμφανίσει memory error. Μην το επαναλάβεις αν αποτύχει.

Η p39 ΔΕΝ περιλαμβάνεται τοπικά στο ZIP: απαιτεί online σύνδεση
με τον developer. Το V8 έδειξε μόνο ότι μπορεί να εισαχθεί ως module.
Ούτε arbitrary R/W ούτε kernel R/W είναι επιβεβαιωμένα από αυτό το πακέτο.

Αδειοδότηση upstream p39: GNU AGPL v3+ όπως αναφέρει ο δημιουργός.
