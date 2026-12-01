<h1><picture><source media="(prefers-color-scheme: dark)" srcset="assets/signal-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/signal-light.svg"><img src="assets/signal-light.svg" width="960" alt="SIGNAL / NOISE"></picture></h1>
<p><img src="assets/transmission.svg" width="960" alt="01 / Transmission. An animated acid waveform crosses a ruled dark field."></p>
<p><picture><source media="(prefers-color-scheme: dark)" srcset="assets/noise-type-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/noise-type-light.svg"><img src="assets/noise-type-light.svg" width="960" alt="NOISE. Order is a temporary condition."></picture></p>

**Transmission archive** / Explore the system

<p align="left">
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/noise-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/noise-light.svg"><img src="assets/noise-light.svg" width="306" alt="02 / Noise. Disturbance samples form a field of dots."></picture>
  <picture><source media="(prefers-color-scheme: dark)" srcset="assets/interference-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/interference-light.svg"><img src="assets/interference-light.svg" width="306" alt="03 / Interference. Overlapping signal phases deform nested orbits."></picture>
  <a href="#decode-transmission"><img src="assets/decode-link.svg" width="306" alt="04 / Go to Decode the Transmission"></a>
</p>

[Jump to Decode](#decode-transmission) · [View the static transmission](assets/transmission-static.svg)

<a name="decode-transmission"></a>

<h2><img src="assets/decode-heading.svg" width="960" alt="04 / Decode the Transmission"></h2>

Open any combination of samples to compare settings. Percentages refer to the amplitude multiplier applied to a fixed disturbance field.

<details open>
<summary><strong>100% noise</strong> — Maximum disturbance</summary>

<p><img src="assets/decode-100.svg" width="960" alt="Waveform at 100% disturbance amplitude."></p>

Maximum disturbance covers much of the underlying contour.

</details>

<details>
<summary><strong>75% noise</strong> — High disturbance</summary>

<p><img src="assets/decode-075.svg" width="960" alt="Waveform at 75% disturbance amplitude."></p>

The broad excursions begin to reconnect between bursts.

</details>

<details>
<summary><strong>50% noise</strong> — Interference</summary>

<p><img src="assets/decode-050.svg" width="960" alt="Waveform at 50% disturbance amplitude."></p>

Both the underlying contour and the disturbance are visible.

</details>

<details>
<summary><strong>25% noise</strong> — Low disturbance</summary>

<p><img src="assets/decode-025.svg" width="960" alt="Waveform at 25% disturbance amplitude."></p>

The slower waveform dominates while small variations remain.

</details>

<details>
<summary><strong>0% noise</strong> — Clear signal</summary>

<p><img src="assets/decode-000.svg" width="960" alt="Waveform at 0% disturbance amplitude."></p>

The three base harmonics appear without added disturbance.

</details>

<h2><img src="assets/surface-heading.svg" width="960" alt="05 / Signal Surface"></h2>

<img src="assets/signal-surface.svg" width="960" alt="A wireframe projects the same sampled surface as the STL mesh.">

[Open the native STL file viewer](signal-surface.stl) · [Open the static wireframe](assets/signal-surface.svg)

<details>
<summary><strong>Open embedded STL</strong></summary>

```stl
{{SIGNAL_SURFACE_STL}}
```

</details>

## Research question

Can a GitHub README provide a coherent exploration of signal and noise through animated computational graphics, discrete interactive states, and spatial representation?

## Method

The base signal adds three harmonics. A seeded sum of 23 higher-frequency harmonics supplies the disturbance field. The mixed signal is the base plus 2.6 times the disturbance amplitude times that field. Transmission advances the phase over eight seconds. The five Decode states hold phase and sampling positions constant and vary just the amplitude. The archive plates sample the same disturbance and combine two phases of the base signal.

For the spatial extension, depth advances phase from 0 to 2π and raises the disturbance amplitude from 10% to 22%. Spatial samples average the disturbance over a narrow footprint to show the larger ridges. The wireframe projects the top vertices of the same triangulated surface that the STL closes with walls and a flat bottom. The embedded fence and the standalone STL carry identical geometry.

## Findings and limits

**Synthesis Verified with Renderer Limits.** In the initial automated Chrome validation on GitHub, the composition passed in both themes at 1440 × 900, 390 × 844, and 360 × 800. The archive stayed in one row on desktop and wrapped in reading order on mobile. Artwork selection followed the browser's color preference independently of the GitHub interface theme.

Transmission completed two eight-second cycles with continuity at each loop boundary. The static transmission SVG loaded from its raw URL. Its GitHub file page returned HTTP 503 during testing.

The acid Decode plate and the text link both scrolled to the visible Decode heading. All five disclosures worked independently with pointer, touch, and keyboard input. Multiple samples could be opened together and compared on the same amplitude scale.

The embedded STL rendered at 360 × 800 in the README file view and was inconsistent in other conditions. The standalone native viewer rendered in five of six viewport-and-theme combinations. Desktop rotation and the zoom, reset, and Wireframe controls worked in successful tests. Mobile drag was inconsistent, and pinch left the model unchanged. The tests recorded page and interaction timeouts alongside cases where the viewer appeared. The causes remain unverified. The static wireframe stayed available.

The README is about 327 kB and the standalone STL about 321 kB. The embedded fence repeats the standalone STL byte for byte, so the mesh accounts for most of the README payload. All assets reproduce deterministically. Creative review accepted the published composition.

**Project owner validation.** In a separate hands-on desktop Chrome session, 41 checks passed, with zero failures or partial results. Ten mobile checks were outside the session. All desktop categories passed, covering visual presentation, animation, navigation, Decode, both STL viewers, and environmental adaptation.

The owner verified desktop interaction directly, including mouse-drag rotation and scroll zoom for the embedded STL, native rotation and zoom controls, Solid, Surface Angle, and Wireframe modes, reset view, and the static Transmission link. The initial embedded load took an estimated 5–10 seconds. A subsequent refresh felt faster, and the cause of that difference remains unknown. Standalone STL load time was unmeasured.

The cross-theme test showed selective environmental adaptation. With GitHub's interface dark and the browser or system color preference set to light, SIGNAL, NOISE, the 02 / Noise archive plate, and the 03 / Interference archive plate displayed light variants. Transmission kept its dark background, and the Decode navigation plate stayed acid lime. The adaptive plates followed the browser preference, and the artwork remained readable in the tested combination.

Run `python generate.py` to rebuild the plates, mesh, and README from the [source template](README.source.md).

[Back to README Lab](../../README.md)
