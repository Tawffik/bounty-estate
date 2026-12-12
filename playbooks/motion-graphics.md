# Playbook: motion graphics

**Researched 2026-12-06.** Stale when scroll-driven animation and View Transitions become universally supported, or when the reduced-motion norm changes.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Live demos with a `prefers-reduced-motion` rule | 99.8% of 429 | [R] | https://animatedwebs.com/research/animated-web-report-2026 |
| Of those, demos also offering a pause control | 61.5% | [R] | same report |
| Scroll-driven animation support | CSS `animation-timeline`, Safari 26, September 2025 | [R] | https://www.aicssanimations.com/guides/motion-design-trends-2026 |

No public number exists for "motion that helped". Any claim that an animation improved a metric is [J] until we measure
it on our own surface, which we have not.

**What moved: motion moved into CSS and the accessibility bar got measured.**

- **Scroll-driven animation without JavaScript**: CSS `animation-timeline`, shipping in Safari 26 (September 2025) and
  now the normal way to do scrollytelling and reading progress. https://www.aicssanimations.com/guides/motion-design-trends-2026
- **The measurement that should change behaviour**: across 429 live demos, 99.8% include a `prefers-reduced-motion` rule
  but only 61.5% offer a pause control. https://animatedwebs.com/research/animated-web-report-2026
- **WCAG 2.2** now treats motion from interaction as a testable criterion, not a nicety. https://www.w3.org/TR/WCAG22/

**The trade-off.** CSS-native motion is cheap, accessible and limited; a rendered piece is expressive and unmaintainable at runtime. Use CSS for interface motion and rendered video for explanation.

**Now outdated.** JavaScript scroll libraries for what CSS does natively. Animation libraries for simple state changes.
Reduced-motion as a single global `* { animation: none }`.

**What this means for us.** Nothing shipped in this field. The gap is not skill, it is that no surface has a motion
specification at all.

## 2. What excellent looks like

- **Motion has a job.** It shows a change of state, a relationship, or a cause. Decoration without a job gets cut.
- **Timing is tuned.** 100-200ms for a state change, 200-400ms for a transition, easing chosen rather than default.
- **Composited, not repainted.** Animate transform and opacity; avoid layout and paint animation.
- **Reduced motion honoured.** `prefers-reduced-motion` has a real, designed alternative.
- **Rendered reproducibly.** A project file plus a render command, not a manual export from a GUI.
- **Sized for where it plays.** A 30MB GIF is a defect; a short MP4 or WebM with a poster frame is not.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Remotion | free for an individual; company licence above three employees | video as React components, so a render is reproducible from code and can be re-run after a fix | https://github.com/remotion-dev/remotion; `_shared/CAPABILITIES.md` section 6 | it is a code pipeline: no timeline, and the licence changes with headcount |
| ffmpeg | free, LGPL/GPL | encode, composite, extract frames, burn captions, all headless and scriptable | https://ffmpeg.org/documentation.html | no design surface: every decision is a flag |
| Rive | Free $0 (50 publishes a month, splash on export); Cadet $9/seat/mo; Voyager $32/seat/mo; Enterprise $120/seat/mo | interactive animation with state machines, which Lottie cannot express | https://rive.app/pricing, read 2026-12-06 [V] | a paid tier for real use, and a runtime to adopt |
| Blender | free, GPL-3.0 | 3D and 2D animation plus a headless renderer | https://github.com/blender/blender | rendering here is [RENT] |
| Manim | free, MIT | programmatic explanatory animation, which is the right shape for a maths explainer | https://github.com/ManimCommunity/manim | minutes per second of output on 1 vCPU |
| After Effects | Adobe Creative Cloud All Apps $69.99/mo (single-app plans exist on the same page) | the hand-animated craft layer, motion blur and expressions that a code pipeline makes expensive | https://www.adobe.com/creativecloud/plans.html, read 2026-12-06 [V] | a subscription, a desktop, and it is not reproducible by script |

**The winner, by job.** Anything that must be re-rendered: Remotion plus ffmpeg, because the harness already renders and a code pipeline can be re-run. Interactive UI motion: Rive free tier, until publishing volume forces $9. Hand animation: After Effects, and only if a person is doing the animating.

**The discriminator.** Must the output be regenerated after a change (code pipeline) or performed once by hand (timeline tool)? Choosing the timeline tool for a repeatable job is the mistake that costs the most hours.

**Held, not named.** The video harness is the daily driver and it is real. Remotion, Rive and Blender are named and uninstalled; Manim is [BOX] only for short low-resolution scenes.

**Unsourced.** No measured render time for Remotion on this box, and no comparison of Rive against Lottie on file size or runtime cost that we read today.

## 4. References to read before working

- Material motion guidance, the clearest set of durations and easings: https://m3.material.io/styles/motion/overview
- Apple HIG on motion: https://developer.apple.com/design/human-interface-guidelines/motion
- WCAG 2.2 on animation from interaction (2.3.3) and motion: https://www.w3.org/TR/WCAG22/
- Remotion docs, for code-driven video: https://www.remotion.dev/docs/
- The Twelve Principles of Animation, applied to UI: https://en.wikipedia.org/wiki/Twelve_basic_principles_of_animation
- easings.net, for choosing a curve: https://easings.net/

## 5. Checklist before delivering

1. Every animation has a stated job.
2. Durations and easing written down and consistent across the piece.
3. Only transform and opacity animated in UI motion.
4. Reduced-motion alternative exists.
5. Rendered from a command or project file that someone else can run.
6. Output encoded for the target: MP4/WebM for web, correct dimensions, poster frame.
7. File size and frame rate stated.
8. Frames inspected at start, middle and end for layout drift.

## 6. Where our own work has fallen short

- **No motion work exists in the account.** Nothing shipped, nothing in progress. The field is "nothing yet" and the
  honest line in the capability map says so.
- The closest thing is CSS transition usage in the Pola storefront, which is styling, not motion design.

