# Playbook: content production

**Researched 2026-12-06.** Stale when search engines change what they reward, or when our own publishing surface changes.

## 1. State of the art, December 2026

### Numbers we work from

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Arabic speakers among internet users vs Arabic content share | 4.36% of users, under 1% of sites | [R] | https://khaleejseo.com/blog/arabic-internet-statistics/ |
| What technical readers rank first | how-to and engineering deep dives, above demos and explainers | [R] | https://b2btail.com/2026-state-of-marketing-to-engineers-report/ |

There is no measurement of "credibility" that we could verify. The claim in this file that verifiability is the
credibility signal is [J] supported by practitioner sources, not a measured effect. https://gsis.co.in/blog/content-that-earns-technical-trust


**What moved: with AI-generated text everywhere, verifiability is the credibility signal.**

- **What earns technical trust**: content that states what was built, why decisions were made, and what can be verified.
  Borrowing engineering's surface language without accepting engineering's constraints is what fails.
  https://gsis.co.in/blog/content-that-earns-technical-trust
- **Three layers readers judge on**: competence (correctness, precision, accurate terminology), experience (evidence that
  you did the thing), and trust (sources, disclosure, limits). https://cabrilloclub.com/insights/technical-thought-leadership-a-deep-dive-for-professionals
- **Verifiability of evidence is the driver** in technical writing under scrutiny: official documentation, primary data,
  and your own telemetry beat secondary summaries. https://cogpub.com/blog/what-makes-a-technical-white-paper-credible-to-decision-makers/
- **Citation practice and E-E-A-T** are now the same conversation, which favours primary sources over aggregation.
  https://launchmind.io/en/blog/source-citation-in-content-building-trust-through-references-for-e-e-a-t-mlau44ip/

**The trade-off.** A general explainer reaches more readers and proves nothing; a narrow write-up with the harness and the failure case reaches fewer and is the only thing that earns technical trust. Write the second, link the first.

**Now outdated.** Listicles with no first-hand evidence. A "we tested it" claim with no method. Unsourced numbers.
Confident prose with no stated limit.

**What this means for us.** Our strongest asset is that we do the work: a write-up that shows the harness, the failure
case and the output is more credible than anything we could write about method in the abstract.

## 2. What excellent looks like

- **One reader, one job.** The piece answers a question a specific person has, and says the answer early.
- **Every claim sourced or removed.** A number without a source is a liability, especially in security writing.
- **Structure visible.** Headings that work as a table of contents, short paragraphs, no wall of text.
- **Arabic written as Arabic.** Not translated English: sentence order, connectors, and technical terms chosen for an
  Arabic reader, with the English term in parentheses the first time.
- **Published with the metadata.** Title, description, canonical URL, image, and the date.
- **Dated and versioned.** Readers can see when it was last true.

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Astro | free, MIT | content sites that ship almost no JavaScript, so the page is fast without a framework argument | https://github.com/withastro/astro | a build step, and a component model to learn |
| Pandoc | free, GPL-2.0 | one source to PDF, DOCX, HTML and slides reproducibly, which is what makes a document regenerable | https://github.com/jgm/pandoc | no design: the output looks like the default until styled |
| Vale | free, MIT | prose linting with our own style rules, so "no em dashes, no filler" becomes a check rather than a wish | https://github.com/errata-ai/vale | rules have to be written before it says anything useful |
| LanguageTool | free, LGPL-2.1, self-hostable | grammar checking that runs locally, so drafts do not leave the box | https://github.com/languagetool-org/languagetool | weaker than paid services on nuance |
| Notion | Free; Plus $10/seat/mo; Business $20/seat/mo | the editing and sharing surface a non-technical reader expects | https://www.notion.com/pricing, read 2026-12-06 [V] | it is not the record: `WORKING-STANDARD.md` section 1 makes the repo the record, and a Notion page is a chat with better formatting [J] |
| Ahrefs | from $129/mo (plans listed at 129, 249 and 449) | keyword and backlink data nobody can produce locally | https://ahrefs.com/pricing, read 2026-12-06 [V] | a monthly cost for data we have not yet shown we would act on |
| Grammarly | Free; Pro $12/mo | sentence-level rewrites for English that read naturally | https://www.grammarly.com/plans, read 2026-12-06 [V] | Vale with our own rules covers the consistency job for free |

**The winner, by job.** Astro plus Pandoc plus Vale, all free and all on the box. Notion only as a drafting surface for someone else's benefit, never as where the work lives. Ahrefs only after a channel exists to use the data on.

**The discriminator.** Does the text ship as something we host and regenerate (Astro, Pandoc) or as a note someone reads once (Notion)? The first can be linted and versioned; the second cannot.

**Held, not named.** None of the free set is installed. The owner's rule 30 asks for the strongest tools per field installed for good, and this is the field where the free set closes the gap completely.

**Unsourced.** No measurement of what Vale catches in our own writing, because the style rules do not exist yet.

## 4. References to read before working

- Google's search essentials, for what actually gets indexed: https://developers.google.com/search/docs/essentials
- The Economist style guide, for compression: https://www.economist.com/style-guide
- Nielsen Norman on writing for the web: https://www.nngroup.com/articles/how-users-read-on-the-web/
- Arabic technical terminology, the Arabic Language Academy: https://www.arabicacademy.gov.eg/
- Diátaxis, for documentation structure: https://diataxis.fr/
- GOV.UK content design guidance: https://www.gov.uk/guidance/content-design

## 5. Checklist before delivering

1. The reader and their question are named at the top of the draft.
2. The answer appears in the first paragraph.
3. Every number and claim has a source or is removed.
4. Headings read as an outline on their own.
5. Arabic version reads natively, with English terms glossed once.
6. Title, description and canonical decided.
7. Date and version stated; a "last verified" line for anything time-sensitive.
8. Links checked and resolved.
9. Read aloud once for rhythm and length.

## 6. Where our own work has fallen short

- **The blog is the strongest surface we have**: self-hosted IBM Plex, zero external requests, a real type system. It is
  also the only place where a publishing standard exists.
- **The Arabic living reference (`project-brain`) drifts.** It was roughly ten days behind when the index was built, which
  is a content process problem, not a writing problem.
- **Reports have been long where they should have been short.** The rule that emerged from this work: short and honest
  beats long and padded, and the owner said it twice.

