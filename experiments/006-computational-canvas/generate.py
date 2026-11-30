"""Rebuild the standalone STL and its Markdown embed using the standard library."""

from math import cos, hypot, sin, tau
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RINGS, SIDES = 64, 8
MAJOR_RADIUS, MINOR_RADIUS, TUBE_RADIUS = 2.8, 1.05, 0.28
FENCE = "```stl\n"


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(vector, factor):
    return tuple(value * factor for value in vector)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    ax, ay, az = a
    bx, by, bz = b
    return ay * bz - az * by, az * bx - ax * bz, ax * by - ay * bx


def unit(vector):
    return scale(vector, 1 / hypot(*vector))


def number(value):
    value = round(value, 6)
    return f"{value:.6f}".rstrip("0").rstrip(".") if value else "0"


def make_ring(t):
    """Sample a tube in the plane normal to the (2, 3) knot's tangent."""
    c, s = cos(2 * t), sin(2 * t)
    minor_cos, minor_sin = cos(3 * t), sin(3 * t)
    r = MAJOR_RADIUS + MINOR_RADIUS * minor_cos
    dr = -3 * MINOR_RADIUS * minor_sin
    center = (r * c, r * s, MINOR_RADIUS * minor_sin)
    tangent = unit((dr * c - 2 * r * s, dr * s + 2 * r * c, 3 * MINOR_RADIUS * minor_cos))
    radial = (c, s, 0)
    normal = unit(subtract(radial, scale(tangent, dot(radial, tangent))))
    binormal = cross(tangent, normal)
    ring = []
    for j in range(SIDES):
        angle = tau * j / SIDES
        radial_offset = add(scale(normal, cos(angle)), scale(binormal, sin(angle)))
        point = add(center, scale(radial_offset, TUBE_RADIUS))
        ring.append(tuple(round(value, 6) for value in point))
    return ring


def append_facet(lines, a, b, c):
    normal = unit(cross(subtract(b, a), subtract(c, a)))
    lines.extend(("  facet normal " + " ".join(map(number, normal)), "    outer loop"))
    for vertex in (a, b, c):
        lines.append("      vertex " + " ".join(map(number, vertex)))
    lines.extend(("    endloop", "  endfacet"))


def generate_stl():
    rings = [make_ring(tau * i / RINGS) for i in range(RINGS)]
    lines = ["solid torus_knot_2_3"]
    for i, current in enumerate(rings):
        following = rings[(i + 1) % RINGS]
        for j in range(SIDES):
            k = (j + 1) % SIDES
            a, b, c, d = current[j], current[k], following[k], following[j]
            append_facet(lines, a, b, c)
            append_facet(lines, a, c, d)
    lines.append("endsolid torus_knot_2_3")
    return "\n".join(lines) + "\n"


def main():
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    intro, fence, body = content.partition(FENCE)
    _, close, outro = body.partition("```\n")
    if not fence or not close or FENCE in outro:
        raise ValueError("README must contain one fenced STL block")
    stl = generate_stl()
    (ROOT / "torus-knot.stl").write_bytes(stl.encode("ascii"))
    readme.write_bytes((intro + fence + stl + close + outro).encode("utf-8"))


if __name__ == "__main__":
    main()
