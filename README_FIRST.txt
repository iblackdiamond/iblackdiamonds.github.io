BLACKDIAMOND V65 — SOURCE-BASED SAFE AUDIT (2026-12-13)

CONFIRMED from the V64 P12 source package:
- jb-g.js host kernel-table guard uses NEED_K only when afterglow is absent.
- 14.04 entry in ps4_offsets.js inherits 14.00 userland fields and explicitly says kernel=NONE.
- The reported PROOF-FAIL is expected on a bare P12 launch without ?afterglow=...; it is not evidence that adding fake k_* fields will make a kernel exploit work.
- Static HTTP 200 tests confirm availability, not kernel functionality.

INSTALL: upload ONLY p12-isolated/offset-audit.html to the matching GitHub directory.
DO NOT replace jb-g.js, afterglow-g.js, ps4_offsets.js, or launch.html.

BROWSER: https://iblackdiamond.github.io/iblackdiamonds.github.io/p12-isolated/offset-audit.html
Click Run audit, take photo of result. No exploit is executed.

PC OFFLINE: python audit_p12.py PATH_TO_P12_FOLDER
TESTS: python -m unittest discover -s tests -v

No exploit or kernel R/W claims. No invented offsets. No console tests run.
