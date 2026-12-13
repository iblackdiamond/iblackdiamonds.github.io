BLACKDIAMOND P14 — Kernel-stage audit V3 (14 Dec 2026)

CHANGE (jb-g.js): The V2 probe ignored probeAfterglow()'s returned {ok:false,reasons:[...]}, marked agOk=true and displayed DONE despite a BLOCKED result. V3 reads the actual verdict and displays BLOCKED; logs reasons and vector. This is a reporting correctness fix, NOT a new kernel exploit.

STATIC AUDIT FINDINGS:
1. afterglow-g.js probeAfterglow() tests base /dev/* open calls and numbered suffix opens; it needs >=3 accessible numbered units. Its 'clones' count represents successful repeated opens; it is not proof of distinct kernel clone allocations.
2. V2 hardware evidence: vector none, no clone device with numbered units, kernel_rw NOT_VERIFIED. It does not establish that every alternative kernel attack surface is absent.
3. ps4_offsets.js explicitly labels 14.04 kernel=NONE; 14.04 inherits 14.00 userland offsets only for probe. The presence of offset tables or payload files is not an exploit.
4. 14.04 kernel dump and offline offsets cannot supply a missing memory-corruption primitive by themselves.
5. The public well0nez Afterglow README lists support through 14.02, not 14.04. Other 14.04 projects make offline verification claims while reporting hardware testing pending.

NEXT ENGINEERING GATES:
- Obtain reproducible evidence for an independently functioning 14.04 kernel primitive before enabling writes or kernel patches.
- Keep probe and exploit-run paths distinct. Never treat a completed diagnostic as kernel success.
- Do not increase sprays, patch kernel memory, or load HEN based solely on a successful offset check.

UPLOAD: all files into existing bd-combined-v13-p14/ishinoo-p14/ folder; replaces existing files. Back up any local edits first.
LICENSE: Retain upstream authors' original copyright and AGPL license notices. No upstream source license was changed.
