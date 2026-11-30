# EXP-003 — Breaking the Grid

How far can native README markup take a modular, asymmetric layout? Eight independent SVGs test three arrangements without custom CSS.

## A — Inline Composition

<p align="center">
  <img src="assets/inline-wide.svg" width="272" height="112" alt="Three pale curves on a blue field">
  <img src="assets/inline-mid.svg" width="132" height="112" alt="Two triangles on a cream field">
  <img src="assets/inline-small.svg" width="88" height="112" alt="Black ring on an orange field">
</p>

Three images share a height. The paragraph centers the modules when they sit together or wrap onto a second line.

## B — Table Composition

<table>
  <thead>
    <tr><th colspan="3">Fold study</th></tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="2" align="center" valign="middle"><img src="assets/table-portrait.svg" width="116" height="166" alt="A diagonal orange plane on a vertical grid"></td>
      <td colspan="2" align="center"><img src="assets/table-span.svg" width="210" height="78" alt="Two zigzag lines on a blue field"></td>
    </tr>
    <tr>
      <td align="left"><strong>Fold line</strong><br>Two directions meet.</td>
      <td align="right">Form study<br>01 / 02</td>
    </tr>
  </tbody>
</table>

The portrait spans two rows. The horizontal illustration and the title span columns. The lower notes remain selectable text.

## C — Asymmetric Composition

<p align="left">
  <img src="assets/asym-field.svg" width="72%" alt="Orange waves on a dark field">
</p>

<p align="right">
  <img src="assets/asym-offset.svg" width="118" height="68" alt="An angular blue line on a cream field">
  <img src="assets/asym-terminal.svg" width="74" height="68" alt="A ring and its center point on a blue field">
</p>

A large field starts at the left edge. Two small modules align to the right on the next line, leaving open space between the two visual weights.

<a name="uji-lokal"></a>

## Method

The same markup was measured in Chrome 158, first as local HTML without GitHub styles, then on GitHub at 900 and 1,280 px desktop widths and 320, 360, and 390 px mobile widths. In the local test, replacing one inline module with a same-ratio image left the other seven in place.

## Findings

- **Inline.** GitHub showed all three modules on one centered line at desktop widths. At mobile widths, they wrapped into centered rows of one and two. At 320 px, the widest image scaled from 272 to 254 px while keeping its proportions.
- **Table.** GitHub retained `colspan` and `rowspan`, with no horizontal overflow at the tested widths. The local table extended 32 px beyond its content area at 320 px. On GitHub at that width, the portrait narrowed from 116 to about 24 px, making its detail difficult to read.
- **Asymmetric.** GitHub kept the field at 72% of the content width and the small modules side by side on the right. The rendered DOM retained `align`, `valign`, `width`, and `height`, including the percentage width.

The wrapping, merged cells, and asymmetric alignment were also confirmed manually on GitHub.

### Local measurements

| Viewport | Inline images per row | Table width / overflow | Asymmetric field |
| ---: | --- | ---: | ---: |
| 900 px | 3 | 342 / 0 px | 636 × 223 px |
| 390 px | 1 + 2 | 342 / 0 px | 269 × 94 px |
| 360 px | 1 + 2 | 342 / 0 px | 248 × 87 px |
| 320 px | 1 + 2 | 336 / 32 px | 219 × 77 px |

## Limits

Native markup can keep modules independent and responsive. The table trades detail for fit at narrow widths. GitHub applies its own markup filtering and styles. [GitHub Markup](https://github.com/github/markup#github-markup)

Each module is a separate file in [the asset directory](assets/). [Back to README Lab](../../README.md)
