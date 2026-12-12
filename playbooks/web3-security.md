# Playbook: Web3 security

**Researched 2026-12-06.** Stale when invariant-mining or hybrid fuzzing stops being the default audit method, or when a major protocol loss changes the accepted threat model.

## 1. State of the art, December 2026

### Numbers we work from

Evidence grades: **[V]** primary source that publishes the figure, **[R]** one organisation's report, **[J]** judgement.

| Metric | Number | Grade | Source |
| --- | --- | --- | --- |
| Total Web3 losses, H1 2026 | over $1.31B across 344 incidents | [R] | https://www.certik.com/certik-report/hack3d/certik-hack3d-h1-2026-report |
| Where the money actually left | mostly stolen keys and compromised machines, not contract logic | [R] | https://dev.to/cryptsy232/2026-crypto-hack-data-most-money-was-lost-through-keys-and-laptops-not-smart-contracts-53fh |
| Per-quarter exploit tracking | CD Security, Q1 and Q2 2026 | [R] | https://cdsecurity.io/blog/q2-2026-web3-exploit-report |

The uncomfortable implication [J]: if most value leaves through keys and operator machines, then a contract-only audit
addresses a minority of the loss. Our playbook covers contract method because that is what a bounty pays for, but the
honest framing is that the biggest losses are operational.


**What moved: properties over patterns.** The field has moved from checklist auditing ("reentrancy, overflow, access
control") to specifying invariants and letting a fuzzer try to break them.

- **Invariant mining is now the research frontier**, not just invariant writing by hand: infer properties from the
  contract's own behaviour, then fuzz against them. ACM TOSEM, accepted September 2026. https://dl.acm.org/doi/10.1145/3849091
- **Hybrid fuzzing** (symbolic constraints guiding a fuzzer) is where detection rates improved: NeuroSCA, 2026.
  https://arxiv.org/html/2603.01272
- **The systematic survey to read first**: smart contract fuzzing methods, techniques and architectures, Applied Sciences,
  September 2026. https://doi.org/10.3390/app16189106
- **The tool/benchmark landscape**, updated systematic literature review across 3,380 studies: https://arxiv.org/html/2412.01719v3

**The trade-off.** A hand-written invariant is precise and slow; a mined invariant covers more of the contract's own behaviour and produces findings nobody can explain to a protocol team. We take mined invariants for discovery and hand-written ones for the report.

**Now outdated.** Pattern checklists as the primary method, Slither-only audits, and "no findings" reports that never
state a property. A modern report says which invariant was assumed and how the fuzzer was configured to attack it.

**What this means for us.** No live Web3 target exists in the account, so this playbook is preparation, not practice.
The transferable part is the method: state the property, build the harness, attack it.

## 2. What excellent looks like

- **An invariant, then a break.** "This protocol promises X; here is a transaction sequence where X is false", with the
  invariant written before the exploit.
- **Proof on a fork or a local chain.** Foundry test or a scripted transaction sequence that anyone can run, against a
  pinned block number.
- **Economic impact quantified.** What the attacker gains, in the token that matters, net of gas and of any capital they
  must lock.
- **The duplicate class understood.** Address-binding, signature-malleability and oracle-staleness classes are heavily
  burned; a submission has to be a different root cause, not a different chain.
- **Scope precision.** Which contract, which deployment, which chain. A bug in an SDK is not a bug in a protocol.

The difference between acceptable and excellent here is the difference between "this looks wrong" and "here is the
transaction that drains it".

## 3. Tools, compared

**The rule for this section.** Which tool, what it costs, what it finds that the others miss, and on what evidence. A cost is the vendor's own page or the project's own licence, read on the date shown. A comparison that is our reasoning rather than a documented difference carries [J].

| Tool | Cost | What it finds that the others miss | Evidence | Where it loses |
| --- | --- | --- | --- | --- |
| Slither | free, AGPL-3.0 | static detectors over Solidity, fast, and it names the pattern so the report can cite it | https://github.com/crytic/slither | known patterns only; it cannot see an economic bug |
| Echidna | free, AGPL-3.0 | property fuzzing against invariants you wrote, which is the only technique that finds a broken invariant nobody anticipated | https://github.com/crytic/echidna | the quality is the invariant, so a bad property finds nothing and says so quietly |
| Halmos | free, AGPL-3.0 | symbolic execution with bounded proofs, so it can say "no path exists" where a fuzzer can only say "I did not find one" | https://github.com/a16z/halmos | bounded, and slow past a small contract |
| Medusa | free, AGPL-3.0 | parallel fuzzing, so more coverage per hour than Echidna on one core | https://github.com/crytic/medusa | newer, less written about, and it wants cores this box does not have |
| Foundry | free, MIT | a local chain and fork testing against live state, so an exploit is demonstrated rather than argued | https://github.com/foundry-rs/foundry | needs an RPC endpoint, which is a paid provider or a free tier with limits |
| Solodit | free to search | a searchable index of published audit findings, which is the prior-art screen for a class where almost everything is public before it is paid | https://solodit.cyfrin.io | a search tool, not a test; it cannot tell you whether your variant is new |

**The winner, by job.** Solodit first, before any code is read, because in web3 the duplicate risk is the highest of any class: audits publish. Then Foundry fork testing to demonstrate the path, then Echidna on the invariant the code claims.

**The discriminator.** Is the question "does this code break a known pattern" (Slither, minutes) or "does this system hold its invariant under a state nobody tried" (Echidna or Halmos, hours)? The first is a screen; the second is the finding.

**Held, not named.** Nothing here has run. The whole set is free and fits the licence rule; the cost is compute, and fork testing needs an RPC endpoint that this box does not have a subscription for.

**Unsourced.** No measured hit rate for any of these on our own targets, and no figure for what web3 classes pay that we read from a primary source in this session.

## 4. References to read before working

- Immunefi's severity classification (the scale programmes actually pay on): https://immunefi.com/severity-system/
- Solodit and Code4rena reports, read as prior art per class: https://code4rena.com/reports
- Trail of Bits blog: https://blog.trailofbits.com/
- Secureum bootcamp material: https://secureum.substack.com/
- OWASP Smart Contract Top 10: https://owasp.org/www-project-smart-contract-top-10/
- Solana security best practices: https://solana.com/developers/guides/advanced/security
- rekt.news, for what actually got exploited and why: https://rekt.news/

## 5. Checklist before delivering

1. Invariant stated in one sentence, and the test that breaks it.
2. Reproducible on a fork at a pinned block, or on a local chain from a script in the repo.
3. Impact quantified, with the capital the attacker needs and the cost of the attack.
4. Duplicate check: Solodit, Immunefi disclosures, the protocol's own audits, the repo's advisories.
5. The class named (reentrancy, access control, oracle, signature binding, accounting), not just the symptom.
6. Scope confirmed against the programme's contract list and chain.
7. What was not tested, stated: other chains, other deployments, admin-compromised scenarios.
8. No live mainnet interaction; everything on a fork or a local chain.

## 6. Where our own work has fallen short

- **No chain tooling is adopted anywhere in the account.** No Foundry, no Slither, no local chain in either catalogue.
  The OKX material is sheets and prose, which is exactly why it never became a reproducible PoC.
- **okx:** the address-binding class was already closed as duplicate by the programme, and the repo holds a drafted
  submission in that class (`recon/PIVOT_AFTER_DUPLICATE.md` records the pivot). The class was known-burned before the
  draft was written.
- **security-research / redstone-settle:** closed at measured zero. A zero is a valid result, but it is only worth
  something if the method that produced it is written down.

