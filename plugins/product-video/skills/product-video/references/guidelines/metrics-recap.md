# Metrics recap guidelines (20–35s)

Covers year-in-review, milestone ("1M users"), and quarterly-recap videos.

**Job:** make a period's progress feel momentous, with the numbers doing the talking.
**Success test:** the viewer remembers the headline number and the period.
**Format:** intro → one stat per beat, accelerating → recap wall + CTA.

## Structure
Runtime is about 3s for the intro, plus about 3.5–4s per stat, plus about 3s for the wall. Cap it at 8 stats. Above that, make two videos.

| Beat | N=4 example | Rules |
|---|---|---|
| Intro | 0–3s | The period ("2026") plus "Year in review". |
| Stat × N | 3–18s | One number fills the frame, counts up over about 1.5s, then its label lands. Alternate left and right alignment. Save the biggest stat for last. |
| Recap wall | 18–22s | All the stats in a grid, with the headline stat accented, plus the CTA or a thank-you. |

## Script
- **Every number needs a source,** recorded in `storyboard.json` next to it. Round down.
- Labels are ≤5 words and say what the number means ("teams onboarded"), not the metric name ("MAU").
- VO is optional, at about 2.3 w/s. If used, say the number, then the meaning. Don't read the label verbatim.

## Visuals
- remocn fits: `rolling-number` or `number-wheel`, `kinetic-center-build` for the year, `animated-line-chart` for one trend, `staggered-fade-up` for the wall, and `confetti` once on the final stat only.
- Speed up the rhythm: shorten each stat beat slightly as you go. Transitions: `fade` between stats, and `push-through` into the wall.

## Pitfalls
- Vanity metrics with no meaning to the viewer.
- Charts with axes nobody can read at video size.
- Confetti on every beat.

## Pre-render checklist
- [ ] Every number is sourced and rounded down.
- [ ] Each label is ≤5 words in viewer language.
- [ ] The biggest stat comes last, with the accent.
- [ ] ≤8 stats.
