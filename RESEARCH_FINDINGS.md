# BLACKDIAMOND V62 — evidence ledger (2026-12-13)

## User-supplied starter ZIP
- Contains an ELF64 x86-64 kernel image, a gzip copy, generated offsets and symbols, and strings. It contains no runnable Glycerin exploit.
- The offsets JSON stores low-32-bit virtual addresses for entries that should be full 64-bit addresses. **Never load these directly into a runtime exploit or patch table.**
- Auto-generated `sub_...` names are not independently validated symbols.
- Binary authenticity and console firmware provenance remain unverified.

## External project claims (not independently reproduced on hardware)
Research: https://github.com/idntusemodz/14.04-Webkit-Testing/tree/main/research
- WebKit userland UAF / arbitrary read-write claimed to work.
- Glycerin `/dev/dce` AIO race classified structurally dead: no useful in-flight free/UAF.
- `apm_clone` route blocked, including `apm d_close` repointed to a no-op (corrected finding).
- p14 `knote=0` is a hardcoded success, not knote creation.
- p15 context create/destroy lifecycle behaved normally, no double-free.
- p16 flip dispatcher analyzed; reachable branches did not provide kernel escalation.
- p17–p19 include active fuzzing and may freeze a console; NOT bundled here.

## Research priorities
1. Compare exact ELF segment maps and bytes before accepting any offsets.
2. Separate browser userland checks from kernel-access claims.
3. Collect developer hardware logs, timestamps, firmware and test version.
4. Treat panic/freeze as a symptom, never proof of exploitation.
