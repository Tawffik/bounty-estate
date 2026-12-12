fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, S2)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] JSDoc: Class: module:api/UsersApi — mobify.github.io
https://mobify.github.io/hybris-occ-client/module-api_UsersApi.html

JSDoc: Class: module:api/UsersApi

# Class: module:api/UsersApi

## module:api/UsersApi(apiClient)

#### new module:api/UsersApi(apiClient)

Constructs a new UsersApi.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `apiClient` | module:ApiClient | Optional API client implementation to use, default to module:ApiClient#instance if unspecified. |

### Methods

#### deleteCart(userId, cartId) → {Promise}

getCart Deletes a cart with a given cart id. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |

##### Returns:

a Promise">www.promisejs.org/|Promise}

 Type 
: Promise

#### deleteCartDeliveryAddress(userId, cartId) → {Promise}

postCartDeliveryAddress Removes the delivery address from the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |

a Promise">www.promisejs.org/|Promise}

 Type 
: Promise

#### deleteCartDeliveryMode(userId, cartId) → {Promise}

getCartDeliveryMode Removes the delivery mode from the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |

a Promise">www.promisejs.org/|Promise}

#### deleteCartEntry(userId, cartId, entryNumber) → {Promise}

getCartEntry Deletes cart entry. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `entryNumber` | String | Entry number. Zero-based numbering. |

#### deleteCartPromotion(userId, cartId, promotionId) → {Promise}

getCartPromotion Disables the promotion for the order based on the promotionId defined for the cart. Requests pertaining to promotions have been developed for the previous version of promotions and vouchers and therefore some of them are currently not compatible with the new promotion engine. Security: Permitted only for trusted clients

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `promotionId` | String | Promotion identifier (code) |

#### deleteCartVouchers(userId, cartId, voucherId) → {Promise}

deleteCartVouchers Removes a voucher based on the voucherId defined for the current cart. Security: Permitted only for non anonymous users or clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `voucherId` | String | Voucher identifier (code) |

#### deletePaymentDetail(userId, paymentDetailsId) → {Promise}

getPaymentDetail Removes customer's credit card payment details based on its ID. Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `paymentDetailsId` | String | Payment details identifier |

#### deleteUser(userId) → {Promise}

getUser Removes customer profile. Security: Permitted for trusted clients, customers and customer managers. Trusted client is able to impersonate as any other user and deactivate profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |

#### deleteUserAddress(userId, addressId) → {Promise}

getUserAddress Removes customer's address. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |

#### getCart(userId, cartId, opts) → {Promise}

getCart Returns the cart with a given identifier. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getCartDeliveryMode(userId, cartId, opts) → {Promise}

getCartDeliveryMode Returns the delivery mode selected for the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getCartDeliveryModes(userId, cartId, opts) → {Promise}

getCartDeliveryModes Returns all delivery modes supported for the current base store and cart delivery address. A delivery address must be set for the cart, otherwise an empty list will be returned. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getCartEntries(userId, cartId, opts) → {Promise}

getCartEntries Returns cart entries. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getCartEntry(userId, cartId, entryNumber, opts) → {Promise}

getCartEntry Returns the details of the cart entries. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `entryNumber` | String | Entry number. Zero-based numbering. |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getCartPromotion(userId, cartId, promotionId, opts) → {Promise}

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `promotionId` | String | Promotion identifier (code) |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

##### Returns:

a Promise">www.promisejs.org/|Promise}, with data of type module:models/PromotionResultList

 Type 
: Promise

#### getCartPromotions(userId, cartId, opts) → {Promise}

getCartPromotions Return information about promotions applied on cart. Requests pertaining to promotions have been developed for the previous version of promotions and vouchers and therefore some of them are currently not compatible with the new promotion engine. Security: Permitted only for non anonymous users or clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/PromotionResultList

 Type 
: Promise

#### getCarts(userId, opts) → {Promise}

getCarts Lists all customer carts. Security: Permitted only for non-anonymous users.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response). |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/CartList

#### getCartVouchers(userId, cartId, opts) → {Promise}

getCartVouchers Returns list of vouchers applied to the cart. Security: Permitted only for non anonymous users or clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/VoucherList

#### getCustomerGroups(userId, opts) → {Promise}

getCustomerGroups Returns all customer groups of a customer. Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/UserGroupList

#### getOrder(userId, code, opts) → {Promise}

