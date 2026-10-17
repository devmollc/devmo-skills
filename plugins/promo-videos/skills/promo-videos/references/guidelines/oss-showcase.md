# OSS showcase guidelines (15–35s)

**Job:** make a developer want to star, install, or contribute to an open-source repo.
**Success test:** the viewer knows the repo name, what it does, and how to install it.
**Format:** repo title → traction → (community) → install → CTA. The traction numbers are the spine.

## Structure

| Beat | 25s example | Rules |
|---|---|---|
| Repo title | 0–3s | `owner/repo`, large, plus a one-line tagline of what it does. |
| What it does | 3–10s | One real usage example: a code snippet or the output. Skip it only for very well-known repos. |
| Traction | 10–15s | Stars, then forks, downloads or contributors, counting up. Use real numbers from the GitHub API, fetched at storyboard time. |
| Community (optional) | 15–19s | A contributor avatar wall or "N contributors". |
| Install | 19–23s | The install command, typed. |
| CTA | 23–25s | "Star it on GitHub" plus the repo URL. |

For a longer story, use a Q&A cadence instead of a feature list: "Open source?" "Yes." / "Self-hostable?" "Yes."

## Script
- Fetch the numbers (`gh api repos/<owner>/<repo>`) and put them and the fetch date in `storyboard.json`. Round down ("12k+"), never up.
- VO is optional. If used, ≤60 words.

## Visuals
- remocn fits: `github-stars`, `rolling-number` for counts, `terminal-simulator` for install, `glass-code-block` for the usage snippet, `per-character-rise` for the repo name. Transitions: `zoom-blur` or `whip-pan` between peers, and `push-through` into install.
- Avatars: use public GitHub avatars as local files in `public/`, downloaded at capture time. No network fetch at render.

## Pitfalls
- Stale or inflated numbers.
- Leading with the star count before saying what the repo does.
- An install command that doesn't match the README.

## Pre-render checklist
- [ ] The numbers are real, rounded down, and their fetch date is recorded.
- [ ] "What it does" is clear within 10s.
- [ ] The install command matches the README.
- [ ] The repo URL is on the final card.
