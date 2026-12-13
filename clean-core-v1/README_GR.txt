BLACKDIAMOND — P39 SINGLE ATTEMPT V11 (PS4 14.04)

ΤΙ ΔΙΟΡΘΩΘΗΚΕ
Το V10 απενεργοποιούσε μόνο το page reload (retryBenign), ΟΧΙ τις
εσωτερικές επαναλήψεις του core.js (AUTO-RETRY-SCHEDULED).
Το V11 δίνει maxAttempts=1 στο establishPrimitive όταν afterglow=probe&p39=1.
Το core.js έχει ήδη attempt ceiling και μετά από αποτυχία σταματά.
Το TEST A παραμένει αμετάβλητο ως προς τη συμπεριφορά των προσπαθειών.

ΑΝΕΒΑΣΜΑ — ΜΕΣΑ ΣΤΟ clean-core-v1
1. jb-g.js (αντικατάσταση)
2. experimental-launch.html (αντικατάσταση, αμετάβλητο από V10)
3. hardware-test.html (αντικατάσταση)
4. p39-probe-v11.html (νέο)
Μην διαγράψεις core.js, mem.js, int64.js, ps4_offsets.js ή afterglow-g.js.

ΕΛΕΓΧΟΣ
Άνοιξε hardware-test.html?v=11, TEST B μία φορά.
Αναμενόμενο: P39-CORE-ATTEMPT-LIMIT maxAttempts=1.
Σε αποτυχία: CORE-GIVE-UP αντί για AUTO-RETRY-SCHEDULED.
Είναι πιθανό να μην προχωρήσει το probe, επειδή υπάρχει μόνο μία απόπειρα.
Το upstream p39 φορτώνεται απομακρυσμένα. Δεν υπάρχει kernel exploit/RW.
Πιθανό crash, memory error ή reboot. Μην κάνεις επαναλαμβανόμενα tests.
