BLACKDIAMOND P14 V2 — kernel-stage instrumentation (14.04)

ΠΡΑΓΜΑΤΙΚΗ ΑΛΛΑΓΗ: jb-g.js
- BD-V2-STAGE WEBKIT_START πριν από establishPrimitive.
- BD-V2-WAIT WEBKIT_PENDING κάθε 10 δευτερόλεπτα όσο εκκρεμεί το Promise (μόνο εφόσον εκτελούνται timers).
- BD-V2-STAGE WEBKIT_RESOLVED ή WEBKIT_REJECTED με χρόνο.
- BD-V2-STAGE AFTERGLOW_PROBE_DONE με kernel_rw=NOT_VERIFIED.

ΔΕΝ άλλαξαν τα kernel offsets, τα sprays, το Afterglow exploit ή τα patches.
Δεν αποδεικνύεται kernel R/W, HEN ή GoldHEN.

GitHub: Ανέβασε τα αρχεία ΑΠΕΥΘΕΙΑΣ στον υπάρχοντα φάκελο
bd-combined-v13-p14/ishinoo-p14/ (χωρίς επιπλέον υποφάκελο).
Η αλλαγή στο jb-g.js πρέπει να αντικαταστήσει την παλιά έκδοση.
Στο PS4 ξεκίνα μόνο από index.html -> p14 diagnostic probe.
Ενδεχόμενο πάγωμα του WebProcess μπορεί να σταματήσει και τα heartbeat timers.
Απόφυγε HEN/run και kernel patching.

Το Afterglow διατηρεί τις αρχικές ειδοποιήσεις πνευματικών δικαιωμάτων AGPL.
