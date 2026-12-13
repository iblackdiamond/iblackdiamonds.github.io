BLACKDIAMOND CLEAN CORE V1 — 2026-12-13

PURPOSE: A single versioned baseline, not a jailbreak.

WHAT CHANGED: Consolidated a known local P12 snapshot without modifying its exploit JS; added a separate read-only landing page and reproducible PC audit. No automatic probe/exploit execution.

SOURCE: Existing local archive BLACKDIAMOND_V64_MISSING_FILES_ONLY.zip, p12-isolated folder. This is a snapshot, not claimed to be the newest live GitHub revision. Existing repository may differ.

DEPLOY: Upload blackdiamond-clean-core-v1.html and the 8 adjacent files together to a NEW directory named clean-core-v1/ on your GitHub repo. Do not overwrite your working p12-isolated directory.

PS4 URL: https://iblackdiamond.github.io/iblackdiamonds.github.io/clean-core-v1/blackdiamond-clean-core-v1.html

CLICK CHECK FILES: HTTP availability only. This does not execute the exploit, kernel probes, or HEN.

EXPERIMENTAL: launch.html is included as an unchanged reference but is not automatically executed. Do not launch it as a safe test.

LIMITS: Kernel R/W NOT VERIFIED; HEN NOT VERIFIED; 14.04 kernel vector not identified. Inherited 14.00 offsets are not independent 14.04 proof.

Audit OFFLINE_AUDIT.json contains SHA256 for each source and Node syntax checks.
