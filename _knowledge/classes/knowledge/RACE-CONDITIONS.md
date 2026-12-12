# Race conditions - the request that worked, the test that closes it, and what the paid report had

Read this before the first request on anything that spends a single-use value: a gift card, a coupon, a referral credit,
a balance, an invitation, a stock count, a cart. A race is not a payload. It is the discovery that a check and its write
are two steps, and the test is whether more than one request can pass the check before any write lands. The technique rows
are `C33` and the stack rows 30 and 33 on the class axis's neighbours; this file is the request, the concurrency and the
verdict.

**Ids here are local to this file** (`RACE-1` onwards) and do not consume the class-axis `C` space. Nothing here was sent to
a target: every Shape cell is quoted from a stored capture, and `Tested against` stays blank until a lane measures one.

## 1. The falsifier: what closes a race on a flow

1. **Name the single-use value and its invariant.** "A code credits once." "A balance never goes below zero." "One
   invitation is one reward." If the invariant is not arithmetic, the flow is not a race candidate.
2. **Run it sequentially, twice, and record the second answer.** The sequential second attempt being refused is the
   control. If the second sequential attempt succeeds, the flow is not a race at all - it is a missing redemption record,
   which is a business-logic finding and belongs in that file.
3. **Run N concurrent requests and count the successes.** Same session, same instant, one value. Two successes where one
   is allowed is the finding, and the count is the proof.

**What closes it:** the sequential control refused *and* the concurrent run producing exactly one success. A run that
produced one success but no sequential control proves nothing, because the flow may be refusing for an unrelated reason.
The published writeups in this file all depend on that pair.

**The technique gap, named rather than papered over.** The single-packet attack - sending the last byte of many requests
in one TCP packet so they arrive together - is what makes a narrow window reliable, and this estate holds no capture of
it. Until a lane adds one, this file's rows are the shapes that were raced, not the method that reliably races them.

## 2. The requests that worked

| ID | Primitive | Class | Precondition it needs | Shape, where the source gives one | Provenance | Source | Tested against | Result |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RACE-1 | A gift card code is redeemed once per request, so concurrent redemption credits more than once | business logic / gift cards | A redeem endpoint that checks then writes, and a credit or transfer that follows the check | No request line is printed. The source's own list names the finding: [A: X32 "Race condition at gift card code redeeming and money transfer to the creator leads to financial loss for a company" captures/x32-giftcard-research.md] The row is the check-then-write pair, and the concurrency count is the report | D | X32 O 2025-01-11, X103 O 2026-12-10 | - | - |
| RACE-2 | The same single-use value is raced across a second surface after the first is fixed | business logic / promo codes | A fix that placed its lock on one path - the source found it triggered only across different checkouts in the same account | The source states the gap in the fix: [A: X32 "the synchronization mechanism lock is only triggered when a promo code is used at different checkouts in the same account" captures/x32-giftcard-research.md] so the same code redeemed concurrently inside one checkout is not covered. The control is the sequential reuse, which is refused | D | X32 O 2025-01-11 | - | - |
| RACE-3 | A redemption is credited repeatedly because the redemption record is written after the credit | business logic / stored value | A stored-value object whose redemption is not atomic with the balance change | The published outcome, in the same report that carried the id enumeration: [A: X33 "A race condition in the redemption process also allowed the same gift card to be redeemed multiple times" captures/x33-million-idor.md] with the credit landing on the attacker's account each time. The control is one redemption, which credits once | D | X33 O (undated mirror) | - | - |
| RACE-4 | Two concurrent cart writes leave an entry the catalogue never had, and the entry can be checked out | business logic / cart | An add-to-cart path with no lock on the cart line, on a build before the vendor's fix | No request is printed; the vendor's record states the outcome: [A: S20 "A race condition vulnerability exists in the SAP Commerce cloud." captures/cve-2026-23684.md] The row is the cart write, and the observable is a cart entry with a product value that the add request did not ask for | D | S20 V 2026-02-10 | - | - |

## 3. What separated the paid report from the unpaid ones

**This class is disclosed constantly and paid rarely, more so than any other in this set.** `X73` records 1,781 disclosed
reports carrying race conditions and 34 with a public bounty - under two in a hundred, against one in five for business
logic (`X72`). The reason is in the falsifier: a race that needs an attacker to win a window of milliseconds is often
judged not to be a realistic attack, and a race whose effect is one extra point is judged not to be an impact.

**What the paid ones had.** A counted success against a named invariant, and a value that was real money. `RACE-1` is the
shape: a gift card credited twice is a balance that the programme pays out. `RACE-3` adds the second ingredient - the
report also carried an id enumeration, so the race was not the only claim in it.

**What the unpaid ones look like.** A doubled loyalty point, a duplicated notification, a race described from the code
without a run. Our record's rejections turn on significance clauses rather than technique
(`_knowledge/from-finding-to-paid/TRIAGE.md` section 7), and this class is where that clause bites hardest.

**What the sources do not settle.** Every row here is D: no capture in this estate prints a raced request, and the
aggregate is the only measure of payment. That is the honest state of this class file, and it is the weakest of the nine.

## 4. Reach on a stack we have already mapped (rule 71)

| Where the race lives | Rows on our stacks that reach it | The first request on a mapped target | What the answer tells you | Tested against |
| --- | --- | --- | --- | --- |
| Cart writes | hybris-occ 30 (win a race on add-to-cart and check out the wrong product) | Two add-to-cart requests for different products, same cart, sent together, then the cart read | An entry the catalogue never had is the observable; a cart that serialises the two writes closes it | - |
| Points and coupons | hybris-occ 31 (spend more points than you hold), hybris-occ 33 (stack a second coupon) | The same redemption twice sequentially, then concurrently | The sequential refusal is the control; two concurrent successes is the finding | - |
| Outbound TLS trust | hybris-platform 42 (bypass outbound TLS trust validation through a library race) | A listener you control, and the platform's outbound call repeated | A verification that sometimes passes is the race; a consistent refusal closes it | - |
| Any single-use code on the estate | the commerce coupon and gift-card routes behind hybris-occ 31 and 33 | The redeem, then the redeem again, then the pair concurrently | Count the successes; one is the correct answer and the report needs two | - |

## 5. What this file does not hold

- **No request with a method and a path.** Every row is a position or an outcome, and none of the four captures prints the
  raced call. This is the file to extend first when a lane adds a capture.
- **No single-packet technique.** Named in section 1 as a gap, not described from memory.
- **Nothing measured on a target we hold: 0 of 4 rows.** Read at b61f1b43 on 2026-12-09: no attempt file on the estate sends two
  requests together, so nothing here has a sequential control or a concurrent run. Every row is `D` - a position or an outcome
  with no raced call printed - so there is nothing to send until a lane writes the request. That is a knowledge gap before it is
  a scheduling one.

<!-- knowledge-class-axis:begin - generated by scripts/knowledge-class-axis.py from _knowledge/classes/PRIMITIVES.md; do not edit -->
## 6. The class-axis rows for this family

The axis holds 1 row for this class. Generated from `_knowledge/classes/PRIMITIVES.md` so a lane
does not have to know the axis to find them; the sections above teach how to work them, and each
row's own `Tested against` cell says what has been measured on it.

- `C33` - business logic / gift cards - Single-use redemption raced

<!-- knowledge-class-axis:end -->
