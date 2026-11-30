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

Slip and Fold share a row on desktop. Their light and dark fields bring type and linework into the same view. Parallax takes the wider position in the next row, with a reading note about the path from crease to orbit to field. The vermilion plate closes that sequence when the reader opens the last room.

Local Chrome checks cover light and dark surroundings, three viewport widths, natural wrapping, and disclosure. On narrow screens the reading order stays 01–04 as the pairs stack. The palette is the same in both themes. The specimen awaits validation on GitHub. The [still composition](assets/slip-static.svg) offers a motion-free view.

Run `python generate.py` to reproduce the plates.

[Back to README Lab](../../README.md)
