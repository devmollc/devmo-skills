# Logo bumper guidelines (3–6s)

**Job:** a brand sting to open or close other videos, or a series intro.
**Success test:** the brand is recognizable, and the final frame is a clean lockup an editor can trim on.
**Format:** wordmark builds → mark reveals → lockup holds. There are no internal transitions, because the bumper is atomic.

## Structure

| Beat | 4.5s example | Rules |
|---|---|---|
| Wordmark | 0–2s | The name assembles word by word or character by character. |
| Mark | 1.5–3.5s | The logo mark draws, scales or assembles, overlapping the wordmark's tail. |
| Hold | 3–4.5s | The complete lockup with no motion for ≥1s, so editors can trim cleanly. |

A series opener can add a tagline (≤5 words) under the lockup during the hold.

## Script
- **No VO.** A sound-logo sting or a single music hit lands with the mark. Generate it with ElevenLabs Music ("4-second logo sting, single warm synth hit at 1.5s, clean tail"), or use one GarageBand hit.

## Visuals
- Use the official logo files (SVG preferred) from the user or the brand site. Never redraw a logo.
- remocn fits: `logo-enter`, `outline-trace` to draw an SVG mark, `per-character-rise` or `tracking-in` for the wordmark. Keep it to one accent and the brand background.
- Make 16:9, 9:16 and 1:1 versions. The lockup must sit centred in each.

## Pitfalls
- Over-decoration: particles, glows, lens flares. This is where restraint matters most.
- Running longer than 6s.
- A last frame that is still moving.

## Pre-render checklist
- [ ] Official logo asset, correct colors.
- [ ] ≤6s, with ≥1s of motionless lockup at the end.
- [ ] Audio sting aligned to the mark reveal.
- [ ] Rendered in every aspect ratio it will be used in.
