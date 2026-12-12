# Playbook: UI/UX

**Researched 2026-12-06.** Stale when NN/g's next State of UX lands, or when AI-generated interfaces change the baseline expectation.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Top 1M home pages with automated WCAG failures, February 2026 crawl | 95.9% | [V] | https://www.a11yflow.dev/blog/web-accessibility-statistics |
| Average detected errors per page | 56.1 | [V] | same WebAIM Million 2026 |
| Trend | the 2026 report ended six years of slow improvement | [V] | https://accessisight.com/resources/blog/webaim-million-2026-web-less-accessible |

Almost every page fails an automated check, so "we tested it with axe" is not a claim of accessibility, only a floor.
[J]


**What moved: AI went from hype to fatigue, and the counter-trend is expressive, non-generic design.**

- **NN/g State of UX 2026:** 2025 was post-hype AI; the practical effect on UX work is fatigue and a return to
  fundamentals rather than a new paradigm. https://www.nngroup.com/articles/state-of-ux-2026/
- **CHI 2026, "Usability Hasn't Peaked":** the argument that mobile usability was "solved" is wrong, and newer design
  systems that allow more expressive interfaces are producing real gains. https://dl.acm.org/doi/10.1145/3772318.3790373
- **AI in the design workflow is now studied, not assumed**: a systematic review of how generative tools reshape UI/UX
  workflow, including where they degrade craft. https://research.aalto.fi/en/publications/how-generative-ai-is-reshaping-uiux-design-workflows-a-systematic/

**The trade-off.** A design system buys consistency and produces sameness; bespoke screens buy character and cost repeat work. The counter-trend in the research is toward expressive interfaces, which favours bespoke where the product is the design.

**Now outdated.** Uniform component-library screens with no point of view. Accessibility as a final audit. Treating AI
output as the design.

**What this means for us.** Our surfaces are functional and generic; the differentiator available to us is Arabic-first
craft, which almost no one does well.

## 2. What excellent looks like

- **The task succeeds first time, without instructions.** If the screen needs a sentence explaining it, the layout failed.
- **Hierarchy is visible in a squint.** One primary action per screen; everything else recedes.
- **Microcopy is written, not filled in.** Button labels are verbs, errors say what happened and what to do next.
- **Design tokens, not magic numbers.** Spacing, type, colour and radius come from one scale, so the product looks
  deliberate across screens.
- **Arabic and RTL designed, not mirrored.** Type choice, line height, letter spacing and icon direction chosen for
  Arabic, not flipped from English.
- **Accessibility is a design constraint, not a test.** Contrast, focus, target size, motion.
- **States are designed** (empty, loading, error, long, dense).

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Figma | Professional $16/seat/mo (full seat), $12 dev seat, $3 collab; Organisation $55/$25/$5; Enterprise $90/$35/$5; Starter free | a shared design surface with dev-mode inspection, which is what makes a design handoff checkable rather than a conversation | https://www.figma.com/pricing/, read 2026-12-06 [V] | a monthly cost per seat, and the free tier is limited |
| Penpot | free, MPL-2.0, self-hostable | the same surface without a subscription, and it exports open formats | https://github.com/penpot/penpot | smaller ecosystem, and no equivalent of dev mode's adoption |
| axe-core | free, MPL-2.0 | contrast and structure failures on the rendered DOM, which is the only place they are real | https://github.com/dequelabs/axe-core | design-time plugins approximate; only the DOM proves |
| Radix Primitives / Ark UI / Ariakit | free, MIT | accessible behaviour for the components everyone rebuilds badly (dialog focus, menu keys, combobox) | https://github.com/radix-ui/primitives | they bring no visual design, which is the point and also the work |

**The winner, by job.** If design work happens at all: Penpot free, or Figma at $16/seat/mo when someone else has to open the file. For the accessibility claim that goes in a report: axe-core on the rendered page, never a design-file plugin.

**The discriminator.** Is the artefact a design to be handed over (Figma, one seat) or a page to be judged (axe on the DOM)? Paying for a design seat to prove an accessibility claim is paying for the wrong evidence.

**Held, not named.** None installed. Every check that matters here is free; the only real purchase decision is one Figma seat, and it is justified by collaboration, not by capability.

**Unsourced.** No count of accessibility defects our own surfaces carry; axe has not been run on them.

## 4. References to read before working

- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- Nielsen Norman's ten usability heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
- Apple HIG and Material 3, for platform conventions users already know: https://developer.apple.com/design/human-interface-guidelines
  and https://m3.material.io/
- Refactoring UI: https://www.refactoringui.com/
- W3C Arabic script and bidi layout: https://www.w3.org/International/articles/arabic-script/
- Practical Typography: https://practicaltypography.com/
- Gov.uk design system, the best public example of plain-language service design: https://design-system.service.gov.uk/

## 5. Checklist before delivering

1. The primary action is unmistakable in a 5-second squint test.
2. All states drawn: empty, loading, error, long content.
3. Copy read aloud: labels are verbs, errors say what to do.
4. Contrast checked at 4.5:1 for body, 3:1 for large text and UI.
5. Focus order and visible focus specified.
6. Touch targets at least 44px where it will be touched.
7. Tokens used; no one-off hex or pixel values.
8. Arabic version designed with real Arabic content, mixed-direction strings included.
9. One mobile width drawn before one desktop width.
10. Handoff: tokens, states, and the interaction notes a developer needs.

## 6. Where our own work has fallen short

- **No design token layer existed anywhere** in the account before Style Dictionary was adopted in December 2026. Every
  surface was styled ad hoc.
- **Pola's mobile layout came after the desktop build**, not before it.
- **The blog has a deliberate type system** (self-hosted IBM Plex, zero external requests) and it is the only surface
  where the typography was decided rather than inherited.

