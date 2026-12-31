# Architecture

The deliverable is an offline single-document learning presentation, not a server-backed LMS. The public snapshot preserves exact assembled bytes and explicitly separates reconstructed source parts from bundled upstream runtime code.

```mermaid
flowchart LR
  Style[CSS and shell] --> Build[Python deterministic assembler]
  Registry[Public asset and reference registry] --> Build
  Runtime[Generated JS runtime] --> Build
  Bell[Bell lab HTML] --> Build
  Build --> HTML[Standalone offline HTML]
  HTML --> Browser[Canvas / SVG / WebGL in browser]
  PN[Python analytical PN model] --> Tests[Numerical tests and CSV / JSON sweep]
  PN -. independent check of visible assumptions .-> HTML
```

The build uses only verified manifest paths. The nested lab is encoded at assembly, not fetched on demand. The browser JavaScript owns interactive state, render loops and visual behavior. Python operates independently: it assembles the exact artifact and implements a tested abrupt-junction analytical model, including reproducible sweeps. The numerical model is not a general TCAD solver. There is no backend, WebSocket, API service or external rendering dependency claimed.

Source SVG/canvas/3D illustrations distinguish educational geometry and measurement. The satellite archive/photo material is replaced with original educational graphics and reference links. The project does not redistribute original full reports or course materials. Future refactoring may split stable model, renderer and input modules with tests; generated bundles are currently preserved for fidelity.
