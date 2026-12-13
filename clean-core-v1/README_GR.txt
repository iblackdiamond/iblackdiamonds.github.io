BLACKDIAMOND 14.04 — WEBKIT MULTIBUFFER HARDWARE V6

Ανέβασε τα jb-g.js, experimental-launch.html, hardware-test.html στο clean-core-v1.

TEST A: ελέγχει read1/write1 σε 3 ανεξάρτητα, προσωρινά ArrayBuffer
και 9 συνολικά byte positions. Κάθε write επαληθεύεται μέσω JS view
και p.read1, και το αρχικό byte επαναφέρεται. Αποτέλεσμα:
WEBKIT-MULTI-RESULT OWNED_MULTIBUFFER_RW_VERIFIED checks=9 buffers=3
μόνο όταν περάσουν και οι 9 έλεγχοι μαζί με το αρχικό V5 test.

ΣΗΜΑΝΤΙΚΟ: Το αποτέλεσμα ΔΕΝ αποδεικνύει καθολικό arbitrary R/W,
kernel read/write ή jailbreak. Ελέγχει μόνο μνήμη που ανήκει στη σελίδα.

TEST B: παραμένει πειραματικό και δεν χρειάζεται να το τρέξεις.
Η πλήρης upstream p39 ΔΕΝ έχει μεταφερθεί. Δεν υπάρχει νέο kernel exploit.

Κίνδυνος: browser crash, επανεκκίνηση, memory error.
