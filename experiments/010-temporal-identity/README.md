# EXP-010 — Temporal Identity

Can time shape the visual identity of a GitHub README through GitHub Actions?

![Temporal Identity artwork from the last published UTC slot](artwork.svg)

## Four phases

| Phase | UTC interval | Form |
| --- | --- | --- |
| Nocturnal | 00:00–06:00 | Tilted orbits with moving satellites |
| First Light | 06:00–12:00 | Rising contours beneath an ascending disc |
| Solar State | 12:00–18:00 | A radial array around a bright core |
| Afterglow | 18:00–24:00 | A drifting field of fading points |

The start of each interval belongs to the new phase. Within a phase, geometry changes every 15 minutes. The cycle repeats every UTC day.

## Method

The [generator](generate.py) uses Python's standard library to convert an explicit timestamp to UTC, select its slot, and write a static SVG. Equivalent offsets and timestamps in the same UTC slot produce identical bytes. The phase and slot are written into the artwork, which makes a separate timestamp file unnecessary.

```sh
python generate.py 2026-11-30T06:30:00Z --output first-light.svg
```

The included SVG was generated for `2026-11-30T06:30:00Z`. The [manual workflow](../../.github/workflows/exp-010-temporal-identity.yml) accepts an explicit timestamp or samples UTC on the runner when the timestamp is blank. Preview is the default. Publication requires the repository owner to enable it on the default branch. The workflow commits only when the SVG changes.

## Findings and limits

Local checks cover all 96 daily slots, including the four transitions, equivalent timezone offsets, SVG parsing, and repeatability. GitHub execution and rendering are still unverified for this specimen.

This is time-dependent artwork. GitHub displays the last committed SVG as a snapshot, so refreshing the README does not run the generator or recompute the phase.

A future schedule could sample the runner clock at 00:07, 06:07, 12:07, and 18:07 UTC (`7 0,6,12,18 * * *`) to publish a snapshot near each phase boundary. A schedule would need a separate publication decision and a policy for delayed runs. GitHub can delay scheduled execution, so the artwork would reflect the slot sampled when generation actually runs. [GitHub scheduling reference](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

[Back to README Lab](../../README.md)
