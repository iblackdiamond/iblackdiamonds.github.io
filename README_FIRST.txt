BLACKDIAMOND V69 — OFFLINE RESEARCH AUDIT

This package DOES NOT create or execute a kernel exploit.
It inspects the two supplied archives without executing their code.

Windows:
  py v69_offline_audit.py "PS4 14.04 Jailbreak Starter Pack(1).zip" "afterglow-1404-probe-testers-p13(1).zip"

The two ZIPs must be alongside the script, or provide full paths.
The output is v69_report.json.

Results from supplied archives: 8/8 static checks passed.
This means only that expected files, declarations, and route markers exist.
The P13 source explicitly declares kernel=NONE for 14.04.
The P13 README's read-only safety claim is not a hardware validation.
Kernel R/W is NOT VERIFIED. No kernel offsets were synthesized.

No GitHub upload is needed for this offline package.
