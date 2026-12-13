BLACKDIAMOND — PS4 14.04 HARDWARE V5

Ανέβασε τα jb-g.js, experimental-launch.html, hardware-test.html στο clean-core-v1.

TEST A: ελέγχει read1/write1 σε προσωρινό ArrayBuffer που ανήκει στη σελίδα.
Συγκρίνει την τιμή με ανεξάρτητη JS Uint8Array, επαναφέρει το byte,
και αναφέρει WEBKIT-RW-RESULT USERLAND_RW_VERIFIED μόνο αν όλα περάσουν.
Αυτό δεν αποδεικνύει kernel R/W ούτε γενικευμένο arbitrary R/W.

TEST B: διατηρεί το υπάρχον Afterglow probe με mem=2.
ΔΕΝ μεταφέρει ολόκληρη την upstream p39, ούτε προσθέτει kernel exploit.
Η upstream p39 είναι διαφορετική έκδοση και απαιτεί πλήρη έλεγχο συμβατότητας.

Ενδεχόμενος κίνδυνος: browser crash, PS4 reboot, memory error.
Πρώτα TEST A μία φορά, μετά αν χρειάζεται TEST B.
