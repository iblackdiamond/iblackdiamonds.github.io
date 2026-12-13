BLACKDIAMOND ONLINE HARDWARE V2 — PS4 FW 14.04

Ανέβασε τα 2 αρχεία jb-g.js και hardware-test.html στο clean-core-v1, δίπλα στο υπάρχον experimental-launch.html.
Ανοιξε hardware-test.html στο PS4. Πρώτα TEST A, μετά TEST B εφόσον το PS4 λειτουργεί κανονικά.
Τα links χρησιμοποιούν τον ήδη υπάρχοντα experimental-launch.html. Δεν χρησιμοποιούν unsafe_full=1.
Το jb-g.js προέρχεται από την προηγούμενη EXPLICIT_UNBLOCK_V1 έκδοση, διατηρεί τη χειροκίνητη επιλογή unsafe_full=1 αλλά ΔΕΝ την ενεργοποιεί αυτό το dashboard.
Το jb-g.js προσθέτει πραγματική καταγραφή runtime mark() στο localStorage. Το dashboard την αναλύει χωρίς κατασκευασμένα PASS.
ΠΡΟΣΟΧΗ: το WebKit UAF μπορεί να παγώσει/επανεκκινήσει την κονσόλα. Δεν υπάρχει εγγύηση διατήρησης logs σε crash.

ΕΤΟΙΜΟ: δύο πραγματικές online διαδρομές, συλλογή logs, ξεχωριστή ταξινόμηση WebKit carrier και Afterglow probe.
ΔΕΝ ΕΙΝΑΙ ΕΤΟΙΜΟ: ανεξάρτητος WebKit arbitrary R/W verifier, kernel vulnerability/exploit, πραγματικό kernel read, πραγματικό kernel write, HEN.
Δεν έχουν γίνει PS4 tests από τον δημιουργό αυτού του πακέτου. Ο έλεγχος σύνταξης δεν αποτελεί hardware test.
