# Public research cross-check — 2026-12-13

Research repository: https://github.com/idntusemodz/14.04-Webkit-Testing/tree/main/research

The project reports WebKit userland R/W, but no verified kernel escalation for 14.04. Its newer reports reject Glycerin /dev/dce AIO race as structurally nonviable, reject apm teardown UAF, and correct misleading p14 ioctl knote success. The later p15 context-table lifecycle returned normal duplicate/double-destroy errors; p16 flip-dispatcher analysis also did not establish kernel R/W. These are the project's published claims and analyses, not independent reproduction on hardware.

This package independently checks the *uploaded ELF data structure* and supplied address-list consistency only. The reported SHA-256 agrees with the research repository's published dump hash, which is not an independent proof of dump provenance.

Missing for independent function-symbol verification: authoritative function-boundary data, build symbols, or a separately validated disassembly with function signatures and reproducible matching.

Missing for kernel R/W verification: independently reviewed, reproducible on-console evidence of controlled kernel memory reads and writes with rollback and provenance. This package deliberately does not attempt kernel exploitation or write kernel memory.
