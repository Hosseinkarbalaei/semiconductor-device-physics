# Verification

## Reproduce
- `python scripts/build.py`: assembles the exact reviewed artifact.
- `python scripts/verify.py`: checks byte count, SHA-256, HTML framing and absence of a base64 PDF signature.
- `python -m unittest discover -s python -v`: five p–n numerical invariant tests.
- Public browser QA evidence is recorded separately for the exact browser-tested artifact. A successful build or model test alone does not imply browser visual or scientific signoff.

## Recorded exact-artifact browser evidence

The byte-reproduced public HTML has SHA-256 `cff25c76b869c9cd2074ae03db267ba22f5c47791412ec8ce46069690575adfb`, 8,622,389 bytes. Actual offline Chromium 158.0.1 at 1440×900 checked 60 slide routes, 25 selected scene/mode routes and all six Bell stages. No failed routes, unexpected HTTP(S) requests, uncaught JavaScript exceptions or console errors were observed. PN controls and two local Python/data download links were checked. Five numerical tests passed. See [recorded browser results](../qa/actual-browser-results.json), [QA harness](../qa/README.md), and actual public screenshots under docs/media/. This is a targeted desktop functional/offline test; it is not a complete mobile, accessibility, licensing or peer-reviewed science audit.

## Hosted GitHub Actions

Exact release commit `a747ed477e2c84b22f5b9fedd05798fb37dc9b01` passed the [build, verification and Python model workflow](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/runs/52928419808). This hosted workflow is distinct from the recorded local offline Chromium rehearsal.
