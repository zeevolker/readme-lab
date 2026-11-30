# EXP-011 — Anatomy of an Artificial Organism

A fictional research archive for a digital form that folds, expands, and returns to rest. The organism and its anatomy are invented.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/morphology-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/morphology-light.svg">
  <img src="assets/morphology-light.svg" width="960" alt="Eleven nested contours fold around a central chamber in a slow loop.">
</picture>

[View the static morphology](assets/morphology-static.svg)

<details>
<summary><strong>Internal Anatomy</strong></summary>

The wider section follows the membrane inward. The smaller plate isolates the chamber as two rings of sampled points.

<p align="right">
  <img src="assets/membrane.svg" width="344" height="201" alt="A radial membrane section with five nested contours crossing a measurement axis.">
  <img src="assets/chamber.svg" width="201" height="201" alt="Two concentric fields of sampled points surround a dark central chamber.">
</p>

</details>

<details>
<summary><strong>Behavioral Study</strong></summary>

Four frames isolate the change of shape over one ten-second cycle. The final movement returns the membrane to its starting contour.

<p align="left">
  <img src="assets/cycle.svg" width="720" height="206" alt="Four silhouettes show the membrane at rest, during a fold, at the crest, and on its return.">
</p>

</details>

## Research question

Can motion, an asymmetric layout, theme selection, and native interaction create a more immersive README than any of those techniques alone?

## Method

The morphology uses the embedded SVG motion tested in EXP-001 and the matched path commands tested in EXP-002. Independent plates use the unequal image widths, alignment, and natural wrapping explored in EXP-003. The hero follows the browser's color preference as in EXP-004. Text-only disclosure controls apply the keyboard findings of EXP-005.

The [Python generator](generate.py) samples each contour at 72 points. Every keyframe preserves point order, and the closing frame repeats the first. The internal and behavioral plates reuse the same contour geometry, so the reader can move from an overall impression to a section and then a sequence. Each plate can be replaced independently.

## Findings and limits

On GitHub in Chrome 158, both embedded SVGs morphed across two ten-second cycles. The outer contour returned to its starting geometry at each loop boundary. The browser's color preference selected the light or dark plate. When neither source matched in the browser test, the light fallback loaded. The static link opened a separate SVG of the first frame.

Both panels opened and closed independently with clicks, taps, and keyboard controls (Tab, Enter, and Space). The anatomy plates stayed right-aligned and wrapped onto separate lines on narrow screens. At 390 and 360 px, GitHub's original hero box stayed 460 px tall even as the visible artwork shrank. In the local refinement preview, the hero used its intrinsic ratio and the box followed the artwork height. The anatomy plates already scaled proportionally on GitHub.

The GitHub tests verified the combination of embedded SMIL motion, path morphing, modular alignment, theme-aware artwork, and native disclosure. In the visual review, the repeating contours connect the hero, anatomy, and movement study. The result feels closer to an interactive editorial illustration within a document than a fully immersive exhibition. Small labels inside the wide SVGs are harder to read on mobile. Descriptions remain available as text. The GitHub interface theme and the browser's color preference can differ.

Generate all six plates with `python generate.py`.

[Browse the assets](assets/) · [Back to README Lab](../../README.md)
