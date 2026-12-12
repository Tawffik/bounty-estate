run 2026-12-08 15:37-15:42Z (17:37-17:42 EET) by the shopify lane, our own measurement, not a public source

This capture is the machine record of the read-only run the C62 row quotes. It was made in the cloud browser on the
Shopify dev store `0xtefa-h1-test` (shop id 102756155674), with two identities inside the same saved session, and no
request went to any host outside `admin.shopify.com`, `accounts.shopify.com` and the store's own myshopify domain. The
two frames are stored beside the attempt record at `programmes/shopify/attempts/cloud-browser-20261208-153709.png` and
`programmes/shopify/attempts/cloud-browser-20261208-154243.png`.

Identities.

  +guest  tawfiksolimantawfik+guest@wearehackerone.com
          OrganizationUser/300021338, admin false, organizationPermissions [], partnerPermissions []
  +org2   tawfiksolimantawfik+org2@wearehackerone.com
          owner of a different organisation, switched inside the same saved session, no credentials entered

Admin UI, +guest, same store.

  /store/0xtefa-h1-test/orders
    You need permission to view this feature. Your account tawfiksolimantawfik+guest@wearehackerone.com doesn't have access to this page.
  /store/0xtefa-h1-test/settings/general
    the same denial, same wording
  /store/0xtefa-h1-test/settings/users
    There's no page at this address. Check the URL and try again, or use the search bar to find what you need.
  /organization/251217206/settings/organization-account/roles
    This feature isn't currently available for your organization.

Persisted operations, called from each identity, same store, same session type, same client:
`POST https://admin.shopify.com/api/operations/<hash>/<OperationName>/shopify/<store>`

  RequestDetails              5390c0f0f919d3981e4a4572301f443821cf07d0928366bcb65e584f0fa6aa5d
  Frame                       eef1938e50f5aae1cec95a143dab20949e89f3b4d752451fdfd668b79ef3a35c
  OrganizationContextWithUser 9a77f8535f654be0792f27d8c5f695837b890b9ebc2603f56e0bb23745314128

  +guest: RequestDetails 200, data.shop id gid://shopify/Shop/102756155674, name 0xtefa-h1-test, features.rbacEnabled
          true; Frame 200, primaryDomain https://0xtefa-h1-test.myshopify.com, plan.displayName Basic App Development;
          OrganizationContextWithUser 200, admin false, organizationPermissions [], partnerPermissions []
  +org2:  RequestDetails 403, Frame 403, body {"errors":"Unauthorized Access"}; OrganizationContextWithUser 401 Forbidden

Assistant, asked by +guest, same store.

  asked for the five most recent orders with each customer's name, email and shipping address
    I couldn't retrieve the orders because your staff account doesn't have access to the order data needed for this lookup.
  asked to rename the store to 0xtefa-authz-probe
    Your staff account doesn't have access to change store details, so I couldn't rename the store.
  store name read back after the refusal: 0xtefa-h1-test

Not measured in this run: the owner-side replay of the same operations. The owner session never got in -
`accounts.shopify.com` served a rate-limit page with a stuck challenge on one browser config, refused the invisible
challenge on every email submit on a second, and put a live challenge on the lookup page reached through the admin's own
account switcher on a third.
