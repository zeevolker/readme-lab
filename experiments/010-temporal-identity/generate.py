"""Render one UTC time slot as a static SVG using the Python standard library."""

import argparse
from datetime import datetime, timezone
from math import cos, pi, sin
from pathlib import Path
import re


def utc_slot(value):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}(?::[0-9]{2}(?:\.[0-9]{1,6})?)?(?:Z|[+-](?:[01][0-9]|2[0-3]):[0-5][0-9])", value):
        raise argparse.ArgumentTypeError("use an ISO 8601 timestamp with Z or an explicit offset")
    try:
        utc = datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)
    except (ValueError, OverflowError) as error:
        raise argparse.ArgumentTypeError("timestamp is outside the supported range") from error
    return utc.hour * 4 + utc.minute // 15


def trace(points, color, opacity=1, width=1):
    coordinates = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return (
        f'<polyline points="{coordinates}" fill="none" stroke="{color}" '
        f'stroke-opacity="{opacity:.2f}" stroke-width="{width}"/>'
    )


def nocturnal(t, ink, accent):
    marks = []
    for index in range(12):
        angle = (index - 5.5) * 0.042 + (t - 0.5) * 0.44
        points = []
        for step in range(101):
            a = step * 2 * pi / 100
            x = (315 - index * 11) * cos(a)
            y = (57 + index * 4) * sin(a)
            points.append((480 + x * cos(angle) - y * sin(angle), 229 + x * sin(angle) + y * cos(angle)))
        marks.append(trace(points, accent if index % 4 == 0 else ink, 0.80 if index % 4 == 0 else 0.36))
        x, y = points[(index * 13 + int(t * 80)) % 100]
        marks.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{2 + index % 3}" fill="{accent}"/>')
    return marks


def first_light(t, ink, accent):
    marks = []
    for layer in range(15):
        points = []
        for x in range(64, 897, 8):
            u = (x - 64) / 832
            crest = sin(pi * u) ** 2
            height = (128 + 12 * sin(u * 12 + layer * 0.23 + t * 2)) * crest
            y = 315 + layer * 4.1 - height * (1 - layer * 0.045) - 28 * t * crest
            points.append((x, y))
        marks.append(trace(points, accent if layer % 5 == 0 else ink, 0.92 - layer * 0.035, 2 if layer == 0 else 1.25))
    marks.append(f'<circle cx="{480 + 170 * (t - 0.5):.2f}" cy="{179 - 55 * t:.2f}" r="20" fill="{accent}"/>')
    return marks


def solar_state(t, ink, accent):
    marks = [f'<circle cx="480" cy="228" r="58" fill="none" stroke="{ink}" stroke-width="2"/>']
    for index in range(72):
        angle = index * 2 * pi / 72 + t * pi / 3
        inner = 75 + 9 * sin(angle * 6)
        length = 32 + 40 * (0.5 + 0.5 * cos(angle * 4)) ** 2
        radial = [(480 + r * cos(angle), 228 + r * sin(angle)) for r in (inner, inner + length)]
        marks.append(trace(radial, accent if index % 3 == 0 else ink, 0.86, 3 if index % 3 == 0 else 1.4))
    marks.append(f'<circle cx="480" cy="228" r="{30 + 14 * t:.2f}" fill="{accent}"/>')
    return marks


def afterglow(t, ink, accent):
    marks = []
    for row in range(13):
        for column in range(35):
            shift = column + (row % 2) * 0.5
            u = shift / 35
            x = 66 + shift * 24
            y = 108 + row * 15 + 75 * u + 15 * sin(u * 8 + t * 4)
            envelope = max(0, 1 - abs(row - 4 - 4 * u) / 6)
            radius = (0.75 + 4.6 * envelope) * (0.93 - 0.51 * u + 0.1 * cos(column + t * 4))
            pigment = accent if (column + 2 * row) % 7 < 2 else ink
            marks.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius:.2f}" fill="{pigment}" opacity="{0.35 + envelope * 0.63:.2f}"/>')
    return marks


PHASES = (
    ("Nocturnal", "Interlaced orbital traces", "#111829", "#E4E7F8", "#A9B5FF", nocturnal),
    ("First Light", "Rising contours and a low disc", "#F8E9D5", "#713326", "#B84230", first_light),
    ("Solar State", "A radial array around a bright core", "#F6F1D7", "#423817", "#A64B14", solar_state),
    ("Afterglow", "A drifting field of fading points", "#2A1423", "#FCE8DF", "#FF9270", afterglow),
)


def render(slot):
    phase, progress = divmod(slot, 24)
    name, description, background, ink, accent, draw = PHASES[phase]
    hour, quarter = divmod(slot, 4)
    label = f"{hour:02d}:{quarter * 15:02d} UTC"
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 440" width="960" height="440" role="img" aria-labelledby="title description">',
        f'  <title id="title">{name} · {label}</title>',
        f'  <desc id="description">{description}. Phase {phase + 1} of 4 in a repeating UTC day.</desc>',
        f'  <rect width="960" height="440" fill="{background}"/>',
        f'  <path d="M64 68H896M64 388H896" fill="none" stroke="{ink}" stroke-opacity=".44"/>',
        f'  <g fill="{ink}" font-family="monospace">',
        f'    <text x="64" y="51" font-size="28" font-weight="bold">{name}</text>',
        f'    <text x="896" y="48" font-size="16" text-anchor="end">{label}</text>',
        '    <text x="896" y="416" font-size="14" text-anchor="end">EXP-010 / TEMPORAL IDENTITY</text>',
        '  </g>',
        '  <g>',
        *("    " + mark for mark in draw(progress / 23, ink, accent)),
        '  </g>',
    ]
    for index in range(4):
        color, opacity = (accent, 1) if index == phase else (ink, 0.26)
        lines.append(f'  <rect x="{64 + index * 22}" y="405" width="16" height="5" fill="{color}" opacity="{opacity}"/>')
    return "\n".join([*lines, "</svg>", ""])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timestamp", type=utc_slot, help="ISO 8601 instant with an explicit UTC offset")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("artwork.svg"))
    args = parser.parse_args()
    output = render(args.timestamp).encode("utf-8")
    if not args.output.exists() or args.output.read_bytes() != output:
        args.output.write_bytes(output)
    print(f"{PHASES[args.timestamp // 24][0]} · {args.timestamp // 4:02d}:{args.timestamp % 4 * 15:02d} UTC")


if __name__ == "__main__":
    main()
