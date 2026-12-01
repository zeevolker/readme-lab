# README Lab

**Exploring GitHub README as a Creative Medium.**

README Lab is an independent creative technology research lab. Its experiments ask how much a GitHub README can do with the formats and interactions it already supports. Each study pairs a small specimen with observations from the public renderer.

## Research philosophy

A README is both a document and a surface with rules of its own. Working within those rules makes it possible to ask focused questions about motion, layout, theming, and interaction. A behavior that survives local testing and fails on GitHub is as informative as one that works in both.

## Research principles

- Keep each specimen small enough to isolate the behavior under study.
- Work with native Markdown, HTML, SVG, and image formats. Keep experimental assets and reproducible source in the repository.
- Record failed and inconsistent behaviors with the same care as successes. Provide a static or direct route when the specimen calls for one.

<a name="eksperimen-lanjutan"></a>

## Experiment index

| Experiment | Research focus |
| --- | --- |
| [EXP-001 — Motion Without JavaScript](experiments/001-motion-without-javascript/README.md) | SMIL, CSS keyframes, and GIF in an embedded image |
| [EXP-002 — Morphogenesis](experiments/002-morphogenesis/README.md) | Continuous interpolation between SVG paths |
| [EXP-003 — Breaking the Grid](experiments/003-breaking-the-grid/README.md) | Modular and asymmetric layout with native markup |
| [EXP-004 — Environmental Adaptation](experiments/004-environmental-adaptation/README.md) | Image selection by browser color preference |
| [EXP-005 — Nonlinear Experience](experiments/005-nonlinear-experience/README.md) | Collapsible panels, keyboard interaction, and anchors |
| [EXP-006 — Computational Canvas](experiments/006-computational-canvas/README.md) | Native 3D rendering with an STL fence and the GitHub file viewer |
| [EXP-007 — Network Topology](experiments/007-network-topology/README.md) | Cycles, clusters, and visual hierarchy in Mermaid |
| [EXP-008 — Synthetic Geography](experiments/008-synthetic-geography/README.md) | A fictional archipelago in native GitHub GeoJSON views |
| [EXP-009 — Autonomous Artifact](experiments/009-autonomous-artifact/README.md) | A persistent cellular field advanced by a manual GitHub workflow |
| [EXP-010 — Temporal Identity](experiments/010-temporal-identity/README.md) | Four visual phases generated from UTC time slots |
| [EXP-011 — Anatomy of an Artificial Organism](experiments/011-artificial-organism/README.md) | A fictional anatomy archive combining motion, modular layout, themes, and disclosure |
| [EXP-012 — The Impossible Gallery](experiments/012-impossible-gallery/README.md) | A digital exhibition built from kinetic type, generative plates, and native navigation |
| [EXP-013 — SIGNAL / NOISE](experiments/013-signal-noise/README.md) | Animated transmission, discrete disturbance states, and a spatial signal surface |

## Method and scope

Specimens are first observed in a local browser, then tested on GitHub.com. The notes identify the environment and use evidence suited to the question, such as sequential frames, rendered attributes, selected image sources, or measured layout. Development is AI-assisted. The research record distinguishes browser observations, automated measurements, and manual verification where relevant.

The findings apply to the tested GitHub pages, browsers, and viewports. GitHub's renderer and styles, browser settings, and device behavior can change the result.

## EXP-001 — Motion Without JavaScript

Three images share one composition. A mint point orbits a rotating diamond that grows to 135% and returns to its starting size over 3.6 seconds.

| SVG · SMIL | SVG · CSS keyframes | Animated GIF |
| --- | --- | --- |
| ![Rotating diamond and orbiting mint point, SMIL version](assets/motion-smil.svg) | ![Rotating diamond and orbiting mint point, CSS keyframes version](assets/motion-css.svg) | ![Rotating diamond and orbiting mint point, GIF version](assets/motion.gif) |
| 1,144 bytes | 1,148 bytes | 133,761 bytes |

[Static version](assets/motion-static.svg) · [Experiment notes and source](experiments/001-motion-without-javascript/README.md)

<a name="pengujian-lokal"></a>

All three images animated when embedded on this GitHub README in Chrome. The experiment notes describe the local comparison, including reduced-motion emulation.

<a name="reproduksi"></a>

The [generator](generators/generate.py) rebuilds the four assets with Python and Pillow.
