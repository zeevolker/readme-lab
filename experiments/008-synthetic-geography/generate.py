"""Rebuild the synthetic archipelago and its matching Markdown map."""

import json
from math import cos, radians, sin, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
ORIGIN = (-123.393333, -48.876667)
KM_PER_LAT = 111.32
KM_PER_LON = KM_PER_LAT * cos(radians(ORIGIN[1]))
SEED = 38204
ISLANDS = (
    ("Vela", -34, 6, 10, 6, 0.35),
    ("Aster", -17, 23, 7, 5, -0.1),
    ("Lumen", -1, 12, 12, 8, 0.6),
    ("Tern", 24, 15, 10, 5.5, -0.55),
    ("Sable", 36, -4, 7, 4.5, 0.4),
)
WAYPOINTS = (
    (-50, -14), (-36, -6), (-21, -10), (-7, -4),
    (8, -9), (22, -6), (32, -16), (49, -12),
)
STATIONS = ((1, "West approach"), (3, "Central passage"), (6, "South reach"))
SAMPLES = 6


def position(x, y):
    return [round(ORIGIN[0] + x / KM_PER_LON, 6), round(ORIGIN[1] + y / KM_PER_LAT, 6)]


def feature(identifier, name, geometry_type, coords, description, **style):
    return {
        "type": "Feature",
        "id": identifier,
        "properties": {
            "title": name,
            "description": description,
            "synthetic": True,
            **style,
        },
        "geometry": {"type": geometry_type, "coordinates": coords},
    }


def coastline(x, y, width, height, angle, rng):
    phases = [rng.random() * tau for _ in range(3)]
    c, s = cos(angle), sin(angle)
    ring = []
    for i in range(40):
        t = tau * i / 40
        ripple = 1 + sum(a * cos(k * t + phase) for k, a, phase in zip(
            (3, 5, 8), (0.13, 0.07, 0.035), phases,
        ))
        u, v = width * ripple * cos(t), height * ripple * sin(t)
        ring.append(position(x + c * u - s * v, y + s * u + c * v))
    return ring + [ring[0]]


def segment(a, b, c, d, t):
    """Sample a Catmull–Rom segment from b to c."""
    return tuple(
        0.5 * (
            2 * q + (-p + r) * t + (2 * p - 5 * q + 4 * r - s) * t**2
            + (-p + 3 * q - 3 * r + s) * t**3
        )
        for p, q, r, s in zip(a, b, c, d)
    )


def route():
    points = (WAYPOINTS[0], *WAYPOINTS, WAYPOINTS[-1])
    coords = [
        position(*segment(*points[i:i + 4], step / SAMPLES))
        for i in range(len(WAYPOINTS) - 1)
        for step in range(SAMPLES)
    ]
    return coords + [position(*WAYPOINTS[-1])]


def generate():
    rng = Random(SEED)
    features = [
        feature(name.lower(), name, "Polygon", [coastline(x, y, a, b, angle, rng)],
                "Fictional island with a seeded coastline.",
                fill="#1aa891", stroke="#13776c", **{"fill-opacity": 0.40, "stroke-width": 2})
        for name, x, y, a, b, angle in ISLANDS
    ]
    features.append(feature("transect", "Southern transect", "LineString", route(),
                            "Fictional exploration route passing south of the islands.",
                            stroke="#bf6429", **{"stroke-width": 3, "stroke-opacity": 0.85}))
    features.extend(
        feature(f"station-{i}", name, "Point", position(*WAYPOINTS[index]),
                f"Fictional offshore observation station {i}.",
                **{"marker-color": "#7c3db5", "marker-size": "medium"})
        for i, (index, name) in enumerate(STATIONS, start=1)
    )
    return {"type": "FeatureCollection", "features": features}


def main():
    readme = ROOT / "README.md"
    before, opening, rest = readme.read_text(encoding="utf-8").partition("```geojson\n")
    _, closing, after = rest.partition("```\n")
    if not opening or not closing or "```geojson\n" in after:
        raise ValueError("README must contain one fenced GeoJSON block")
    data = json.dumps(generate(), indent=2, allow_nan=False) + "\n"
    (ROOT / "archipelago.geojson").write_bytes(data.encode("utf-8"))
    readme.write_bytes((before + opening + data + closing + after).encode("utf-8"))


if __name__ == "__main__":
    main()
