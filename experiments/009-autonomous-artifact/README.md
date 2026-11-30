# EXP-009 — Autonomous Artifact

Can a GitHub README show a computational work that keeps its state and changes through GitHub Actions?

![Cellular field rendered from the current generation](artwork.svg)

## Rules

The field follows Conway's Game of Life (`B3/S23`) on a 72 × 42 grid. Cells have eight neighbors, and the edges wrap. A dead cell is born with three live neighbors. A live cell survives with two or three. Generation zero comes from seed `4909`. The artwork colors live cells by their current neighbor count.

## State and method

The [generator](generate.py) reads [the current state](state.json), computes one generation, and writes the new state and static SVG. The state records the generation, live cells, births, deaths, and survivors. It marks an empty population as extinct and a nonempty pattern with no births or deaths as stable. Both states continue to advance the generation counter. A longer cycle can still appear as change.

Run `python generate.py` from this directory to advance one step. In a copy with no state file, `python generate.py --initialize` recreates generation zero. The generator uses the Python standard library.

## Manual workflow

The [workflow](../../.github/workflows/exp-009-autonomous-artifact.yml) is available for manual dispatch once it is on the default branch. With publication off, it advances a temporary copy and reports the population counts. With publication explicitly enabled, the repository owner can dispatch from the default branch to commit the state and artwork together. Only the publish job receives repository write permission.

## Limits

The automaton updates when run, and the README displays the last committed SVG. The GitHub workflow has yet to be tested. An empty or stable field can keep the same cell pattern across generations, and longer cycles are possible. The design is a mathematical simulation.

[Back to README Lab](../../README.md)