getOrder Returns specific order details based on a specific order code. The response contains detailed order information. Security: Allowed only for customers, customer managers, clients or trusted clients. Trusted client is able to impersonate as any customer and access their orders.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `code` | String | Order GUID (Globally Unique Identifier) or order CODE |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/Order

#### getOrders(userId, opts) → {Promise}

UsersOrdersByUserId Returns order history data for all orders placed by the specific user for the specific base store. Response contains orders search result displayed in several pages if needed. Security: Allowed only for customers, customer managers, trusted clients Trusted client is able to impersonate as any customer and access their orders.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `statuses` String Filters only certain order statuses. It means: statuses=CANCELLED,CHECKED_VALID would only return orders with status CANCELLED or CHECKED_VALID. `pageSize` String The number of results returned per page. `sort` String Sorting method applied to the return results. `currentPage` String The current result page requested. `fields` String Response configuration (list of fields, which should be returned in response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/OrderHistoryList

#### getPaymentDetail(userId, paymentDetailsId, opts) → {Promise}

getPaymentDetail Returns customer's credit card payment details for a given id. Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `paymentDetailsId` | String | Payment details identifier |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

#### getPaymentDetails(userId, opts) → {Promise}

getPaymentDetail Return customer's credit card payment details list. Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `saved` String Type of payment details `fields` String Response configuration (list of fields, which should be returned in the response) |

#### getSavedCart(userId, cartId, opts) → {Promise}

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### getUser(userId, opts) → {Promise}

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

#### getUserAddress(userId, addressId, opts) → {Promise}

getUserAddress Returns detailed information about address with a given id. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

#### getUserAddresses(userId, opts) → {Promise}

getUserAddresses Returns customer's addresses. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

#### patchCartEntry(userId, cartId, entryNumber, body, opts) → {Promise}

getCartEntry Updates the quantity of a single cart entry and details of the store where the cart entry will be picked. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `entryNumber` | String | Entry number. Zero-based numbering. |
| `body` | module:models/OrderEntryOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### patchCartFlagForDeletion(userId, cartId, opts) → {Promise}

patchCartFlagForDeletion Flags a cart for deletion (the cart doesn't have corresponding save cart attributes anymore). The cart is not actually deleted from the database. But with the removal of the saved cart attributes, this cart will be taken care of by the cart removal job just like any other cart.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### patchCartRestoreSavedCart(userId, cartId) → {Promise}

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |

##### Returns:

a Promise">www.promisejs.org/|Promise}, with data of type module:models/SaveCartResult

 Type 
: Promise

#### patchPaymentDetail(userId, paymentDetailsId, body) → {Promise}

getPaymentDetail Updates existing customer's credit card payment details based on its ID. Only attributes given in request will be changed. Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `paymentDetailsId` | String | Payment details identifier |
| `body` | module:models/PaymentDetailsOCC | |

##### Returns:

a Promise">www.promisejs.org/|Promise}

 Type 
: Promise

#### patchSavedCart(userId, cartId, opts) → {Promise}

patchSavedCart Explicitly saves a cart

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) `saveCartName` String the name that should be applied to the saved cart `saveCartDescription` String the description that should be applied to the saved cart |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/SaveCartResult

 Type 
: Promise

#### patchUser(userId, body) → {Promise}

getUser Updates customer profile. Only attributes provided in the request body will be changed. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and change profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/UserOCC | |

a Promise">www.promisejs.org/|Promise}

#### patchUserAddress(userId, addressId, body) → {Promise}

getUserAddress Updates the address. Only attributes provided in the request body will be changed. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `body` | module:models/AddressOCC | |

a Promise">www.promisejs.org/|Promise}

#### postCart(userId, opts) → {Promise}

getCarts Creates a new cart or restores an anonymous cart as a user's cart (if an old Cart Id is given in the request) Security: Cart may be created by everybody. Restoring anonymous carts is permitted only for non anonymous users.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) `toMergeCartGuid` String User's cart GUID to merge anonymous cart to `oldCartId` String Anonymous cart GUID |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/Cart

#### postCartCloneSavedcart(userId, cartId, opts) → {Promise}

postCartCloneSavedcart Explicitly clones a cart

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) `name` String the name that should be applied to the cloned cart `description` String the description that should be applied to the cloned cart |

#### postCartDeliveryAddress(userId, cartId, body, opts) → {Promise}

postCartDeliveryAddress Creates an address and assigns it to the cart as the delivery address. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `body` | module:models/AddressOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### postCartEntries(userId, cartId, body, opts) → {Promise}

