BLACKDIAMOND PS4 14.04 — V12 BOUNDED DIAGNOSTICS

Ανέβασε τα 4 αρχεία (jb-g.js, experimental-launch.html, hardware-test.html, p39-probe-v12.html) στο clean-core-v1. Δεν χρειάζεται να σβήσεις το p39-probe-v11.html.

TEST A: ίδιος κώδικας και ίδιο URL με V11, 9 ελεγχόμενες θέσεις / 3 ArrayBuffers.
TEST B: p39-probe-v12.html, μέχρι 2 εσωτερικές προσπάθειες του WebKit core ανά άνοιγμα, χωρίς αυτόματο page reload. Η εσωτερική ασφάλεια του core καθορίζει αν μια επανάληψη επιτρέπεται. Δεν υπάρχει εγγύηση αποφυγής σφάλματος μνήμης.

Logs: P39-CORE-ATTEMPT-LIMIT maxAttempts=2, P39-STOP-REASON όταν πετάξει εξαίρεση. Το dashboard διαχωρίζει preload, εκτέλεση probe και ολοκλήρωση. Πράσινη ένδειξη/φόρτωση δεν αποδεικνύει kernel exploit.

URL: https://iblackdiamond.github.io/iblackdiamonds.github.io/clean-core-v1/hardware-test.html?v=12

ΠΡΟΣΟΧΗ: το TEST B εκτελεί πειραματικό WebKit UAF / Afterglow probe και μπορεί να κολλήσει ή να επανεκκινήσει την κονσόλα. Αποθήκευσε την πρόοδο πρώτα. Μην το επαναλάβεις αυτόματα. Δεν υπάρχει επιβεβαιωμένο arbitrary userland R/W, kernel R/W ή jailbreak.

Το upstream p39 φορτώνεται απομακρυσμένα από τον developer, δεν διανέμεται στο ZIP. Διατηρήθηκε ο υπάρχων κώδικας των άλλων modules.
