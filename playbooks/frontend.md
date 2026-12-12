# Playbook: frontend

**Researched 2026-12-06.** Stale when React ships a new major, or when View Transitions and INP stop being the measured defaults.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Origins passing all three Core Web Vitals, August 2026 CrUX | 55.6% | [V] | https://optimisedwebsite.com/learn/core-web-vitals-statistics/ |
| Origins passing each metric individually | 68.1% | [V] | same CrUX release |
| Origins with good CWV, May 2026 dataset | 55.9%, down 0.8% | [V] | https://www.magnet.co/posts/half-the-web-fails-the-speed-test |

Roughly half the web fails the bar we are judged against, and the number moved down year on year. Passing is not
table stakes, it is a differentiator. [J]


**What moved: the browser took over what JavaScript libraries used to do, and the metric changed to responsiveness.**

- **React 19.3** (9 September 2026) promoted View Transitions and Fragment Refs out of experimental.
  https://react.dev/blog/2026/09/09/react-19-3
- **Server Components, INP and View Transitions are now the three things a modern front end is judged on**: what renders
  on the server, how fast the page responds to input, and whether navigation animates without a full repaint.
  https://idepoo.com/en/blog/web-platform-2026-rsc-inp-view-transitions
- **INP replaced FID** as the responsiveness metric, which moved the work from "load fast" to "respond fast".
  https://web.dev/articles/inp

**The trade-off.** A component library buys speed and generic output; hand-built CSS buys a point of view and costs maintenance. Neither is right by default, but a library is the wrong default when the design is the differentiator.

**Now outdated.** Client-side rendering everything by default. Chasing Lighthouse performance score while ignoring INP.
Hand-rolled scroll and transition animation where CSS `animation-timeline` and View Transitions now exist. A component
library as the design system.

**What this means for us.** Our surfaces are hand-written CSS and a Vite React app with no INP or transition story. The
gap is not tooling, it is that no surface has been measured for responsiveness.

## 2. What excellent looks like

- **Every state designed.** Empty, loading, error, partial, long-content, and no-JavaScript-or-slow-network. A screen
  that only shows the happy path is half a screen.
- **Semantics before styling.** Real headings, buttons that are buttons, labels bound to inputs, landmarks. It is what
  makes keyboard, screen readers and search work.
- **Keyboard and focus done.** Tab order matches reading order, focus is visible, focus is not trapped or lost, and
  Escape closes what it opened.
- **RTL as a first-class case, not a mirror.** Logical properties, `dir`-aware icons, correct bidi for mixed Arabic and
  Latin, numbers and dates formatted for the locale.
- **Performance budget held.** No layout shift, no blocking font, images sized and lazy, and the page usable before
  JavaScript arrives.
- **No console noise.** Zero errors and zero warnings on the delivered page; a stray 404 or React key warning is a defect.

The line between acceptable and excellent is state coverage and RTL. Both are invisible in a demo and obvious in use.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| axe-core | free, MPL-2.0 (tip 2026-12-04) | rule-level accessibility failures on a rendered DOM, with the element and the rule named | https://github.com/dequelabs/axe-core; `_shared/CAPABILITIES.md` section 2 says it plugs into the existing harness steps file | it cannot judge whether the page makes sense; it finds violations, not bad design |
| Lighthouse | free, Apache-2.0 | a performance and best-practice score from one run, which is the number a client understands | https://github.com/GoogleChrome/lighthouse | the score is a proxy: it is noisy between runs and it does not find a broken state |
| Playwright | free, Apache-2.0 | the states a score cannot see: empty, error, slow network, and the console after interaction | https://github.com/microsoft/playwright | needs the states written down before it can visit them |
| Storybook | free, MIT | every component state in isolation, which is the only place a rare state is cheap to check | https://github.com/storybookjs/storybook | a second build to maintain, and it drifts from the app unless someone keeps it |

**The winner, by job.** axe-core inside the harness steps, plus Lighthouse for the one number worth quoting. Storybook only for a component with more than three states, which is where the visual bugs actually live.

**The discriminator.** Is the claim about the delivered page (axe plus Lighthouse on the real URL) or about a component in isolation (Storybook)? A Storybook check that never runs against the page proves nothing about the page.

**Held, not named.** Both axe-core and Lighthouse are named in `_shared/CAPABILITIES.md` section 2 as the additions that plug into the harness, and neither has run on our own sites yet.

**Unsourced.** No baseline of our own sites' axe results, so the first run is also the measurement.

## 4. References to read before working

- MDN, the reference that is actually correct: https://developer.mozilla.org/
- web.dev Core Web Vitals: https://web.dev/articles/vitals
- WCAG 2.2, the success criteria that reviews cite: https://www.w3.org/TR/WCAG22/
- Inclusive Components, the pattern book: https://inclusive-components.design/
- W3C internationalization, Arabic and bidi guidance: https://www.w3.org/International/
- Every Layout, for layout that survives content: https://every-layout.dev/
- Sara Soueidan on accessible UI and RTL: https://www.sarasoueidan.com/blog/

## 5. Checklist before delivering

1. All six states present and reachable.
2. Keyboard-only pass: tab through the whole flow, focus visible, nothing trapped.
3. axe or Lighthouse accessibility run at 0 serious issues.
4. 390px width checked, plus one desktop width; no horizontal scroll.
5. RTL checked with real Arabic content, including mixed-direction strings and numbers.
6. Console clean on load and after interaction.
7. Images have dimensions, alt text and a real fallback.
8. Reduced-motion respected.
9. Bundle and font payload noted; nothing loaded that is not used.
10. Screenshot of the final state kept with the work.

## 6. Where our own work has fallen short

- **dashboard-control-panel** had React, Vite, Vitest and TypeScript and no linter or formatter at all until `toolstack`
  added Biome. Type checking is not style checking.
- **blog and wp-care** ship hand-written CSS with no build step, so there is no token layer and no dead-CSS guard.
- **Mobile width was the afterthought, not the default.** The Pola storefront needed a dedicated mobile pass (cards under
  800px, full form flow at 390px) after the desktop version was done.