getCartEntries Adds a product to the cart. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `body` | module:models/OrderEntryOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### postCartPaymentDetail(userId, cartId, body, opts) → {Promise}

postCartPaymentDetail Defines details of a new credit card payment details and assigns the payment to the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `body` | module:models/PaymentDetailsOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

#### postCartPromotion(userId, cartId, promotionId) → {Promise}

getCartPromotions Enables the promotion for the order based on the promotionId defined for the cart. Requests pertaining to promotions have been developed for the previous version of promotions and vouchers and therefore some of them are currently not compatible with the new promotion engine. Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `promotionId` | String | Promotion identifier |

#### postCartVoucher(userId, cartId, voucherId) → {Promise}

getCartVouchers Applies a voucher based on the voucherId defined for the cart. Security: Permitted only for non anonymous users or clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `voucherId` | String | Voucher identifier |

#### postOrder(userId, cartId, opts) → {Promise}

UsersOrdersByUserId Authorizes cart and places the order. Response contains the new order data. Security: Allowed only for customers, customer managers, clients or trusted clients. Trusted client is able to impersonate as any customer and place order on his behalf

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart code for logged in user, cart GUID for guest checkout |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) `securityCode` String CCV security code. |

#### postUserAddress(userId, body, opts) → {Promise}

UsersAddressesByUserId Creates a new address. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/AddressOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

#### postUserAddressesVerification(userId, body, opts) → {Promise}

postUserAddressesVerification Verifies address Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/AddressOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

##### Returns:

a Promise">www.promisejs.org/|Promise}, with data of type module:models/AddressOCC

 Type 
: Promise

#### postUsers(body) → {Promise}

postUsers Registers a customer. The following two sets of parameters are available: First set is used to register a customer. In this case the required parameters are: login, password, firstName, lastName, titleCode. Second set is used to convert a guest to a customer. In this case the required parameters are: guid, password. Security: Permitted only for customer managers, clients or trusted clients.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `body` | module:models/UserSignUp | |

##### Returns:

a Promise">www.promisejs.org/|Promise}

 Type 
: Promise

#### putCartDeliveryAddress(userId, cartId, addressId) → {Promise}

postCartDeliveryAddress Sets a delivery address for the cart. The address country must be placed among the delivery countries of the current base store. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `addressId` | String | Address identifier |

a Promise">www.promisejs.org/|Promise}

 Type 
: Promise

#### putCartDeliveryMode(userId, cartId, deliveryModeId) → {Promise}

getCartDeliveryMode Sets the delivery mode with a given identifier for the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `deliveryModeId` | String | Delivery mode identifier (code) |

a Promise">www.promisejs.org/|Promise}

#### putCartEmail(userId, cartId, opts) → {Promise}

putCartEmail Assigns an email to the cart. This step is required to make a guest checkout. Security: Permitted only for client or trusted client

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `opts` | Object | Optional parameters Properties Name Type Description `email` String Email of the guest user. It will be used during checkout process |

a Promise">www.promisejs.org/|Promise}

#### putCartEntry(userId, cartId, entryNumber, body, opts) → {Promise}

getCartEntry Updates the quantity of a single cart entry and details of the store where the cart entry will be picked. Attributes not provided in request will be defined again (set to null or default) Security: Anonymous user may access cart by its guid. Customer may access only own cart by its id. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `entryNumber` | String | Entry number. Zero-based numbering. |
| `body` | module:models/OrderEntryOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in response) |

a Promise">www.promisejs.org/|Promise}, with data of type module:models/OrderEntryOCC

#### putCartPaymentDetail(userId, cartId, paymentDetailsId) → {Promise}

postCartPaymentDetail Sets credit card payment details for the cart. Security: Permitted only for customers, guests, customer managers or trusted clients. Trusted client or customer manager may impersonate as any user and access cart on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `cartId` | String | Cart identifier cart code for logged in user cart guid for anonymous user 'current' for the last modified cart |
| `paymentDetailsId` | String | Payment details identifier |

a Promise">www.promisejs.org/|Promise}

#### putLogin(userId, opts) → {Promise}

putLogin Changes customer's login. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and change login on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `password` String Customer's current password. `newLogin` String Customer's new login. Customer login is case insensitive. |

a Promise">www.promisejs.org/|Promise}

#### putPassword(userId, opts) → {Promise}

