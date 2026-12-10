BLACKDIAMOND 14.04 REVIEWED SAFETY PATCH

This archive contains a full copy of the supplied repository with only jb-g.js and afterglow-g.js modified, plus reports. Existing index.html unchanged.

Fixes: prevents false success UI; disables 14.02 payload fallback on 14.04; checks exact HEN 14.04 SHA-256 and size twice.

CURRENT STATUS: hen1404.bin in this archive is 293532 bytes and does NOT match the reported 515328-byte upstream binary. The modified host will REFUSE to load it. Do not launch exploit.

NOT FIXED: hx_kevent.js is absent; hxBridge missing; 14.04 kernel chain unverified; HEN hook beacon not integrated; no hardware testing performed.

SAFE TEST: open existing blackdiamond_1404_deep_audit.html and run audit. Do not replace active GitHub files before reviewing.
