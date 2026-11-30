# EXP-005 — Nonlinear Experience

One shape, three ways to read it. Can native README interactions let readers choose their own route through a specimen?

<a name="exp005-routes"></a>

[Observe](#exp005-observe) · [Deconstruct](#exp005-deconstruct) · [Reconstruct](#exp005-reconstruct) · [Jump to the joint map](#exp005-joint-map)

Open any route using its panel label. The index and cross-links test what happens when their destination is still closed.

<details>

<summary><img src="assets/observe.svg" width="56" height="24" alt=""> <strong>Observe</strong> · Read the whole form</summary>

<a name="exp005-observe"></a>

<a name="bentuk-utuh"></a>

### The whole form

<img src="assets/observe.svg" width="100%" alt="Three colored fragments meet at a center to form an asymmetric knot.">

Follow the violet curve toward the center and notice the **negative space** between the fragments.

[Take it apart → Deconstruct](#exp005-deconstruct) · [Back to routes](#exp005-routes)

</details>

<details>

<summary><strong>Deconstruct</strong> · Separate the fragments</summary>

<a name="exp005-deconstruct"></a>

<a name="tiga-fragmen"></a>

### Three fragments

![A violet curve, a mint angle, and a yellow arc separated along three axes.](assets/deconstruct.svg)

1. The **curve** draws the eye toward the center.
2. The **angle** changes direction.
3. The **short arc** gives the form an edge.

<details>

<summary><strong>Joint map</strong> · Open the second layer</summary>

<a name="exp005-joint-map"></a>

<a name="titik-sambung"></a>

#### The joint

Use the center as `(0, 0)`. Keep the space between the endpoints so the shape remains legible when a fragment moves.

[Put it together → Reconstruct](#exp005-reconstruct) · [Back to routes](#exp005-routes)

</details>

[See the whole form → Observe](#exp005-observe)

</details>

<details>

<summary><strong>Reconstruct</strong> · Change the arrangement</summary>

<a name="exp005-reconstruct"></a>

<a name="susunan-baru"></a>

### A new arrangement

![The same three fragments arranged along a diagonal from lower left to upper right.](assets/reconstruct.svg)

Keep the curve. Move the angle to the opposite side and rotate the arc to shift the rhythm from the center to the diagonal.

[Check the joint](#exp005-joint-map) · [Compare with Observe](#exp005-observe) · [Back to routes](#exp005-routes)

</details>

<a name="uji-lokal"></a>

## Method

Chrome 158 showed a local cmark-gfm render at 900, 390, and 360 px. The public GitHub README was tested at 1,440 × 900, 390 × 844, and 360 × 800 using clicks, emulated taps, and keyboard input. The automated tests read the rendered attributes, URL fragments, scroll positions, and computed visibility. Direct links were tested in fresh browser contexts. Manual validation agreed with the automated findings.

## Findings

- **Panels and keyboard.** The three panels opened and closed independently. The nested panel revealed its heading, inline code, and links. Markdown and artwork rendered, and Tab, Enter, and Space operated Observe. Measured text was at least 16 px, with no horizontal overflow in the tested views.
- **Thumbnail.** In the local render, clicking the image toggled Observe. On GitHub, the image was wrapped in a link to its SVG. Activating it opened the file from either panel state.
- **Cross-links.** In the local render, a fragment could reveal one or both closed panels. On GitHub, the fragment and scroll position could change while the destination stayed hidden. In one desktop run, the Deconstruct link moved the page from 692 to 923 px without opening the panel.
- **Direct links.** A fresh local load revealed both panels. On GitHub, the source fragment `#exp005-joint-map` left both panels closed. GitHub exposed the target as `user-content-exp005-joint-map` in the DOM. A direct link using that spelling briefly opened both panels on desktop before they closed, stayed open in the 360 px run, and gave mixed results across the 390 px runs.

## Limits

The experiment covers Chrome and emulated mobile viewports. Panel labels provide the dependable way to explore the tested GitHub README. Links to hidden content and image-based toggles depend on the rendered page's behavior. [GitHub collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) · [GitHub custom anchors](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting/basic-writing-and-formatting-syntax#custom-anchors)

[Specimen artwork](assets/) · [Back to README Lab](../../README.md)
