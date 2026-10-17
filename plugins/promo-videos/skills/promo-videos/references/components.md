# Components and transitions

## remocn (optional component library)

[remocn](https://remocn.dev) (MIT) is a shadcn-style registry of about 240 Remotion components: kinetic type, transitions, shader backgrounds, captions, terminal/chat/UI mockups, charts and counters. `shadcn add` copies the source into the project, so the code is ours to edit. Use it when a scene needs a polished primitive. Don't use it to replace real product UI.

**Catalog:** start at `https://remocn.dev/llms-components.txt`. It has one table per category with `Use for` / `Avoid for`, `Length`, `Vibe` and docs links. Read a component's page (its docs URL + `.md`) before using it. Never guess props or lengths. If the network is down, build the scene by hand instead.

**Setup** (once per project; `shadcn init` refuses Remotion projects):

1. `components.json` in the project root:
   ```json
   { "$schema": "https://ui.shadcn.com/schema.json", "style": "new-york", "rsc": false, "tsx": true,
     "tailwind": { "config": "", "css": "", "baseColor": "neutral", "cssVariables": false },
     "aliases": { "components": "@/components", "utils": "@/lib/utils", "ui": "@/components/ui", "lib": "@/lib", "hooks": "@/hooks" },
     "registries": { "@remocn": "https://remocn.dev/r/{name}.json" } }
   ```
2. `tsconfig.json` `compilerOptions`: `"paths": { "@/*": ["./src/*"] }`.
3. `remotion.config.ts`: the bundler ignores tsconfig paths, so alias `@` there too. Use `overrideBundlerConfig`, because new projects use Rspack, and Rspack ignores `overrideWebpackConfig`:
   ```ts
   import path from "node:path";
   Config.overrideBundlerConfig((c) => ({ ...c, resolve: { ...c.resolve, alias: { ...(c.resolve?.alias ?? {}), "@": path.join(process.cwd(), "src") } } }));
   ```
4. Install: `npx shadcn@latest add @remocn/<a> @remocn/<b>`. Dependencies come along transitively.

**Fit with this skill:**
- **Canvas.** Components are laid out for 1280×720. For a 1080p master, either compose at 1280×720 and render with `--scale=1.5`, or check each component at 1920×1080 in stills. Don't mix the two approaches in one video.
- **Captions.** The `caption-*` components take `captions: Caption[]` from `@remotion/captions`, which is exactly what `timing.json` holds. Pass the video's captions straight through, in the top-level caption layer (below).
- **Lengths.** The index `Length` is the component's own motion, not the beat. VO length still sets each scene's length, so a component's length is only a floor (put it in `minSec`).
- **Design.** Match the `Vibe` to the brand, and don't mix the `paper` set with smooth components. Our own guidelines win over remocn's where they differ.
- **Templates** (`launch-anything`, `release-teaser`, `workflow-console`…) own their whole timeline. Use one only for a music-only video, and don't bolt VO onto it.
- **Sequencers.** `slide-swap` and `spring-settle` take a `scenes` array and own the timeline. Don't use them, because they'd fight `timing.json`.

## Transitions that keep VO in sync

A transition between scenes A and B means both are on screen for `T` frames. That shortens the video by `T`, and it's why naive `TransitionSeries` use made captions drift. `tts.mjs` builds the overlap into the timeline instead:

- `transition` / `transitionFrames` on a scene describe the overlap **into** it. Non-cut transitions default to 15f. Use the index `Length` for remocn transitions.
- Each scene is `in-transition + VO + 0.5s pad + out-transition` long (or `minSec`, if longer).
- The scene starts at `from` (the previous scene's end minus `T`). Its VO starts at `voFrom`, which is when the incoming transition has finished. Its VO plus the pad finish before its outgoing transition begins. **No voice ever plays under a transition.**
- Captions are absolute in this overlapped timeline. Total `durationInFrames` = Σ scenes − Σ transitions, as `TransitionSeries` computes it.

**Build it as two layers:** pictures in a `TransitionSeries`, and sound and captions at absolute frames outside it. Never put `<Audio>` inside a `TransitionSeries.Sequence`.

```tsx
import { AbsoluteFill, Sequence, staticFile } from "remotion";
import { Audio } from "@remotion/media";          // or "remotion", per the Remotion skills
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { whipPan } from "@/components/remocn/whip-pan";
import timing from "./timing.json";

const presentations = { fade: () => fade(), "whip-pan": () => whipPan() /* one entry per transition used */ };
const v = timing.videos.promo;

export const Promo = () => (
  <AbsoluteFill>
    <TransitionSeries>
      {v.scenes.flatMap((s, i) => [
        i > 0 && s.transitionFrames > 0 && (
          <TransitionSeries.Transition key={`t-${s.id}`}
            presentation={presentations[s.transition]()}
            timing={linearTiming({ durationInFrames: s.transitionFrames })} />
        ),
        <TransitionSeries.Sequence key={s.id} durationInFrames={s.durationInFrames}>
          <Scene id={s.id} voOffset={s.voFrom - s.from} />   {/* local frame where this scene's VO starts */}
        </TransitionSeries.Sequence>,
      ])}
    </TransitionSeries>
    {v.scenes.filter((s) => s.audio).map((s) => (
      <Sequence key={`vo-${s.id}`} from={s.voFrom} layout="none"><Audio src={staticFile(s.audio)} /></Sequence>
    ))}
    {/* captions overlay: all captions at absolute ms, e.g. a remocn caption-* component */}
  </AbsoluteFill>
);
```

- Inside a scene, `useCurrentFrame()` is local to the scene's `from`. An emphasis word fires at local frame `round(startMs / 1000 * fps) - s.from`.
- Use one transition style per video, as in the storyboard rules. A `cut` (0f) is a plain back-to-back sequence.
- Check it: the composition's `durationInFrames` must equal `timing.json`'s, and a still at each `voFrom` must show the incoming scene fully settled.
