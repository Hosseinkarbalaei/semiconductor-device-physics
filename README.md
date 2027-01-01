[English](README.md) · [فارسی](README.fa.md)

# Semiconductor Devices | Physics in Motion

![Original conceptual project cover](docs/media/project-poster.svg)

*Original conceptual cover; not an application screenshot.*

[![CI](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/workflows/ci.yml)


**Hossein Karbalaei Hadi** · Electrical engineering · Interactive scientific education

![Crystal explorer in the public edition](docs/media/crystal-explorer.png)

A standalone Persian teaching presentation with 60 slides, original scientific diagrams, animated charts, interactive device models, and an explorable historical reconstruction of the Bell Labs point-contact transistor experiment. The public edition excludes copyrighted source documents and unlicensed visual material, substituting original educational diagrams and external references. The historical scenes are educational reconstructions, not documented photographs, TCAD simulations or verified replicas.

## Try it — [v0.1.0](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/tag/v0.1.0)

| Deliverable | Use |
| --- | --- |
| [Portable offline ZIP (4.47 MB)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/semiconductor-device-physics-v0.1.0-offline.zip) | Extract the **entire** archive; open `Semiconductor-Devices.html` in Chrome or Edge. Keep the accompanying `python/` folder next to it. |
| [Source ZIP (4.88 MB)](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/semiconductor-device-physics-v0.1.0-source.zip) | Rebuild the same HTML from the extracted repository using Python. |
| Numerical companion | Run the analytic p–n model without any external dependencies. |

The [v0.1.0 release](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/tag/v0.1.0) contains both verified packages and [SHA256SUMS.txt](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases/download/v0.1.0/SHA256SUMS.txt). GitHub-generated source archives are for development, not the portable runnable ZIP. The tagged commit is `a747ed4`; [hosted build and model CI](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/actions/runs/52928419808) completed successfully.

**Controls:** Space/arrow keys, fullscreen, slide index, contextual controls. The numerical models and visual modules explain physical principles rather than reproduce a commercial device or predict fabrication outcomes.

## Build from source

Requires Python 3.10+; Node.js is optional for npm command aliases. No internet, package install or external build framework is needed for the offline assembly.

```sh
python scripts/build.py
python scripts/verify.py
python -m unittest discover -s python -v
```

Open `dist/Semiconductor-Devices.html` in a modern browser with WebGL enabled. The build also places the Python companion beside the HTML to preserve download links. To generate source and runnable ZIPs, use `python scripts/package.py`.

### Computational companion

```sh
python python/pn_depletion.py --bias -1
python python/pn_depletion.py --sweep python/results
```

The Python model independently calculates the abrupt silicon p–n depletion approximation using the same illustrative 300 K constants as the slide. It computes widths, charge balance, peak field and capacitance; five numerical tests verify dimensional and physical invariants. CSV and JSON results are included. Python is a real computational and build component, **not** a browser backend or a cosmetic language statistic. The browser itself uses JavaScript, HTML/CSS, Canvas, SVG and WebGL.

## Architecture

| Location | Purpose |
| --- | --- |
| `src/shell/` | Exact HTML framing fragments |
| `src/styles/` | Responsive styles and embedded open fonts |
| `src/assets/registry.json` | Audited public asset/reference payload |
| `src/runtime/` | Preserved generated browser bundles and integration code |
| `src/labs/bell-lab.html` | Independent offline Bell visual module, assembled into the deck |
| `python/` | Analytical model, reproducible sweep and tests |
| `scripts/` | Deterministic assembly, validation and distribution |
| `docs/` | Architecture, requirements, verification and roadmap |
| `LICENSES/` | Third-party notices |

This is a byte-reproducible source snapshot: the assembly pieces include generated upstream bundles. It is not claimed to contain every upstream editable authoring module or project file. Future work will extract stable scientific/data and renderer APIs where beneficial.

## Evidence and limitations

| Capability | Verified evidence at v0.1.0 |
| --- | --- |
| Offline presentation | 60 slide routes and 25 selected mode routes in actual Chromium; zero unexpected HTTP(S) requests or JavaScript/console errors. |
| Bell reconstruction | Six selected lab stages exercised; educational reconstruction, not a historical recording. |
| Analytical p–n model | Five unit tests and reproducible CSV/JSON sweep; physical assumptions stated. |
| Build integrity | Source ZIP rebuilds the exact HTML; artifact SHA checks and hosted CI passed. |

See [recorded browser results](qa/actual-browser-results.json) and [verification](docs/QA.md). These are targeted functional/numerical checks, not full device measurements, TCAD, scientific peer review or a comprehensive mobile/accessibility audit.

## Quality and licensing

See [verification](docs/QA.md), [scientific and asset provenance](ASSET-INVENTORY.md), [architecture](docs/ARCHITECTURE.md), [project state](docs/PROJECT_STATE.md), [roadmap](docs/ROADMAP.md), and [release notes](docs/RELEASE_NOTES.md). The original authored **code** is MIT licensed; the teaching text, documentation, artwork and third-party content are not automatically covered by that license. See [license scope](docs/LICENSE_SCOPE.md), [MIT license](LICENSE) and [third-party notices](LICENSES/THIRD-PARTY-NOTICES.txt).

![Bell laboratory reconstruction in the public edition](docs/media/bell-lab.png)
