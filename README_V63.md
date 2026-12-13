# BLACKDIAMOND V63 — ELF segment and evidence audit

Created from the user-supplied PS4 14.04 Jailbreak Starter Pack ZIP. **Offline only; not a jailbreak.**

## Deliverables
- `bd63_verify.py`: ELF64 little-endian PT_LOAD parser; independently calculates file offset -> virtual address; counts offsets outside loadable file ranges; checks synthetic symbol naming; compares kernel SHA-256.
- `bd63_report.json`: actual audit of supplied ZIP.
- `bd63_corrected_offsets.json`: corrected mapping for 189,237 entries only. These are **derived addresses**, NOT verified kernel function boundaries or exploit offsets. Never auto-import them into kernel patches.
- `bd63-logs.html`: standalone browser page to classify pasted/imported logs; never runs a PS4 exploit, never uploads logs, and always marks kernel R/W unverified.
- `RESEARCH_STATUS.md`: verification boundaries and public research references.

## Windows
`py -3 bd63_verify.py "PS4 14.04 Jailbreak Starter Pack.zip" --out my_report.json --corrected my_offsets.json`

## GitHub Pages
Upload `bd63-logs.html` to repository root, open `https://iblackdiamonds.github.io/bd63-logs.html`, paste PS4 logs, click Analyze, then Save report. This does not run tests on PS4. Actual PS4 evidence must be collected separately by the developer/tester.

## Important distinctions
- 189,237 mapped entries means their file offsets fall in ELF PT_LOAD file ranges. It does NOT validate the corresponding code as real functions.
- The 60,139 unmapped entries may be headers, gaps, non-load data, or other generated artifacts; they are not kernel virtual-address mappings from PT_LOAD.
- The symbol table is synthetic `sub_*` output and cannot independently establish authentic kernel symbols.
- Firmware 14.04 kernel read/write remains unverified. No working exploit was created or claimed.
- Do not interpret absence of a log line or console freeze as proof of exploitation.
