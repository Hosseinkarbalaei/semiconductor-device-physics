[English](README.md) · [فارسی](README.fa.md)

# Semiconductor Devices | Physics in Motion

**Hossein Karbalaei Hadi** · Electrical engineering · Interactive scientific education

![Crystal explorer in the public edition](docs/media/crystal-explorer.png)

A standalone Persian teaching presentation with 60 slides, original scientific diagrams, animated charts, interactive device models, and an explorable historical reconstruction of the Bell Labs point-contact transistor experiment. The public edition excludes copyrighted source documents and unlicensed visual material, substituting original educational diagrams and external references. The historical scenes are educational reconstructions, not documented photographs, TCAD simulations or verified replicas.

## Try it

| Deliverable | Use |
| --- | --- |
| Portable offline ZIP | Extract the **entire** archive; open `Semiconductor-Devices.html` in Chrome or Edge. Keep the accompanying `python/` folder next to it. |
| Source ZIP | Rebuild the same HTML from the extracted repository using Python. |
| Numerical companion | Run the analytic p–n model without any external dependencies. |

The release downloads, when attached, are under [Releases](https://github.com/Hosseinkarbalaei/semiconductor-device-physics/releases). Source archives generated automatically by GitHub are not the portable runnable ZIP.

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

## Quality and licensing

See [verification](docs/QA.md), [scientific and asset provenance](ASSET-INVENTORY.md), [architecture](docs/ARCHITECTURE.md), [project state](docs/PROJECT_STATE.md), [roadmap](docs/ROADMAP.md), and [release notes](docs/RELEASE_NOTES.md). The original authored **code** is MIT licensed; the teaching text, documentation, artwork and third-party content are not automatically covered by that license. See [license scope](docs/LICENSE_SCOPE.md), [MIT license](LICENSE) and [third-party notices](LICENSES/THIRD-PARTY-NOTICES.txt).

![Bell laboratory reconstruction in the public edition](docs/media/bell-lab.png)
