# BLACKDIAMOND — reviewed GitHub snapshot (14.04)

This is the user's uploaded repository snapshot with ONE functional web change: a missing `bd-combined-v13-p14/index.html` landing page was added. The existing exploit scripts are UNMODIFIED.

## Findings grounded in this ZIP
- The original combined directory had README.md and both subdirectories but no index.html.
- `blackdiamond-v13/hardware-test.html` and `blackdiamond-v13/p39-probe-v13.html` are present.
- `ishinoo-p14/index.html` and `ishinoo-p14/launch.html` are present.
- `blackdiamond-v13/jb-g.js` contains both `probeAfterglow` and a `runAfterglow` call, but its V13 p39 test page explicitly uses the diagnostic probe.
- `ishinoo-p14/afterglow-g.js` contains `the spray did not take` and `gave up after` error messages. These are failure paths, not evidence of successful kernel R/W.
- The ISHINOO package says its original Netlify provenance is unverified. It must not be represented as a verified copy of private fixes.
- No GoldHEN or verified kernel R/W is established by this static review.

## Deploy
Upload the `bd-combined-v13-p14/index.html` file to that same folder in GitHub. All existing files can remain as-is. The full ZIP is provided for archival convenience; avoid re-uploading the entire repository over working files.

## Test links
- `.../bd-combined-v13-p14/index.html`
- `.../bd-combined-v13-p14/blackdiamond-v13/hardware-test.html`
- `.../bd-combined-v13-p14/blackdiamond-v13/p39-probe-v13.html`
- `.../bd-combined-v13-p14/ishinoo-p14/index.html`

This patch does not attempt kernel exploitation, kernel writes, or HEN activation.
