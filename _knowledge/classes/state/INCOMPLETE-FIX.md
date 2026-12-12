# Incomplete fix - the patch that closed one route and left the handler beside it

**This is a state file, one per class, and it is the first of them.** Every class file in this directory carries the same
four things about our own work on the class: the **state** (what we hold, in the estate's words), the **evidence** (the
file and the run it came from, not a summary of it), the **precondition** (what has to be true before the class is even
reachable, quoted from the report), and **why it is not submitted** (the reason, with whose decision it is). A class file
that cannot fill all four says which one it cannot fill rather than leaving it out.

Read it before planning work on a class the vendor has already patched once. A fix that landed is not a fix that closed
the class: the handler beside the patched one is the usual gap, and the changelog will not name it.

## 1. The falsifier: what closes this class

A vendor fix closes a class only when every route into the same state machine goes through the patched check. The test is
not "is the reported request refused" but "is the sibling handler refused too":

1. **Read the patched handler and write down the check it added** - the capability test, the ownership test, the nonce.
2. **Find the handlers that write the same state** and check whether each one calls that same check. A fix that adds a
   guard to one caller of `save()` has not touched the other callers.
3. **Run the legitimate path first** and record the numbers, then run the sibling path with the same authority the patch
   was meant to remove. **What closes it:** the sibling path refused by the same check. A sibling that answers 200 and
   changes the state is open, and the "incomplete fix" is the finding.

## 2. State

| Class instance | Programme | State | Evidence | Precondition | Why it is not submitted |
| --- | --- | --- | --- | --- | --- |
| `save_vendor_settings` order write - WC Vendors 2.7.4.1 | wordpress-plugins (Wordfence track) | **unsubmitted** | `REPORT-312db384.md`, delivered to the landing lane 2026-12-09T06:37:27; not yet a file in this tree | the handler registers only when WC Vendors Pro is active; the free plugin on its own is not affected | filing is the owner's. No lane sends to a programme, and the report is a draft that names the channel; nothing has been sent anywhere |

**The instance, in one paragraph.** 2.7.2.1 hardened the order actions against a vendor acting on another vendor's order
and did not touch `save_vendor_settings()` in `classes/front/dashboard/class-vendor-dashboard-legacy.php`, which is
byte-identical between 2.7.2.1 and 2.7.4.1. That branch verifies a nonce with a static action and then takes `order_id`
straight from `$_POST`, with no ownership check, so a vendor with any order of its own can write tracking data onto
another vendor's order and mark it shipped for itself. Measured locally on WordPress 7.2, WooCommerce 11.4.0-beta.2 and
wc-vendors 2.7.4.1, with a header-only stub standing in for the Pro plugin that was not available.

**The evidence directory was renamed on 2026-12-09.** `programmes/wordpress-plugins/findings/wc-vendors-mvdp-unauth-order-write/`
is now `programmes/wordpress-plugins/findings/wc-vendors-vendor-role-order-write/`. The old name said "unauth" in the one
place a reader looks first, and the truth is the opposite: the handler needs the vendor role, which is what makes it an
authorization defect rather than an unauthenticated one. The old path is recorded here so a link that already points at
it can still be traced. **The candidate id did not change.** `wc-vendors-mvdp-unauth-order-write` is still the key that
`_shared/findings-ledger.jsonl`, `READINESS.md`, `zt_prove.py` and the money map use, because an id is a key and a
path is a claim: the path is what a reader opens first and it now says what the record says, while the id stays as it
was written so no historical row has to be rewritten. The wrong word lives on in the key, which is written down here
rather than quietly left to be rediscovered.

The two `_ingest/notion/rows-*.jsonl` snapshots still carry the old string on purpose: they are
records of what was ingested, with content hashes over the text, and editing them would falsify the record rather than
update it.

## 3. Why this file exists

On the morning of 2026-12-09 the question "what was supposed to go out today" could not be answered from any file in the
estate: the queue knew what was staged, the submitted register knew what had been filed, the ledger knew what had been
measured, and none of them could say, for one class, what we hold, what the evidence is, and why it is sitting. This file
is the answer for one class. The rest follow it, and the shape above is the shape they follow.

## 4. What would change this file

A filing decision, and the submission record that follows it. Until then the state stays `unsubmitted` and the reason
stays written here, rather than the row quietly disappearing from the table.
