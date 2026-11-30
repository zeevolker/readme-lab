"""Generate both Morphogenesis assets using only the Python standard library."""
from math import cos, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 660, 400
CONTOURS, SEGMENTS = 13, 24
SECONDS = 12
ANGLES = [2 * pi * i / SEGMENTS for i in range(SEGMENTS)]
START_COLOR, END_COLOR = (255, 167, 125), (158, 175, 255)


def radius_at(state, angle, depth):
    if state == 0:
        return 1.0
    if state == 1:
        theta = angle - .34
        return (abs(cos(theta)) ** 5 + abs(sin(theta)) ** 5) ** (-1 / 5)
    if state == 2:
        theta = angle + .21 * depth
        return 1 + .20 * cos(3 * theta - .7) + .065 * sin(2 * theta + .4)
    theta = angle - .17 * depth
    return .98 + .13 * cos(5 * theta + .6) + .06 * sin(2 * theta - .3)


def outline(state, depth):
    radius = 21 + 125 * depth
    points = []
    for angle in ANGLES:
        r = radius * radius_at(state, angle, depth)
        points.append((WIDTH / 2 + 1.17 * r * cos(angle), HEIGHT / 2 + r * sin(angle)))

    def pair(point):
        return " ".join(f"{value:.1f}".removesuffix(".0") for value in point)

    # Closed Catmull–Rom through the same angular samples at every keyframe.
    commands = ["M", pair(points[0]), "C"]
    for i, start in enumerate(points):
        previous, end, following = (points[(i + step) % SEGMENTS] for step in (-1, 1, 2))
        c1 = [s + (e - p) / 6 for s, e, p in zip(start, end, previous)]
        c2 = [e - (f - s) / 6 for s, e, f in zip(start, end, following)]
        commands.extend((pair(c1), pair(c2), pair(end)))
    return " ".join(commands) + " Z"


def svg(animated):
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-labelledby="title description">',
        '  <title id="title">Morphogenesis</title>',
        '  <desc id="description">Concentric contours morph between an ellipse, a rounded square and two lobed forms.</desc>' if animated
        else '  <desc id="description">Concentric contours form an organic three-lobed figure.</desc>',
        f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="#13141F"/>',
        '  <g fill="none" stroke-width="1.15">',
    ]
    for index in range(CONTOURS):
        depth = index / (CONTOURS - 1)
        color = "#" + "".join(f"{round(a + (b - a) * depth):02x}" for a, b in zip(START_COLOR, END_COLOR))
        frames = [outline(state, depth) for state in range(4)]
        assert all(len(frame.split()) == 5 + 6 * SEGMENTS for frame in frames)
        if animated:
            values = ";".join([*frames, frames[0]])
            spline = ".42 0 .58 1"
            lines.extend((
                f'    <path stroke="{color}" d="{frames[0]}">',
                f'      <animate attributeName="d" values="{values}" dur="{SECONDS}s" repeatCount="indefinite"',
                f'        calcMode="spline" keyTimes="0;.25;.5;.75;1" keySplines="{";".join([spline] * 4)}"/>',
                '    </path>',
            ))
        else:
            lines.append(f'    <path stroke="{color}" d="{frames[2]}"/>')
    return "\n".join([*lines, '  </g>', '</svg>', ''])


def main():
    for filename, animated in (("morphogenesis.svg", True), ("static.svg", False)):
        (ROOT / filename).write_text(svg(animated), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
