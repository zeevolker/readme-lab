# EXP-001 — Motion Without JavaScript

Can an image animate inside a GitHub README without JavaScript in the artwork?

[View the side-by-side specimen](../../README.md#exp-001--motion-without-javascript) · [Static version](../../assets/motion-static.svg)

## Method

The specimen holds geometry and timing constant across three 240 × 144 images. A point orbits a rotating diamond, which grows to 135% and settles back over a 3.6-second loop. The two SVGs use SMIL and CSS keyframes. The GIF contains 60 frames.

## Findings

All three techniques animated as embedded images in Chrome 158, both in a local HTML page and on the public GitHub README. In the GitHub test, 12 captures over about 5.8 seconds showed the orbit and the changing center in each image. The SVGs were 1,144 bytes (SMIL) and 1,148 bytes (CSS). The GIF was 133,761 bytes. The 732-byte static SVG stayed still in the local comparison.

## Limits

In the local Chrome test, all three images continued moving when reduced motion was emulated on the containing page. That observation is specific to the test environment. The static SVG provides a motion-free version.

## Source

The two SVG techniques produced comparable motion in the tested embed at less than 1% of the GIF's file size. The [Python generator](../../generators/generate.py) builds all four assets with Pillow. Run `python generators/generate.py` from the lab root after installing Pillow.

[Back to README Lab](../../README.md)
