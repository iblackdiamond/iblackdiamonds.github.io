BLACKDIAMOND V13 — ΕΛΕΓΧΟΣ ΚΩΔΙΚΑ ΚΑΙ ΔΙΑΓΝΩΣΗ

Περιεχόμενα: jb-g.js, experimental-launch.html, hardware-test.html, p39-probe-v13.html.
Ανέβασε και τα τέσσερα στο clean-core-v1 του GitHub Pages.
Άνοιξε: https://iblackdiamond.github.io/iblackdiamonds.github.io/clean-core-v1/hardware-test.html?v=13

Διορθώσεις:
- Αλλαγή module cache version στο experimental-launch.html από v9 σε v13.
- Στο TEST B maxAttempts=1..2 (πάντα <=2), χωρίς αυτόματη ανανέωση.
- Στα logs εμφανίζεται το ενεργό προφίλ mem και το πραγματικό όριο προσπαθειών.
- Το TEST A παραμένει αμετάβλητο.
- Το TEST B έχει δύο χωριστές διαδρομές: προεπιλογή mem=2 και ΠΡΟΑΙΡΕΤΙΚΗ σύγκριση mem=0.
- Η σύγκριση mem=0 έχει μεγαλύτερη εκτιμώμενη κατανάλωση μνήμης και ενδεχόμενο crash.
- Η αναφορά επισημαίνει ότι το αποθηκευμένο log μπορεί να είναι παλιότερο.

ΜΗΝ εκτελείς τις δύο δοκιμές TEST B διαδοχικά χωρίς να ελέγξεις τα αποτελέσματα.
Το p39 φορτώνεται απομακρυσμένα από τον developer, δεν περιλαμβάνεται στο ZIP.
Καμία επιβεβαίωση arbitrary WebKit R/W ή kernel exploit / kernel R/W.
Η στατική επικύρωση δεν υποκαθιστά δοκιμή σε PS4.
