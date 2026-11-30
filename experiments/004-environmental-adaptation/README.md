# EXP-004 — Environmental Adaptation

Which preference controls a theme-dependent image in a GitHub README?

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img src="light.svg" width="100%" alt="A blue disc on a cream grid in light mode, or a violet current and tilted orbit in dark mode.">
</picture>

[Solar Survey](light.svg) uses a grid, a hatched disc, and orthogonal blocks. [Night Current](dark.svg) uses a diagonal current and elliptical orbits on a dark field. Both SVGs are static and share a 9:4 aspect ratio.

<a name="uji-lokal"></a>

## Method

Local Chrome 158 tests tracked the image element's `currentSrc` at viewports of 900, 390, and 360 px. The preferred color scheme was changed while the page stayed open. A separate fallback test made both `source` conditions non-matching.

## Findings

Locally, light → dark → light selected `light.svg` → `dark.svg` → `light.svg` without a reload or a markup change. The displayed image measured 884 × 393, 374 × 166, and 344 × 153 px at the respective widths. The fallback selected `light.svg` in both color schemes. Solar Survey is 1,657 bytes, and Night Current is 1,840 bytes.

<a name="verifikasi-project-owner-di-github"></a>

Manual validation on GitHub covered both account themes for each browser or system preference:

| Browser or system preference | GitHub account theme | Selected artwork |
| --- | --- | --- |
| Light | Light and dark | Solar Survey |
| Dark | Light and dark | Night Current |

## Limits

In the tested GitHub environment, changing only the account theme left the artwork in place. The image followed the browser's color-scheme preference. The account theme controls how GitHub's interface looks and can be set independently. [GitHub theme settings](https://docs.github.com/en/get-started/accessibility/managing-your-theme-settings)

[Back to README Lab](../../README.md)
