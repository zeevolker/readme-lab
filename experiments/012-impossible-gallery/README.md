<h1><img src="assets/masthead.svg" width="960" alt="The Impossible Gallery"></h1>

<p align="left">
  <img src="assets/slip.svg" width="580" alt="01 Slip. Off-white block letters rise and fall above waves on near-black.">
  <img src="assets/fold.svg" width="372" alt="02 Fold. A cobalt line field buckles along a diagonal crease on off-white.">
</p>

[View Slip as a still](assets/slip-static.svg)

<p align="left">
  <img src="assets/reading-note.svg" width="268" alt="Reading note. Follow the line from a crease to an orbit and then to a field of points.">
  <img src="assets/parallax.svg" width="684" alt="03 Parallax. Offset, tilted orbits form a wide lens on near-black.">
</p>

<details>
<summary><strong>04 / Enter the last room</strong></summary>

<p align="left">
  <img src="assets/residue.svg" width="760" alt="04 Residue. A displaced point field leaves a pale trace across vermilion.">
</p>

</details>

## Research question

Can a GitHub README act as a digital art gallery through modular composition, kinetic typography, generative geometry, and native navigation?

## Method

The masthead and Slip share geometric letterforms. Slip moves four letters against a ruled field in an eight-second SMIL loop. Fold shears a line field, Parallax offsets a family of orbits, and Residue samples a displaced grid. The [Python generator](generate.py) builds each plate independently.

Unequal image widths and natural wrapping use the native composition tested in [EXP-003](../003-breaking-the-grid/README.md). A text disclosure opens the last room using the interaction tested in [EXP-005](../005-nonlinear-experience/README.md). Images specify a width and use the SVG's intrinsic ratio, following the [EXP-011 refinement](../011-artificial-organism/README.md).

## Findings and limits

**Synthesis Verified.** Chrome 158 validation on GitHub passed in light and dark themes at 1440 × 900, 390 × 844, and 360 × 800. Slip and Fold shared a row on desktop, as did Reading Note and Parallax. On mobile, both pairs wrapped naturally and kept the 01–04 reading order. The SVGs kept their intrinsic proportions, with no fixed-height gaps or horizontal overflow.

Slip completed two eight-second cycles. The last room opened and closed through native disclosure with a click, a tap, or the keyboard. The [still composition](assets/slip-static.svg) opened as a separate SVG without animation.

GitHub aligned the bottom edges of Reading Note and Parallax. The local preview centered them vertically. On mobile, GitHub added a 6 px gap between stacked modules. It also linked each displayed image to its asset and drew a divider beneath the masthead heading. Creative review accepted these presentation differences.

Run `python generate.py` to reproduce the plates.

[Back to README Lab](../../README.md)
