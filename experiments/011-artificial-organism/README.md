# EXP-011 — Anatomy of an Artificial Organism

A fictional research archive for a digital form that folds, expands, and returns to rest. The organism and its anatomy are invented.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/morphology-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/morphology-light.svg">
  <img src="assets/morphology-light.svg" width="960" height="460" alt="Eleven nested contours fold around a central chamber in a slow loop.">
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

The full view introduces the silhouette before either panel opens. The anatomy plates and the four-frame sequence give the same geometry two different readings. On a narrow screen the smaller plate falls onto its own line, and labels inside the wide SVGs get smaller, so each panel also describes its contents in text.

In Chrome 158, the locally rendered README played both theme variants as embedded images. The outer contour changed length during the cycle and returned to its starting geometry at ten seconds. Both panels opened independently with a pointer, a tap, and the keyboard. The layout fit the tested widths of 1,440, 390, and 360 px. Each animated SVG is about 66 kB, and the still is about 12 kB. The combined specimen has yet to be tested on GitHub. Theme selection follows the browser setting and can differ from the GitHub account theme. The static link provides a still view of the opening frame.

Generate all six plates with `python generate.py`.

[Browse the assets](assets/) · [Back to README Lab](../../README.md)
