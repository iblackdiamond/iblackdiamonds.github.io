BLACKDIAMOND — PS4 14.04 P14 KERNEL STAGE V1 — SOURCE AUDIT / DIAGNOSTIC

Αυτή η έκδοση συγκεντρώνει τα αρχεία του ανεβασμένου ISHINOO p14 probe, με κανονικά ονόματα και σωστή δομή. Δεν περιλαμβάνει νέο ή επαληθευμένο kernel exploit.

ΕΥΡΗΜΑ: ps4_offsets.js για 14.04 γράφει kernel=NONE. Το afterglow-g.js περιέχει δοκιμαστικό probeAfterglow και επίσης runAfterglow, αλλά το πακέτο ΔΕΝ εκτελεί το δεύτερο αυτόματα.

GITHUB: Ανέβασε το ΠΕΡΙΕΧΟΜΕΝΟ του φακέλου BLACKDIAMOND_P14_KERNEL_STAGE_V1 σε έναν ΝΕΟ φάκελο του repository, π.χ. bd-p14-kernel-v1. Μην ανεβάζεις αρχεία με ονόματα (1), (2). Μην ανακατεύεις αρχεία με το υπάρχον V13.

PS4: Άνοιξε https://iblackdiamond.github.io/iblackdiamonds.github.io/bd-p14-kernel-v1/ . Θα δεις landing page. Μόνο αν θέλεις να δοκιμάσεις πάτησε Start p14 diagnostic probe. Ο browser μπορεί να κολλήσει ή να κάνει reboot. Πρώτα αποθήκευσε τα δεδομένα σου.

LOGS: Στείλε φωτογραφίες από probe vector, probe BLOCKED, probe dev και τελική κατάσταση. Μην επιλέξεις HEN/run ή kernel patching.

ΠΡΟΕΛΕΥΣΗ: Τα αρχεία προέρχονται από upload του χρήστη. Δεν αποδείχθηκε ότι φιλοξενήθηκαν στο αρχικό Netlify. Το αρχείο afterglow-g.js αναφέρει GNU AGPL v3-or-later και δημιουργό well0nez. Διατηρήθηκε η επικεφαλίδα άδειας.

ΕΛΕΓΧΟΣ: JavaScript syntax checked με node --check. Οι πηγές αντιγράφηκαν χωρίς τροποποίηση, μόνο τα ανεβασμένα ονόματα με παρενθέσεις κανονικοποιήθηκαν.