putPassword Changes customer's password. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager may change someone's else password without knowing the old one.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `_new` String New password `old` String Old password. Required only for ROLE_CUSTOMERGROUP |

#### putPaymentDetail(userId, paymentDetailsId, body) → {Promise}

getPaymentDetail Updates existing customer's credit card payment info based on the payment info ID. Attributes not given in request will be defined again (set to null or default). Security: Permitted for customers, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `paymentDetailsId` | String | Payment details identifier |
| `body` | module:models/PaymentDetailsOCC | |

#### putUser(userId, body) → {Promise}

getUser Updates customer profile. Attributes not provided in the request body will be defined again (set to null or default). Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and change profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/UserOCC | |

#### putUserAddress(userId, addressId, body) → {Promise}

getUserAddress Updates the address. Attributes not provided in the request will be defined again (set to null or default). Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `body` | module:models/AddressOCC | |

#### usersAddressesByUserId1WithHttpInfo(userId, body, opts) → {Promise}

UsersAddressesByUserId Creates a new address. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/AddressOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

a Promise">www.promisejs.org/|Promise}, with an object containing data of type module:models/AddressOCC and HTTP response

#### usersAddressesByUserIdAndAddressId1WithHttpInfo(userId, addressId, body) → {Promise}

getUserAddress Updates the address. Attributes not provided in the request will be defined again (set to null or default). Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `body` | module:models/AddressOCC | |

a Promise">www.promisejs.org/|Promise}, with an object containing HTTP response

#### usersAddressesByUserIdAndAddressId2WithHttpInfo(userId, addressId, body) → {Promise}

getUserAddress Updates the address. Only attributes provided in the request body will be changed. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `body` | module:models/AddressOCC | |

a Promise">www.promisejs.org/|Promise}, with an object containing HTTP response

#### usersAddressesByUserIdAndAddressId3WithHttpInfo(userId, addressId) → {Promise}

getUserAddress Removes customer's address. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |

#### usersAddressesByUserIdAndAddressIdWithHttpInfo(userId, addressId, opts) → {Promise}

getUserAddress Returns detailed information about address with a given id. Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `addressId` | String | Address identifier |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

##### Returns:

a Promise">www.promisejs.org/|Promise}, with an object containing data of type module:models/Address and HTTP response

 Type 
: Promise

#### usersAddressesByUserIdWithHttpInfo(userId, opts) → {Promise}

getUserAddresses Returns customer's addresses. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

##### Parameters:

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

##### Returns:

a Promise">www.promisejs.org/|Promise}, with an object containing data of type module:models/AddressList and HTTP response

 Type 
: Promise

#### usersAddressesVerificationByUserIdWithHttpInfo(userId, body, opts) → {Promise}

postUserAddressesVerification Verifies address Security: Permitted for customers, guests, customer managers or trusted client. Trusted client or customer manager is able to impersonate as any other user and access data on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/AddressOCC | |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

a Promise">www.promisejs.org/|Promise}, with an object containing data of type module:models/AddressOCC and HTTP response

#### usersByUserId1WithHttpInfo(userId, body) → {Promise}

getUser Updates customer profile. Attributes not provided in the request body will be defined again (set to null or default). Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and change profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/UserOCC | |

a Promise">www.promisejs.org/|Promise}, with an object containing HTTP response

#### usersByUserId2WithHttpInfo(userId, body) → {Promise}

getUser Updates customer profile. Only attributes provided in the request body will be changed. Security: Permitted for trusted clients, customers and customer managers. Trusted client or customer manager is able to impersonate as any other user and change profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `body` | module:models/UserOCC | |

a Promise">www.promisejs.org/|Promise}, with an object containing HTTP response

#### usersByUserId3WithHttpInfo(userId) → {Promise}

getUser Removes customer profile. Security: Permitted for trusted clients, customers and customer managers. Trusted client is able to impersonate as any other user and deactivate profile on their behalf.

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |

a Promise">www.promisejs.org/|Promise}, with an object containing HTTP response

#### usersByUserIdWithHttpInfo(userId, opts) → {Promise}

getUser Returns customer profile. Security: Permitted for clients, customers and customer managers

| Name | Type | Description |
| --- | --- | --- |
| `userId` | String | User identifier or one of the literals below : 'current' for currently authenticated user 'anonymous' for anonymous user |
| `opts` | Object | Optional parameters Properties Name Type Description `fields` String Response configuration (list of fields, which should be returned in the response) |

a Promise">www.promisejs.org/|Promise}, with an object containing data of type mo
