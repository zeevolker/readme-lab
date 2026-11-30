"""Build the SVGs for The Impossible Gallery using the Python standard library."""

from argparse import ArgumentParser
from math import cos, pi, sin, tau
from pathlib import Path

BLUE, PAPER, RED, INK = "#142CBF", "#F3F0E6", "#C93925", "#151514"
GLYPHS = {
    "A": "M.3 7V2.2L2.5 .4 4.7 2.2V7M.4 4.7H4.6",
    "B": "M.4 7V.4H3.6L4.6 1.25V2.55L3.55 3.5H.4M3.55 3.5L4.6 4.45V6.15L3.6 7H.4",
    "E": "M4.6 .4H.4V7H4.6M.4 3.7H3.9",
    "G": "M4.5 1.3L3.6 .4H1.45L.4 1.45V5.95L1.45 7H3.62L4.6 6.05V4H2.85",
    "I": "M2.5 .4V7",
    "L": "M.4 .4V7H4.6",
    "M": "M.35 7V.4H.7L2.5 3.2 4.3 .4H4.65V7",
    "O": "M1.45 .4H3.55L4.6 1.45V5.95L3.55 7H1.45L.4 5.95V1.45Z",
    "P": "M.4 7V.4H3.55L4.6 1.45V3.1L3.55 4.15H.4",
    "R": "M.4 7V.4H3.55L4.6 1.45V2.8L3.55 3.85H.4M2.6 3.85L4.6 7",
    "S": "M4.55 1.3L3.65 .4H1.4L.4 1.4V2.65L1.42 3.65H3.6L4.6 4.65V6L3.6 7H1.35L.4 6.05",
    "Y": "M.4 .4L2.5 3.8 4.6 .4M2.5 3.8V7",
}


def plate(width, height, title, description, background, art):
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        f'<desc id="desc">{description}</desc>',
        f'<rect width="{width}" height="{height}" fill="{background}"/>',
        *art,
        "</svg>",
        "",
    ])


def glyph(letter, x, y, scale, color):
    return (f'<path d="{GLYPHS[letter]}" transform="translate({x} {y}) scale({scale})" '
            f'fill="none" stroke="{color}" stroke-width="1.38" stroke-linejoin="bevel"/>')


def trace(points, color, width=1, attrs=""):
    vertices = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<polyline points="{vertices}" fill="none" stroke="{color}" stroke-width="{width}" {attrs}/>'


def masthead():
    art = [
        f'<path d="M31 45H929M31 297H929M730 173V278" fill="none" stroke="{PAPER}" opacity=".48"/>',
        f'<text x="32" y="32" fill="{PAPER}" font-family="monospace" font-size="22" font-weight="bold">THE</text>',
    ]
    for i, ch in enumerate("IMPOSSIBLE"):
        art.append(glyph(ch, 35 + 92 * i, 67, 14, PAPER))
    for i, ch in enumerate("GALLERY"):
        art.append(glyph(ch, 35 + 94 * i, 180, 13, PAPER))
    for i in range(6):
        art.append(f'<ellipse cx="831" cy="226" rx="{25 + 9*i}" ry="{55 - 5*i}" transform="rotate(-24 831 226)" fill="none" stroke="{PAPER}" opacity=".72"/>')
    art.append(f'<circle cx="854" cy="204" r="12" fill="{RED}" stroke="{PAPER}" stroke-width="2"/>')
    return plate(960, 322, "The Impossible Gallery", "Two lines of block lettering on cobalt, beside a tilted orbital mark.", BLUE, art)


def label(x, y, title, color, size):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="monospace" '
            f'font-size="{size}" font-weight="bold">{title}</text>')


