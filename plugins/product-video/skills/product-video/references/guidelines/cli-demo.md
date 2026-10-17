# CLI / dev-tool demo guidelines (18–45s)

**Job:** show a developer that one real command gets them a real result.
**Success test:** the viewer could type the command themselves, and believes the output.
**Format:** hook → terminal run → result → sign-off. The standard cut adds an agent or chat beat before the run and a value line after it.

## Structure

| Beat | Short 18s | Standard 45s | Rules |
|---|---|---|---|
| Hook | 0–3s | 0–4s | The value line, word by word, with one accent word. |
| Agent / chat (standard only) | — | 4–12s | The prompt or task that leads to the command. Use `claude-code` or `agent-run` only if that's genuinely the workflow. |
| Terminal run | 3–12s | 12–30s | The command types character by character, then output appears as instant line steps about 0.2s apart, ending on a highlighted `✓` line. |
| Result | 12–16s | 30–40s | The artifact or one metric: files changed, time taken, or the app running. |
| Sign-off | 16–18s | 40–45s | Logo plus the install command or URL. |

## Script
- **The command must be real and copy-pasteable.** Take it from the README. Never invent flags.
- Output must be plausible and trimmed: real output, cut to ≤12 lines. Mark deliberate trims with `…`.
- VO about 2.5 w/s, optional for the short cut. Name the command once, aloud.

## Visuals
- **Terminal scroll is instant.** Use step-function line appearance. Never ease or spring a scroll.
- Use a monospace font ≥28px at 1080p, a dark theme, and no prompt clutter (short `~/acme $`).
- remocn fits: `terminal-simulator` (typing and output), `keystroke` for shortcuts, `glass-code-block` for config files, `terminal-cursor-zoom` for a single command. Transitions: `caret-wipe` or `glitch-cut` for tech, `push-through` into the result.
- Highlight the one output line that matters on the VO `emphasis` word.

## Pitfalls
- Typing so slowly that the run beat drags. About 15–20 chars/s reads as human.
- A wall of scrolling logs nobody can read.
- A success state with no visible artifact.

## Pre-render checklist
- [ ] The command matches the README exactly.
- [ ] Terminal text is ≥28px at 1080p, and scrolling is stepwise.
- [ ] The result beat shows an artifact or a number.
- [ ] The install command or URL is on the final card, held ≥2s.
