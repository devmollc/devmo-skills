# Changelog guidelines (10–30s)

**Job:** recap a release so users skim what changed and click through to the notes.
**Success test:** the viewer remembers the version and the one or two changes that matter to them.
**Format:** version badge → change list → footer/CTA. This is a list, so it must read rather than dazzle.

## Structure
Runtime scales with the number of changes N: about 2s for the badge, about 1.5s per visible row, and about 3s for the footer.

| Beat | N=4 example | Rules |
|---|---|---|
| Version badge | 0–2s | Version chip plus date, and a "What's new" title. |
| Change list | 2–8s | Rows of `{tag, text}`, where the tag is Added / Improved / Fixed. Stagger rows in about 0.3s apart. Show ≤6 rows and fold the rest into "+M more". |
| Highlight (optional) | 8–13s | The single biggest change, shown in real UI for 3–5s. |
| Footer | last 3s | Link to the full notes, plus the version chip. |

## Script
- **Content comes from the repo.** Infer the version from `package.json` or the latest git tag, and the changes from `CHANGELOG.md` or merged PR titles. Rewrite each one into user language of ≤7 words ("Export to CSV", not "feat(export): add csv serializer").
- VO is optional. Music plus text works for a regular release. For a major release, add one VO line on the highlight, ≤25 words.

## Visuals
- Tag colors are semantic (Added green, Improved blue, Fixed amber). Keep them muted, and also print the tag word, so color is never the only signal.
- remocn fits: `staggered-fade-up` for rows, `spring-scale-in` for tags, `tracking-in` for the title, and a low-opacity `shader-dot-orbit` or solid background.
- Keep one transition style. Use a 12f `fade` between beats.

## Pitfalls
- Showing every commit. Cap the rows.
- Shrinking the type to fit more rows.
- Internal ticket numbers or scopes on screen.

## Pre-render checklist
- [ ] Version and date are correct and visible.
- [ ] ≤6 rows, each ≤7 words, in user language.
- [ ] Tags carry their word as well as their color.
- [ ] The footer links to the full notes and holds ≥2s.
