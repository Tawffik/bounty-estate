fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, X26)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] The Offer ID Was Just Base64, and Nothing Checked It - Sbeve Blog — blog.saleheddinetouil.tech (2026-05-12)
https://blog.saleheddinetouil.tech/posts/bugbounty-unsigned-offer-token-amount-mismatch/

The Offer ID Was Just Base64, and Nothing Checked It - Sbeve Blog

The target was a global payments platform that moves large international transfers, tested against its sandbox recipient. The bug is that a price-critical field was client-controlled and never reconciled server side.

The flow is a two-step handshake, which is where a lot of payment logic bugs hide. First you ask for offers for a given amount and country, and the server returns a list of payment options, each with a frozen exchange rate and an offer ID. Then you create an order that references one of those offer IDs. The frontend picks the offer for you. But the offer ID rides in the request body as a plain field, and any value the client sends is a value I get to change.

## Decoding the token#

The first thing I did with an offer ID was try to decode it, because opaque-looking strings are often not opaque:

```
echo "NTAwMCBiYW5rX3RyYW5zZmVyIElO" | base64 -d
# 5000 bank_transfer IN
```

It’s base64 of “amount method country.” No signature, no HMAC, no server-side lookup key. The offer ID is just a readable label of the offer’s own contents. Which means I can read it, edit it, or fabricate a brand new one. A signed token would have made this a dead end. A plain encoded one made it a starting line.

So now I had two questions. Does the server check that the offer ID’s amount matches the order’s amount? And does it check that the offer ID corresponds to a real offer at all?

## Mismatching the amount against the frozen rate#

I requested legitimate offers for the minimum amount, grabbed one offer ID that encoded that low amount, and then created an order for a much larger amount while pointing at that low offer:

```
curl -s -X POST 'https://api.example.com/v3/orders' \
  -H 'Content-Type: application/json' \
  -d '{
    "amount": 15000000,
    "recipient": {"id": "SANDBOX"},
    "offer": {"id": "NTAwMCBiYW5rX3RyYW5zZmVyIElO"}
  }'
```

The order was created. No error. The offer ID in the response still decoded to the small amount, and the exchange rate on the order was the small-amount rate, applied to a fifteen-million transaction. The frozen rate is supposed to lock the price, but nothing linked the frozen rate to the order amount. The high and low amounts had slightly different rates in the catalog, so this is exchange-rate arbitrage baked right into order creation, and more importantly it’s an order whose stated amount and whose priced amount disagree.

## Everything the amount field should reject#

Once I knew the amount wasn’t validated against the offer, I pushed on the amount itself. A negative amount went through:

```
curl -s -X POST 'https://api.example.com/v3/orders' \
  -d '{"amount": -100, "recipient": {"id": "SANDBOX"},
       "offer": {"id": "NTAwMCBiYW5rX3RyYW5zZmVyIElO"}}'
# 200 OK, order created, real payment option attached
```

So did an absurd extreme value like 999999999999. And a completely fabricated offer ID, built from base64 of a made-up “1 SOME_METHOD IN,” was also accepted, though that order came back with null offer fields because no real offer matched. The offers endpoint itself would even return valid zero-priced offers for an amount of 0, below the recipient’s own stated minimum, so the inconsistency existed on both sides of the handshake.

## The honest part about impact#

I want to be straight about where this lands, because I was straight with the program too. I proved order creation accepts garbage. I did not push a manipulated order all the way through to a confirmed, processed payment, because that would mean moving real money in a sandbox and I stayed inside the rules. A prior similar report had been closed as informative on exactly that ground: order-creation inconsistency without proof it survives into payment processing.

That feedback is fair, and it also tells you the real risk. Order creation is a transaction integrity boundary. Even if one downstream path happens to re-check the amount, accepting a negative or mismatched order creates a bad intermediate state that some other payment method, async worker, or reconciliation job may later trust. The backend should never mint an order it knows is malformed and hope a later stage catches it.

The fix is two invariants, enforced at creation. Reject amounts that are negative, zero, or outside the recipient’s configured bounds. And bind the offer to immutable server-side state: use an opaque server-generated reference or a signed token, verify the offer exists and is unexpired, and verify the offer’s amount, country, and method match the order. The moment a price rides in a string the client can rewrite, you have to re-derive trust on the server, and here the server just took the client’s word for it.

Author Saleh Eddine Touil

Published at 2026-05-12
