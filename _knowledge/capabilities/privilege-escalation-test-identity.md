# Capability gap: we cannot mint a single-permission staff identity

Estate-level note, not a programme note. Written 2026-12-09 from the Shopify lane. Proposed landing path in the repo: `_knowledge/capabilities/privilege-escalation-test-identity.md`; relocate if the estate has a better home.

## Why this is estate-level and not Shopify-level

The privilege-escalation class is paid on more than one programme, and where it is paid the test has the same shape: a principal holding one ordinary permission performs an action reserved for a Sensitive Permission, or reads data reserved for one. The test needs an identity between two rungs of a permission model.

We can produce the bottom rung and the top. We cannot produce the middle. That is a property of how we provision test identities, not of any one target, so it will block the same class everywhere until it is solved once.

## What the class needs

1. An account we own, inside the target's own permission model.
2. An identity in that account holding exactly one ordinary permission, and not the Sensitive one under test.
3. A way to act as that identity: a session, or a controlled request path.
4. A control identity that does hold the Sensitive permission, so a refusal can be shown to be about the permission and not about the account.

## What we can currently produce

- **Bottom rung.** A low-permission staff identity, when the platform hands one out at signup or when a role exists that grants almost nothing. At Shopify: the guest identity, Limited permissions, partial Orders and Customers.
- **Top rung.** A full administrator, always, because we create the account.
- **Middle rung.** Only if the platform's own invite flow lets an administrator grant a narrow role. At Shopify it does: the role catalogue offers Associate and Limited permissions, which is exactly the middle rung. What blocks us is not the role catalogue, it is who may send the invite.

## The exact refusal that stops us, with evidence

Surface: `https://admin.shopify.com/store/0xtefa-h1-test/settings/organization-account/new`, the organisation Add users form, reached as a Store administrator (org user 298308393), 2026-12-09 04:14 EET. The form rendered fully: user type, email accepted, role catalogue populated (Store roles: Store administrator, Store user administrator; Point of Sale roles: Associate, Limited permissions), store scope selectable, Save available.

The mutation, one attempt:

```
POST /api/operations/f101ff054375b6cb5b1f180afa00416e3f09a8abb704aeb773c8e2dd2a002de5/AccessRoleOrganizationInviteUser/organizations/0xtefa-h1-test/102756155674
HTTP 200
{"data":{"organizationUsersCreate":{"success":false,"asynchronous":false,"emails":[],
 "userErrors":[{"field":[],"message":"You cannot perform this operation.","__typename":"UserError"}]}}}
```

The organisation Users list was unchanged afterwards (3 users before, 3 after, identical screenshot hash), and the Pending tab read "No users found". Nothing was created.

## What would close the gap

Any one of these, and the choice is an owner decision rather than a lane's:

1. An owner session used deliberately as a test object, so the invite can be sent from the rung that is permitted to send it. This is the direct route and it needs a decision about using the owner's account for testing, which no lane should make at the end of a long session.
2. A second account we own that the platform provisions with a narrow role by default, so no invite is needed.
3. A platform where the middle rung is self-service, which is a targeting input: programmes that pay for escalation and let an administrator create narrow staff roles without an organisation-level gate.

## How to write the result when the gap is what closed the class

Not "access denied" and not "no vulnerability". The sentence is: *this class could not be tested because the identity it requires could not be created; the invite that would create it is refused to the only identity that can reach the invite form, with this response, on this surface.* A reader has to be able to tell that apart from a class closed because the server held.
