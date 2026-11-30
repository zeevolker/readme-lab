# EXP-002 — Morphogenesis

Can an embedded SVG interpolate its actual geometry inside a GitHub README?

![Thirteen layered contours morph from an ellipse into a rounded square and two lobed forms](morphogenesis.svg)

[Static view of the three-lobed form](static.svg)

## Method

Thirteen contours use 24 cubic Bézier segments with matching point order at every keyframe. SMIL interpolates the path's `d` attribute. Easing slows the changes at keyframes, and identical first and last paths close the 12-second loop. The palette and background stay fixed.

## Findings

In Chrome 158, twelve local captures showed that the silhouette changed and returned to its initial form without a visible jump. The static version stayed still. On GitHub, fifteen captures over almost 14 seconds showed that the normalized radial spread changed from 0.0546 to 0.1655. At the same phase one cycle later, the sampled outer contour differed by an average of 0.08 px. The smooth transition and repeat were also confirmed manually.

## Limits

The measurements cover one embedded artwork in the tested browser. The animated SVG is 69,028 bytes. The static version is 11,766 bytes.

The result shows continuous path morphing in the tested GitHub embed.

## Source

Run `python generate.py` in this directory to rebuild both assets with the Python standard library. [Generator source](generate.py)

[Back to README Lab](../../README.md)
