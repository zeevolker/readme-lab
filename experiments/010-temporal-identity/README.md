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

The embedded SVG shows the latest published UTC slot. The [manual workflow](../../.github/workflows/exp-010-temporal-identity.yml) accepts an explicit timestamp or samples UTC on the runner when the timestamp is blank. Preview is the default. Publication requires the repository owner to enable it on the default branch. The workflow commits only when the SVG changes.

## Findings and limits

**Manual temporal publication verified.** Two preview runs reproduced the local SVG checksums. Three publication tests produced two artwork commits. Two timestamps in the same UTC slot yielded identical SVG bytes, so the second publication test left the branch unchanged. GitHub's README preview showed the new artwork after a cache delay. The timestamp within the image is small on mobile. [Manual workflow runs](https://github.com/zeevolker/readme-lab/actions/workflows/exp-010-temporal-identity.yml?query=event%3Aworkflow_dispatch)

**Scheduled publication remains unverified.** A bounded trial enabled the cron for the 14:52, 15:07, and 15:22 UTC slots on 30 November 2026. GitHub recorded no `schedule` runs during the observation window. The publication counter stayed at zero and Afterglow at 20:15 UTC remained the last published snapshot. The workflow returned to manual dispatch at the end of the trial. GitHub documents that scheduled events can be delayed or dropped. The cause of the absence of runs in this trial was unverified. [Schedule reference](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

This is time-dependent artwork. GitHub displays the last committed SVG as a snapshot. Refreshing the README does not recompute the phase.

[Back to README Lab](../../README.md)
