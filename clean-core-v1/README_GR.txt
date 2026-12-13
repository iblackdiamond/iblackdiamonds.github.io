BLACKDIAMOND 14.04 — RW INTEGRITY V7

Στο clean-core-v1 αντικατέστησε: jb-g.js, experimental-launch.html, hardware-test.html.

Διορθώνει ένα πραγματικό κενό αξιοπιστίας του V6: η εναλλακτική επαναφορά byte μέσω JavaScript view δεν επιτρέπεται πλέον να μετρήσει ως επιτυχία primitive write/restore. Κάθε restoration error ακυρώνει το multi-buffer PASS.

TEST A: ίδιος hardware έλεγχος 3 buffers/9 positions, με αυστηρότερη απόδειξη restore. Δεν αποδεικνύει arbitrary R/W εκτός των owned buffers.

TEST B: ΜΗΝ το τρέξεις προς το παρόν. Η Afterglow p39 δεν έχει ενσωματωθεί: χρειάζεται ξεχωριστή συγκριτική εξέταση συμβατότητας.

Kernel exploit 14.04: ΟΧΙ επιβεβαιωμένο. Kernel R/W: ΟΧΙ υλοποιημένο.
