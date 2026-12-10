AUDIT V2: Upload blackdiamond_1404_audit_v2.html to GitHub root. Open it on PS4 and press RUN AUDIT V2.
The existing binary is deliberately unchanged and invalid. hx_kevent.js is not added because upstream hx_kevent.js does not export the hxBridge interface required by sp_hx_krw.js. A fake bridge would be unsafe. hen_hook_audit.js is a passive classifier only. index.html is unchanged.