def slip(animated):
    art = [
        label(28, 30, "01 / SLIP", PAPER, 22),
        f'<path d="M28 42H732M28 280H732" stroke="{PAPER}" opacity=".52"/>',
    ]
    for band in range(19):
        points = []
        for i in range(81):
            u = i / 80
            x = 36 + 688 * u
            y = 77 + band * 9 + 27 * sin(u * tau + band * .13) * sin(pi * u)
            points.append((x, y))
        art.append(trace(points, PAPER if band % 6 else RED, 1.3, 'opacity=".33"'))
    art.append(f'<path d="M42 167H718" fill="none" stroke="{PAPER}" stroke-dasharray="4 7" opacity=".65"/>')
    for i, ch in enumerate("SLIP"):
        x = 145 + i * 138
        amplitude = (18, -22, 26, -18)[i]
        lift = f'<animateTransform attributeName="transform" type="translate" values="0 0;0 {amplitude};0 0;0 {-amplitude};0 0" dur="8s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.25;.5;.75;1" keySplines=".42 0 .58 1;.42 0 .58 1;.42 0 .58 1;.42 0 .58 1"/>' if animated else ""
        art.extend([
            "<g>",
            lift,
            glyph(ch, x + 4, 93 + i * 7 + 6, 17, BLUE),
            glyph(ch, x, 93 + i * 7, 17, PAPER),
            "</g>",
        ])
    art.append(f'<rect x="684" y="55" width="19" height="19" fill="{RED}" stroke="{PAPER}" stroke-width="1.6"/>')
    return plate(760, 306, "Slip", "Four block letters drift above wave traces on near-black and return to their starting positions.", INK, art)


def fold():
    art = [
        label(22, 25, "02 / FOLD", INK, 19),
        f'<path d="M22 35H338M22 201H338" stroke="{INK}" opacity=".42"/>',
    ]
    for i in range(29):
        u = i / 28
        x = 25 + u * 310
        knot = 9 * sin(u * tau)
        art.append(trace([(x, 180), (x + 9 * cos(u * pi), 148), (x - 20 * sin(u * pi), 100 + knot),
                          (x + 16 * sin(u * pi), 67 - knot), (x, 48)],
                         RED if i % 7 == 0 else BLUE, 2 if i % 7 == 0 else 1.2))
    art.append(f'<path d="M25 180Q180 198 335 180M25 48Q180 29 335 48" fill="none" stroke="{INK}" opacity=".42"/>')
    return plate(360, 225, "Fold", "A cream field of ruled lines buckles along a diagonal crease.", PAPER, art)


def parallax():
    art = [
        label(24, 29, "03 / PARALLAX", PAPER, 22),
        f'<path d="M24 41H660M24 245H660M625 137h26m-13-13v26" stroke="{PAPER}" opacity=".48"/>',
    ]
    for i in range(15):
        points = []
        for j in range(81):
            a = j * tau / 80
            r = 1 + .13 * cos(3 * a + i * .19)
            x = 263 + i * 10.8 + r * (165 * cos(a) + 48 * sin(a))
            y = 151 - i * 1.45 + r * (52 * sin(a) - 27 * cos(a))
            points.append((x, y))
        art.append(trace(points, RED if i in (0, 7, 14) else PAPER, 2 if i in (0, 7, 14) else 1, 'opacity=".82"'))
    return plate(684, 267, "Parallax", "Fifteen offset orbits form a lens on a near-black ground.", INK, art)


def reading_note():
    art = [
        f'<path d="M24 35H244M24 88H244" stroke="{PAPER}" opacity=".55"/>',
        label(24, 25, "READING NOTE", PAPER, 16),
        label(24, 65, "CREASE / ORBIT / FIELD", PAPER, 16),
        f'<circle cx="236" cy="20" r="5" fill="{RED}" stroke="{PAPER}" stroke-width="1.5"/>',
    ]
    return plate(268, 104, "Reading note", "Follow the line from crease to orbit to field.", BLUE, art)


def residue():
    art = [
        label(28, 27, "04 / RESIDUE", PAPER, 21),
        f'<path d="M28 38H618M28 231H618" stroke="{PAPER}" opacity=".70"/>',
    ]
    for row in range(15):
        for col in range(44):
            x = 38 + col * 13 + 7 * sin(row * .46 + col * .18)
            ridge = 5.8 + 3.4 * sin(col * .175)
            y = 47 + row * 11 + 8 * cos(col * .22 + row * .42)
            density = max(0, 1 - abs(row - ridge) / 5.3)
            if density > .04:
                ink = INK if (col + row) % 5 == 0 else PAPER
                art.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{.8 + 2.5 * density:.2f}" fill="{ink}" opacity="{.48 + .51*density:.2f}"/>')
    return plate(646, 256, "Residue", "A displaced point field leaves a pale trace across vermilion.", RED, art)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "assets")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    assets = {
        "masthead.svg": masthead(),
        "slip.svg": slip(animated=True),
        "slip-static.svg": slip(animated=False),
        "fold.svg": fold(),
        "parallax.svg": parallax(),
        "reading-note.svg": reading_note(),
        "residue.svg": residue(),
    }
    for name, content in assets.items():
        (args.output / name).write_bytes(content.encode("utf-8"))


if __name__ == "__main__":
    main()
