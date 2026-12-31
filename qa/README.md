# Verification run

Actual Chromium 158.0.1 headless Chromium runtime on 2026-12-31; direct file:// entry, browser context offline, HTTP(S) requests explicitly blocked; SwiftShader-compatible WebGL enabled. Browser report is actual-browser-results.json.

- 60/60 slide routes and 25 selected chart/crystal/scale/PN/mask/Bell modes.
- 0 unexpected JS exceptions, console errors, failed routes or HTTP(S) requests.
- PN slider changed numeric bias labels, and both local Python/CSV buttons appeared.
- Bell six stages: WebGL renderer active; three models successfully loaded, 12 label elements; stage 4 active amplifier state. Actual public-edition screenshots are in ../docs/media/.
- Python unittest: 5/5 tests passed; CSV and JSON generated with standard library.

Browser test harness is optional developer QA. To repeat, install `playwright` and obtain a compatible Chromium executable in a test environment; run `python scripts/build.py`, then set `CHROMIUM_EXECUTABLE` if using a manually provided Chromium before running `node qa/browser-smoke.cjs`. Outputs go to dist/browser-qa/ without overwriting the archived QA result. The no-sandbox switches are for an isolated CI environment, not a recommendation to disable sandboxing in daily browser use. Code itself does not need Node or Python to display the lesson.

Scope: targeted 1440×900 desktop smoke test, not a complete mobile/accessibility audit or licensing warranty. All 60 slides are still present, and independently generated diagrams and interactive code were retained; archived images and document bytes were conservatively withheld.
