"""Advance a deterministic finite Conway field by one generation."""

import argparse
from collections import Counter
import json
from pathlib import Path
from random import Random
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
WIDTH, HEIGHT = 72, 42
RULE, BOUNDARY, SEED = "B3/S23", "toroidal", 4909
CONFIG = {"width": WIDTH, "height": HEIGHT, "rule": RULE, "boundary": BOUNDARY, "seed": SEED}
OFFSETS = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]


def initial_cells():
    rng = Random(SEED)
    lobes = ((22, 21, 17, 12), (35, 17, 14, 10), (48, 21, 18, 13), (57, 25, 11, 9))
    return {
        (x, y)
        for y in range(HEIGHT)
        for x in range(WIDTH)
        if any(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1 for cx, cy, rx, ry in lobes)
        and rng.random() < 0.29
    }


def neighbors(cells):
    return Counter(
        ((x + dx) % WIDTH, (y + dy) % HEIGHT)
        for x, y in cells
        for dx, dy in OFFSETS
    )


def next_cells(previous):
    return {cell for cell, n in neighbors(previous).items() if n == 3 or (n == 2 and cell in previous)}


def make_state(generation, previous, current):
    born = len(current - previous)
    died = len(previous - current)
    status = "extinct" if not current else "stable" if born == died == 0 else "changing"
    return {
        "generation": generation,
        **CONFIG,
        "population": {"live": len(current), "born": born, "died": died, "survived": len(previous & current)},
        "status": status,
        "cells": sorted(current, key=lambda cell: (cell[1], cell[0])),
    }


def load_state(path):
    with path.open(encoding="utf-8") as source:
        state = json.load(source)
    if any(state.get(key) != value for key, value in CONFIG.items()):
        raise ValueError("State uses a different automaton configuration")
    generation = state.get("generation")
    if type(generation) is not int or generation < 0:
        raise ValueError("State generation must be a nonnegative integer")
    cells = set()
    for cell in state["cells"]:
        if (not isinstance(cell, list) or len(cell) != 2 or any(type(value) is not int for value in cell)
                or not (0 <= cell[0] < WIDTH and 0 <= cell[1] < HEIGHT)):
            raise ValueError(f"Invalid cell coordinate: {cell!r}")
        cells.add(tuple(cell))
    if len(cells) != len(state["cells"]):
        raise ValueError("State contains duplicate cells")
    return generation, cells


def artwork(state):
    p = state["population"]
    heading = f'Generation {state["generation"]:04d}'
    cells = state["cells"]
    counts = neighbors(cells)
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 796 516" width="796" height="516" role="img" aria-labelledby="title description">',
        f'  <title id="title">Autonomous Artifact — {heading}</title>',
        f'  <desc id="description">A {WIDTH} by {HEIGHT} cellular field. {p["live"]} active cells. State: {state["status"]}.</desc>',
        '  <defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse">'
        '<path d="M10 0H0v10" fill="none" stroke="#27384B" stroke-width=".6"/></pattern></defs>',
        '  <rect width="796" height="516" fill="#111926"/>',
        f'  <text x="38" y="42" fill="#EDF4EC" font-family="monospace" font-size="20">{heading}</text>',
        f'  <text x="758" y="42" text-anchor="end" fill="#AFC6D0" font-family="monospace" font-size="12">'
        f'LIVE {p["live"]}  ·  BORN {p["born"]}  ·  DIED {p["died"]}</text>',
        '  <g transform="translate(38 66)">',
        '    <rect width="720" height="420" fill="url(#grid)" stroke="#3A5066"/>',
    ]
    for x, y in cells:
        n = counts[x, y]
        fill = "#9EE6CB" if n < 2 else "#E4F4D5" if n < 4 else "#9B91E2"
        lines.append(f'    <rect x="{x * 10 + 1}" y="{y * 10 + 1}" width="8" height="8" rx="1" fill="{fill}"/>')
    lines.extend(("  </g>", "</svg>"))
    return "\n".join(lines) + "\n"


def replace_text(path, content):
    with NamedTemporaryFile(dir=path.parent, prefix=path.name, suffix=".tmp", delete=False) as output:
        temporary = Path(output.name)
        try:
            output.write(content.encode("utf-8"))
            output.close()
            temporary.replace(path)
        finally:
            output.close()
            temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--initialize", action="store_true", help="create generation zero in an empty directory")
    options = parser.parse_args()
    state_path = ROOT / "state.json"
    lock = ROOT / ".generation.lock"
    try:
        lock.touch(exist_ok=False)
    except FileExistsError as error:
        raise SystemExit("A generation lock already exists. Check for an active writer before clearing it.") from error
    try:
        if options.initialize:
            if state_path.exists():
                parser.error("state.json already exists")
            state = make_state(0, set(), initial_cells())
        else:
            generation, previous = load_state(state_path)
            state = make_state(generation + 1, previous, next_cells(previous))

        # State is the commit point. A failed state write can replay the same generation.
        replace_text(ROOT / "artwork.svg", artwork(state))
        replace_text(state_path, json.dumps(state, indent=2) + "\n")
        population = state["population"]
        print(f'Generation {state["generation"]}: {state["status"]} | ' +
              ", ".join(f"{key}={value}" for key, value in population.items()))
    finally:
        lock.unlink()


if __name__ == "__main__":
    main()
