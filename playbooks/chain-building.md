---
name: chain-building
description: Use when the observations on a target are each too weak to file - an open redirect, a Referer leak, a permissive redirect_uri, an id that crosses accounts - and the question is which of them carry a value into the next one, and what the end state is.
triggers: [chain, chained vulnerabilities, exploit chain, account takeover chain, open redirect, referer leak, oauth redirect_uri, composition, impact]
class: [axis gap: bypass and chains; composition, no single CWE]
owner: AT-06 class knowledge
used-by: web-front, api
feeds: [playbooks/open-redirect.md, playbooks/chain-proof.md, playbooks/idor-object-level.md, playbooks/CASE-LEDGER.md]
fed_by: [playbooks/api-contract-first.md]
---

# chain-building

## WHEN TO USE

- A lane has several observations that each closed as low or informational, and one of them moves a value - a token, a code, a cookie, an id - somewhere.
- A redirect, a logout, a Referer, a permissive `redirect_uri` prefix, or an endpoint that reflects a parameter is in the record.
- The question is what the end state would be if two of them were joined.

## THE PRIMITIVE

Each hop is individually weak and individually fixable, and the chain is the report. The work is not finding another bug; it is following a **value** through the hops that touch it: which hop produces it, which hop carries it, which hop hands it to someone else. The artifact is the ordered hop list with the value named at each hop, and the end state the value reaches.

The discipline that keeps this honest: a hop you did not execute is a hypothesis, and a chain whose last hop is "would have allowed" is not a finding. The end state must be reached.

## THE REAL CASE

**HackerOne #202781, "Chained Bugs to Leak Victim's Uber's FB Oauth Token", reported by ngalan against Uber, 2017-02-02.** Uber's own summary: the Facebook OAuth application "was misconfigured to allow any URL that followed the `https://auth.uber.com/login?*` format to be provided as a `redirect_uri`. By taking advantage of this, @ngalog was able to discover that the `next_url` parameter could be added to the `redirect_uri` allowing it to be chained further. Next, he found that the `https://login.uber.com/logout` endpoint would redirect onward, with the token left in the Referer header. The four steps in the record are the chain: prompt OAuth authorization on facebook.com; redirect to `https://auth.uber.com/login?next_url=https://login.uber.com/logout` from Facebook; redirect to `https://login.uber.com/logout` from auth.uber.com; redirect to the attacker's site from the Referer header, returning the token. Uber's summary: "When combined, this would have allowed for a full account takeover and was a very creative and cool bug." Read at
https://hackerone.com/reports/202781

Four hops, none of them a critical on its own: a prefix-matched `redirect_uri`, a `next_url` parameter, a logout endpoint that redirects, and a Referer that carries the token. The report is the composition, and the value - the OAuth token - is what makes the composition a finding rather than a curiosity.

## THE TEST

1. Inventory the weak observations with the value each one moves: a redirect that carries a URL, a logout that carries a Referer, a `redirect_uri` that carries a code or token, an id that crosses accounts. A hop with no value is not a hop.
2. For the value you care about - a session, a token, a code, a nonce - work backwards: which hop produces it, which consumes it, which is allowed to see it.
3. Write the hop list in order, with the request and the response for each, before executing the chain. The list is the plan and the artifact.
4. Execute each hop with the real value in it, not a placeholder: a placeholder proves nothing about encoding, length or the receiving endpoint's validation.
5. Record the end state: an authenticated session, a token you can use, a record you can read. If the end state needs a victim action, name it and prove it with an account you control in the victim role.
6. Stop at the end state. Do not use the token for anything beyond proving it works, and do not chain further once the reportable state is reached.

**Artifact the attempt carries.** The ordered hop list with the value named at each hop, the request and response for each hop, and the end state with the evidence that it was reached.

**Stop condition.** Each hop executed, the end state reached with accounts you control, and no use of another person's session or data. A hop that cannot be executed is written as a hypothesis and the chain is filed as unproven.

## THE CONTROL

- **Each hop alone does not reach the end state.** That is what makes it a chain; record it, because a reviewer will ask.
- **The chain with the first hop removed** fails at the named point, which shows the dependency is real.
- **The same chain against your own second account** in the victim role, which is the only acceptable way to prove the victim's part.
- **The fixed hop breaking the chain**, where the programme has shipped a fix.

## FALSE POSITIVES

- **A chain whose hops were executed at different times with different state**, where the token from step one had already expired by step three.
- **A "would have allowed" chain** with no end state reached. That is a hypothesis, and the record says so.
- **A chain that needs the victim's password** or a second factor you do not control.
- **A chain whose last hop is self-XSS**, which needs the victim to paste into their own console.
- **A chain where one hop is a lab or a test environment** rather than the deployed product.

## WHAT IT PAYS

It pays the way the case above did: four low findings become a full account takeover, which is the highest-value report a web lane produces from a redirect. The class is also the reason a lane should keep its closed observations in a list rather than deleting them: the hop that was useless alone is often the second step of someone else's chain.

## BENCHMARK

Accepted:

- The ordered hops, each with its request and response and the value carried.
- The end state, reached, with the evidence.
- The victim role played by an account you control.
- The hop that the chain depends on, shown by removing it.

Rejected:

- "This could be chained with X", with no execution.
- A placeholder value in place of the real token.
- A chain that expires between hops.
- A chain proven against another person's session.
- A self-XSS last hop.

## SOURCES

- [S1] https://hackerone.com/reports/202781 - Uber, reported by ngalan, 2017-02-02: the Facebook OAuth `redirect_uri` prefix misconfiguration, the `next_url` parameter, the `login.uber.com/logout` redirect, the token in the Referer, the four-step chain in Uber's own summary, and the full account takeover it would have allowed.
