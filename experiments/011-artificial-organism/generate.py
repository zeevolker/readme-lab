"""Generate the independent SVG plates for Anatomy of an Artificial Organism."""

from argparse import ArgumentParser
from math import cos, sin, tau
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIGHT = ("#eeebe0", "#171d1a", "#9d3827", "#35695e")
DARK = ("#121e1b", "#dfeade", "#f2886b", "#83c8a9")
KEY_TIMES = "0;.25;.5;.75;1"


def svg(width, height, title, description, items):
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        f'<title id="title">{title}</title>',
        f'<desc id="desc">{description}</desc>',
        *items,
        "</svg>",
    ]
    return "\n".join(lines) + "\n"


def label(x, y, words, ink, size=18, weight=400):
    return (
        f'<text x="{x}" y="{y}" fill="{ink}" font-family="monospace" '
        f'font-size="{size}" font-weight="{weight}">{words}</text>'
    )


def contour(layer, phase, cx=425, cy=237, zoom=1):
    points = []
    for index in range(72):
        theta = index * tau / 72
        twist = theta + .18 * sin(2 * theta + phase) * layer
        radius = 1 + .22 * cos(3 * theta - phase) + .11 * sin(2 * theta + phase) + .07 * cos(5 * theta)
        u = layer * radius * cos(twist)
        v = layer * radius * sin(twist)
        x = cx + zoom * (244 * u + 45 * v + 36 * (1 - layer))
        y = cy + zoom * (126 * v - 58 * u - 27 * (1 - layer))
        points.append(f"{x:.1f},{y:.1f}")
    return "M" + " L".join(points) + " Z"


def morphology(colors, exposure, animated=True):
    paper, ink, oxide, teal = colors
    marks = [
        f'<rect width="960" height="460" fill="{paper}"/>',
        f'<path d="M42 69H918M42 412H918M48 225h13m-6.5-6.5v13M899 225h13m-6.5-6.5v13" stroke="{ink}" opacity=".48" fill="none"/>',
        label(42, 51, "Morphology", ink, 27, 700),
        label(42, 439, exposure, ink, 19),
        f'<path d="M682 344h206M790 350v-12m28 12v-12m28 12v-12m28 12v-12" stroke="{teal}" fill="none" opacity=".58"/>',
    ]
    for ring in range(11):
        layer = 1 - ring * .077
        paths = [contour(layer, frame) for frame in (0, .76, 1.55, .62, 0)]
        color = oxide if ring in (0, 7) else ink if ring % 2 == 0 else teal
        width = 3.2 if ring == 0 else 1.75 if ring % 2 == 0 else 1.15
        opening = f'<path d="{paths[0]}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round">'
        if animated:
            frames = ";".join(paths)
            easing = ";".join([".42 0 .58 1"] * 4)
            motion = (
                f'<animate attributeName="d" dur="10s" repeatCount="indefinite" calcMode="spline" '
                f'keyTimes="{KEY_TIMES}" keySplines="{easing}" values="{frames}"/>'
            )
            marks.append(f"{opening}{motion}</path>")
        else:
            marks.append(f"{opening}</path>")
    for x, y, radius in ((751, 172, 4), (782, 155, 3), (819, 181, 2), (771, 205, 2), (857, 153, 1.5)):
        marks.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{oxide}"/>')
    return svg(960, 460, "Organic morphology", "Nested contours fold around a central chamber in a schematic exposure.", marks)


def membrane():
    paper, ink, oxide, teal = LIGHT
    marks = [
        f'<rect width="480" height="280" fill="{paper}"/>',
        f'<path d="M28 55H452M28 241H452M244 73V225M58 153H424" stroke="{teal}" opacity=".32" fill="none"/>',
        label(28, 39, "Membrane section", ink, 25, 700),
        label(28, 267, "Radial cut", ink),
    ]
    for layer in (1, .85, .66, .37, .22):
        color = oxide if layer in (1, .37) else ink
        marks.append(f'<path d="{contour(layer, .35, 245, 153, .53)}" stroke="{color}" stroke-width="2" fill="none"/>')
    return svg(480, 280, "Membrane section", "A radial cut divides the outer membrane from the central chamber.", marks)


def chamber():
    paper, ink, oxide, teal = DARK
    marks = [
        f'<rect width="280" height="280" fill="{paper}"/>',
        f'<path d="M22 55H258M22 241H258" stroke="{teal}" opacity=".60" fill="none"/>',
        label(22, 39, "Chamber", ink, 25, 700),
        label(22, 267, "Interior", ink),
    ]
    for index in range(48):
        angle = index * tau / 48
        for layer in (34, 63):
            radius = layer + 10 * cos(3 * angle)
            x, y = 140 + radius * cos(angle), 148 + radius * sin(angle)
            color = oxide if index % 4 == 0 else teal
            marks.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.8 if layer == 34 else 1.7}" fill="{color}"/>')
    return svg(280, 280, "Chamber", "Two rings of sampled points outline a central chamber.", marks)


def behavior():
    paper, ink, oxide, teal = LIGHT
    marks = [
        f'<rect width="720" height="206" fill="{paper}"/>',
        f'<path d="M28 53H692M28 176H692" stroke="{teal}" opacity=".5" fill="none"/>',
        label(28, 36, "One cycle", ink, 26, 700),
    ]
    for i, (stage, phase) in enumerate((("Rest", 0), ("Fold", .76), ("Crest", 1.55), ("Return", .62))):
        x = 113 + 160 * i
        marks.append(f'<path d="{contour(1, phase, x, 111, .213)}" stroke="{oxide}" stroke-width="2.1" fill="none"/>')
        marks.append(f'<path d="{contour(.60, phase, x, 111, .213)}" stroke="{ink}" stroke-width="1.3" fill="none"/>')
        marks.append(label(x - 35, 163, stage, ink, 20))
    return svg(720, 206, "One cycle", "Four frames of the deformation from rest through fold and crest to return.", marks)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "assets")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    plates = {
        "morphology-light.svg": morphology(LIGHT, "Transmitted light"),
        "morphology-dark.svg": morphology(DARK, "Reflected light"),
        "morphology-static.svg": morphology(LIGHT, "Transmitted light", animated=False),
        "membrane.svg": membrane(),
        "chamber.svg": chamber(),
        "cycle.svg": behavior(),
    }
    for name, content in plates.items():
        (args.output / name).write_bytes(content.encode("utf-8"))


if __name__ == "__main__":
    main()
