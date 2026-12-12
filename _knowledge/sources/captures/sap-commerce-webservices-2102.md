fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, S43)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] Commerce Webservices — help.sap.com
https://help.sap.com/doc/545981ff70a4482ea002cddba3512611/2102/en-US/index.html

Commerce Webservices

# Commerce Webservices

Table of Contents

- 1. Overview

- 1.1. Version information
- 1.2. License information
- 1.3. URI scheme
- 1.4. Tags
- 1.5. Produces
- 2. Security

- 2.1. oauth2_Password
- 2.2. oauth2_client_credentials
- 3. Resources

- 3.1. Address

- 3.1.1. Creates a new address.
- 3.1.2. Get customer’s addresses
- 3.1.3. Verifies address.
- 3.1.4. Get info about address
- 3.1.5. Updates the address
- 3.1.6. Delete customer’s address.
- 3.1.7. Updates the address
- 3.2. B2B Carts

- 3.2.1. Sets the delivery address for the checkout cart.
- 3.2.2. Adds more quantity to the cart of specific products
- 3.2.3. Updates the quantity for specific products in the cart
- 3.2.4. Gets the current cart.
- 3.2.5. Sets the cost center for the checkout cart.
- 3.2.6. Set the payment type for the checkout cart
- 3.3. B2B Categories

- 3.3.1. Gets a list of products under a specific category
- 3.4. B2B Cost Centers

- 3.4.1. Create a new cost center.
- 3.4.2. Get active cost centers.
- 3.4.3. Get a cost center.
- 3.4.4. Update a cost center.
- 3.4.5. Add a budget to a specific cost center.
- 3.4.6. Get all budgets and select budgets which belong to a specific cost center.
- 3.4.7. Remove a budget from a specific cost center.
- 3.4.8. Get cost centers.
- 3.5. B2B Miscs

- 3.5.1. Returns a list of the available payment types.
- 3.6. B2B Orders

- 3.6.1. Create a cart based on a previous order
- 3.6.2. Places a B2B Order.
- 3.6.3. Creates an Order and schedules Replenishment.
- 3.7. B2B Products

- 3.7.1. Returns a product.
- 3.8. B2B Users

- 3.8.1. Get a B2B user profile
- 3.9. Base Sites

- 3.9.1. Get all base sites.
- 3.10. Base Stores

- 3.10.1. Get a base store.
- 3.11. Budget Management

- 3.11.1. Creates a new budget
- 3.11.2. Gets the list of budgets for a specified base store
- 3.11.3. Gets specific budget details accessible to a specified user for a specified base store based on budget code
- 3.11.4. Updates the budget
- 3.12. Carts

- 3.12.1. Creates or restore a cart for a user.
- 3.12.2. Get all customer carts.
- 3.12.3. Get a cart with a given identifier.
- 3.12.4. Deletes a cart with a given cart id.
- 3.12.5. Creates a delivery address for the cart.
- 3.12.6. Sets a delivery address for the cart.
- 3.12.7. Deletes the delivery address from the cart.
- 3.12.8. Get the delivery mode selected for the cart.
- 3.12.9. Sets the delivery mode for a cart.
- 3.12.10. Deletes the delivery mode from the cart.
- 3.12.11. Get all delivery modes for the current store and delivery address.
- 3.12.12. Assigns an email to the cart.
- 3.12.13. Adds a product to the cart.
- 3.12.14. Get cart entries.
- 3.12.15. Get the details of the cart entries.
- 3.12.16. Set quantity and store details of a cart entry.
- 3.12.17. Deletes cart entry.
- 3.12.18. Update quantity and store details of a cart entry.
- 3.12.19. Defines and assigns details of a new credit card payment to the cart.
- 3.12.20. Sets credit card payment details for the cart.
- 3.12.21. Enables promotions based on the promotionsId of the cart.
- 3.12.22. Get information about promotions applied on cart.
- 3.12.23. Get information about promotion applied on cart.
- 3.12.24. Disables the promotion based on the promotionsId of the cart.
- 3.12.25. Applies a voucher based on the voucherId defined for the cart.
- 3.12.26. Get a list of vouchers applied to the cart.
- 3.12.27. Deletes a voucher defined for the current cart.
- 3.13. Catalogs

- 3.13.1. Get a list of catalogs
- 3.13.2. Get a catalog
- 3.13.3. Get information about catalog version
- 3.13.4. Get information about catagory in a catalog version
- 3.14. Consents

- 3.14.1. A user can give consent.
- 3.14.2. Withdraw the user consent for a given consent code.
- 3.14.3. Fetch the list of consents
- 3.14.4. Fetch the consent.
- 3.15. Countries

- 3.15.1. Get a list of countries.
- 3.15.2. Fetch the list of regions for the provided country.
- 3.16. Customer Groups

- 3.16.1. Creates a new customer group.
- 3.16.2. Get all subgroups of a customergroup.
- 3.16.3. Get a specific customer group.
- 3.16.4. Sets members for a user group.
- 3.16.5. Assigns user(s) to a customer group.
- 3.16.6. Deletes a user from a customer group.
- 3.17. Export

- 3.17.1. Get a list of product exports.
- 3.18. Feeds

- 3.18.1. Get a list of orders with status updates.
- 3.19. Forgotten Passwords

- 3.19.1. Generates a token to restore a customer’s forgotten password.
- 3.19.2. Reset password after customer’s clicked forgotten password link.
- 3.20. Login Notification

- 3.20.1. Notify about successful login.
- 3.21. Miscs

- 3.21.1. Get a list of supported payment card types.
- 3.21.2. Get a list of available currencies.
- 3.21.3. Get a list of shipping countries.
- 3.21.4. Get a list of available languages.
- 3.21.5. Get a list of all localized titles.
- 3.22. Order Approval Permission Types

- 3.22.1. Get order approval permission types.
- 3.23. Order Approval Permissions

- 3.23.1. Create a new order approval permission.
- 3.23.2. Get order approval permissions.
- 3.23.3. Get an order approval permission.
- 3.23.4. Update the order approval permission
- 3.24. Order Approvals

- 3.24.1. Get orders to approve.
- 3.24.2. Get an order to approve.
- 3.24.3. Makes an approval decision for an order.
- 3.25. Orders

- 3.25.1. Get a order.
- 3.25.2. Place a order.
- 3.25.3. Get order history for user.
- 3.25.4. Get total number of orders.
- 3.25.5. Get a order.
- 3.25.6. Cancel an order.
- 3.26. Organizational Unit Customer Management

- 3.26.1. Registers a org customer
- 3.26.2. Gets the list of org customers for a specified base store
- 3.26.3. Get a org customer profile
- 3.26.4. Updates org customer profile
- 3.26.5. Gets the list of approvers for an specified org customer
- 3.26.6. Add an approver to an specific org customer
- 3.26.7. Deletes an approver from an specific org customer with the provided approverId
- 3.26.8. Gets the list of org user groups for a specified org customer
- 3.26.9. Add an org user group to an specific org customer
- 3.26.10. Deletes an org user group from an specific org customer with the provided orgUserGroupId
- 3.26.11. Gets the list of permissions for an org customer
- 3.26.12. Add a permission to an specific org customer
- 3.26.13. Deletes a permission from an specific org customer with the provided permissionId
- 3.27. Organizational Unit Management

- 3.27.1. Get available organizational unit nodes.
- 3.27.2. Add a role to a specific organizational customer
- 3.27.3. Remove a role from a specific organizational customer
- 3.27.4. Create a new organizational unit.
- 3.27.5. Get an organizational unit.
- 3.27.6. Update the organizational unit
- 3.27.7. Create a new organizational unit address
- 3.27.8. Get organizational unit addresses
- 3.27.9. Remove the organizational unit address.
- 3.27.10. Update the organizational unit address.
- 3.27.11. Get available parent units.
- 3.27.12. Get users who belongs to the organization unit.
- 3.27.13. Add an organizational unit dependent role to a specific organizational customer
- 3.27.14. Remove an organizational unit dependent role from a specific organizational customer.
- 3.27.15. Get available approval business processes.
- 3.27.16. Get the root organizational unit node.
- 3.28. Organizational Unit User Groups

- 3.28.1. Creates a new organizational unit user group
- 3.28.2. Gets the list of organizational unit user groups for a specified base store
- 3.28.3. Gets specific organizational unit user group details accessible for a specified base store based on user group code
- 3.28.4. Removes the organizational unit user group
- 3.28.5. Updates the organizational unit user group
- 3.28.6. Gets the list of order approval permissions for a specified organizational unit user group
- 3.28.7. Gets the list of organizational customers for a specified organizational unit user group
- 3.28.8. Add an organizational customer to a specific unit user group members
- 3.28.9. Removes all organizational customers in the organizational unit user group members
- 3.28.10. Remove an organizational customer from the organizational unit user group members
- 3.28.11. Add an order approval permission to a specific organizational unit user group
- 3.28.12. Remove an order approval permission from a specific organizational unit user group
- 3.29. Payment Details

- 3.29.1. Get customer’s credit card payment details list.
- 3.29.2. Get customer’s credit card payment details.
- 3.29.3. Updates existing customer’s credit card payment info.
- 3.29.4. Deletes customer’s credit card payment details.
- 3.29.5. Updates existing customer’s credit card payment details.
- 3.30. Payment Modes

- 3.30.1. Gets all available payment modes.
- 3.31. Product Configurator CPQ

- 3.31.1. Gets access data for using the configuration engine
- 3.32. Product Configurator CPQ Cart Integration

- 3.32.1. Adds a product configuration to the cart
- 3.32.2. Gets the configuration id of a cart entry
- 3.32.3. Updates the configuration of a cart entry
- 3.33. Product Configurator CPQ Order Integration

- 3.33.1. Gets a product configuration id of an order entry
- 3.34. Products

- 3.34.1. Get products added to the express update feed.
- 3.34.2. Get a list of products and additional data
- 3.34.3. Get a header with total number of products.
- 3.34.4. Get a list of available suggestions
- 3.34.5. Get product details.
- 3.34.6. Get a product reference
- 3.34.7. Creates a new customer review as an anonymous user.
- 3.34.8. Get reviews for a product
- 3.34.9. Get a product’s stock level.
- 3.34.10. Get header with a total number of product’s stock levels.
- 3.34.11. Get a product’s stock level for a store
- 3.35. Promotions

- 3.35.1. Get a list of promotions.
- 3.35.2. Get a promotion based on code
- 3.36. Replenishment Order

- 3.36.1. Gets the list of replenishment orders for a specified user.
- 3.36.2. Gets replenishment order for a specified user and replenishment order code.
- 3.36.3. Updates the replenishment order for a specified user and replenishment order code.
- 3.36.4. Gets replenishment order history.
- 3.37. Return Requests

- 3.37.1. Create an order return request.
- 3.37.2. Gets the user’s return requests history
- 3.37.3. Get the details of a return request.
- 3.37.4. Updates the order return request.
- 3.38. Save Cart

- 3.38.1. Explicitly clones a cart.
- 3.38.2. Flag a cart for deletion.
- 3.38.3. Restore a saved cart.
- 3.38.4. Explicitly saves a cart.
- 3.38.5. Get a saved cart.
- 3.39. Stores

- 3.39.1. Get a list of store locations
- 3.39.2. Get a header with the number of store locations.
- 3.39.3. Get a list of store locations for a given country
- 3.39.4. Get a list of store locations for a given country and region
- 3.39.5. Gets a store location count per country and regions
- 3.39.6. Get a store location
- 3.40. Users

- 3.40.1. Registers a customer
- 3.40.2. Get customer profile
- 3.40.3. Updates customer profile
- 3.40.4. Delete customer profile.
- 3.40.5. Updates customer profile
- 3.40.6. Get all customer groups of a customer.
- 3.40.7. Changes customer’s login name.
- 3.40.8. Changes customer’s password
- 3.41. Vouchers

- 3.41.1. Get a voucher based on code.
- 4. Definitions

- 4.1. Address
- 4.2. AddressList
- 4.3. AddressValidation
- 4.4. B2BApprovalProcess
- 4.5. B2BApprovalProcessList
- 4.6. B2BCostCenter
- 4.7. B2BCostCenterList
- 4.8. B2BCostCenterShallow
- 4.9. B2BPaymentType
- 4.10. B2BPaymentTypeData
- 4.11. B2BPaymentTypeList
- 4.12. B2BSelectionData
- 4.13. B2BUnit
- 4.14. B2BUnitNode
- 4.15. B2BUnitNodeList
- 4.16. BaseOption
- 4.17. BaseSite
- 4.18. BaseSiteList
- 4.19. BaseStore
- 4.20. Breadcrumb
- 4.21. Budget
- 4.22. BudgetList
- 4.23. BudgetShallow
- 4.24. CPQConfigurationEngineAccess
- 4.25. CPQOrderEntry
- 4.26. CPQProductConfiguration
- 4.27. CancellationRequestEntryInput
- 4.28. CancellationRequestEntryInputList
- 4.29. CardType
- 4.30. CardTypeList
- 4.31. Cart
- 4.32. CartList
- 4.33. CartModification
- 4.34. CartModificationList
- 4.35. Catalog
- 4.36. CatalogList
- 4.37. CatalogVersion
- 4.38. Category
- 4.39. CategoryHierarchy
- 4.40. Classification
- 4.41. ConfigurationInfo
- 4.42. Consent
- 4.43. ConsentTemplate
- 4.44. ConsentTemplateList
- 4.45. Consignment
- 4.46. ConsignmentEntry
- 4.47. Country
- 4.48. CountryList
- 4.49. Currency
- 4.50. CurrencyList
- 4.51. DeliveryMode
- 4.52. DeliveryModeList
- 4.53. DeliveryOrderEntryGroup
- 4.54. Facet
- 4.55. FacetValue
- 4.56. Feature
- 4.57. FeatureUnit
- 4.58. FeatureValue
- 4.59. FutureStock
- 4.60. GeoPoint
- 4.61. Image
- 4.62. Language
- 4.63. LanguageList
- 4.64. MemberList
- 4.65. OpeningSchedule
- 4.66. Order
- 4.67. OrderApproval
- 4.68. OrderApprovalDecision
- 4.69. OrderApprovalList
- 4.70. OrderApprovalPermission
- 4.71. OrderApprovalPermissionList
- 4.72. OrderApprovalPermissionResult
- 4.73. OrderApprovalPermissionType
- 4.74. OrderApprovalPermissionTypeList
- 4.75. OrderApprovalRecord
- 4.76. OrderEntry
- 4.77. OrderEntryList
- 4.78. OrderHistory
- 4.79. OrderHistoryList
- 4.80. OrderStatusUpdateElement
- 4.81. OrderStatusUpdateElementList
- 4.82. OrgCustomerCreation
- 4.83. OrgCustomerModification
- 4.84. OrgUnitUserGroup
- 4.85. OrgUnitUserGroupList
- 4.86. OrgUnitUserList
- 4.87. PaymentDetails
- 4.88. PaymentDetailsList
- 4.89. PaymentMode
- 4.90. PaymentModeList
- 4.91. PickupOrderEntryGroup
- 4.92. PointOfService
- 4.93. PointOfServiceList
- 4.94. PointOfServiceStock
- 4.95. Price
- 4.96. PriceRange
- 4.97. Principal
- 4.98. Product
- 4.99. ProductExpressUpdateElement
- 4.100. ProductExpressUpdateElementList
- 4.101. ProductList
- 4.102. ProductReference
- 4.103. ProductReferenceList
- 4.104. ProductSearchPage
- 4.105. Promotion
- 4.106. PromotionList
- 4.107. PromotionOrderEntryConsumed
- 4.108. PromotionRestriction
- 4.109. PromotionResult
- 4.110. PromotionResultList
- 4.111. Region
- 4.112. RegionList
- 4.113. ReplenishmentOrder
- 4.114. ReplenishmentOrderList
- 4.115. ResetPassword
- 4.116. ReturnRequest
- 4.117. ReturnRequestEntry
- 4.118. ReturnRequestEntryInput
- 4.119. ReturnRequestEntryInputList
- 4.120. ReturnRequestList
- 4.121. ReturnRequestModification
- 4.122. Review
- 4.123. ReviewList
- 4.124. SaveCartResult
- 4.125. ScheduleReplenishmentForm
- 4.126. SearchQuery
- 4.127. SearchState
- 4.128. Sort
- 4.129. SpecialOpeningDay
- 4.130. SpellingSuggestion
- 4.131. StatusSummary
- 4.132. Stock
- 4.133. StoreCount
- 4.134. StoreCountList
- 4.135. StoreFinderSearchPage
- 4.136. StoreFinderStockSearchPage
- 4.137. Suggestion
- 4.138. SuggestionList
- 4.139. Time
- 4.140. Title
- 4.141. TitleList
- 4.142. Trigger
- 4.143. User
- 4.144. UserGroup
- 4.145. UserGroupList
- 4.146. UserSignUp
- 4.147. VariantCategory
- 4.148. VariantMatrixElement
- 4.149. VariantOption
- 4.150. VariantOptionQualifier
- 4.151. VariantValueCategory
- 4.152. Voucher
- 4.153. VoucherList
- 4.154. WeekdayOpeningDay
- 4.155. deprecatedPagination
- 4.156. error
- 4.157. errorList

## 1. Overview

These services manage all of the common commerce functionality, and also include customizations from installed AddOns. The implementing extension is called commercewebservices.

### 1.1. Version information

Version : 2.0

### 1.2. License information

License : Use of this file is subject to the terms of your agreement with SAP SE or its affiliates respecting the use of the SAP product for which this file relates. Terms of service : null

### 1.3. URI scheme

Host : hostname BasePath : /occ/v2

### 1.4. Tags

- Address : Address Controller
- B2B Carts : B 2 B Carts Controller
- B2B Categories : B 2 B Categories Controller
- B2B Cost Centers : B 2 B Cost Centers Controller
- B2B Miscs : B 2 B Miscs Controller
- B2B Orders : B 2 B Orders Controller
- B2B Products : B 2 B Products Controller
- B2B Users : B 2 B Users Controller
- Base Sites : Base Sites Controller
- Base Stores : Base Stores Controller
- Budget Management : Budget Management Controller
- Carts : Carts Controller
- Catalogs : Catalogs Controller
- Consents : Consents Controller
- Countries : Countries Controller
- Customer Groups : Customer Groups Controller
- Export : Export Controller
- Feeds : Feeds Controller
- Forgotten Passwords : Forgotten Passwords Controller
- Login Notification : Login Notification Controller
- Miscs : Miscs Controller
- Order Approval Permission Types : Order Approval Permission Types Controller
- Order Approval Permissions : Order Approval Permissions Controller
- Order Approvals : Order Approvals Controller
- Orders : Orders Controller
- Organizational Unit Customer Management : Org Customer Management Controller
- Organizational Unit Management : Org Units Controller
- Organizational Unit User Groups : Org Unit User Groups Controller
- Payment Details : Payment Details Controller
- Payment Modes : Payment Modes Controller
- Product Configurator CPQ : Product Configurator CPQ Access Controller
- Product Configurator CPQ Cart Integration : Product Configurator CPQ Cart Integration Controller
- Product Configurator CPQ Order Integration : Product Configurator CPQ Order Integration Controller
- Products : Products Controller
- Promotions : Promotions Controller
- Replenishment Order : Replenishment Order Controller
- Return Requests : Order Returns Controller
- Save Cart : Save Cart Controller
- Stores : Stores Controller
- Users : Users Controller
- Vouchers : Vouchers Controller

### 1.5. Produces

- `application/xml`
- `application/json`

## 2. Security

### 2.1. oauth2_Password

Type : oauth2 Flow : password Token URL : https://{oauth2_url}/authorizationserver/oauth/token

| Name |
| --- |
| basic |

### 2.2. oauth2_client_credentials

Type : oauth2 Flow : application Token URL : https://{oauth2_url}/authorizationserver/oauth/token

| Name |
| --- |
| extended |

## 3. Resources

### 3.1. Address

Address Controller

#### 3.1.1. Creates a new address.

```
POST /{baseSiteId}/users/{userId}/addresses
```

##### Description

Creates a new address.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | address required | Address object. | Address | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 201 | Created | Address |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/xml`
- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.2. Get customer’s addresses

```
GET /{baseSiteId}/users/{userId}/addresses
```

##### Description

Returns customer’s addresses.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | AddressList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.3. Verifies address.

```
POST /{baseSiteId}/users/{userId}/addresses/verification
```

##### Description

Verifies address.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | address required | Address object. | Address | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | AddressValidation |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/xml`
- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.4. Get info about address

```
GET /{baseSiteId}/users/{userId}/addresses/{addressId}
```

##### Description

Returns detailed information about address with a given id.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | addressId required | Address identifier. | string | |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Address |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.5. Updates the address

```
PUT /{baseSiteId}/users/{userId}/addresses/{addressId}
```

##### Description

Updates the address. Attributes not provided in the request will be defined again (set to null or default).

##### Parameters

| Type | Name | Description | Schema |
| --- | --- | --- | --- |
| Path | addressId required | Address identifier. | string |
| Path | baseSiteId required | Base site identifier | string |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string |
| Body | address required | Address object. | Address |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | No Content |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/xml`
- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.6. Delete customer’s address.

```
DELETE /{baseSiteId}/users/{userId}/addresses/{addressId}
```

##### Description

Removes customer’s address.

| Type | Name | Description | Schema |
| --- | --- | --- | --- |
| Path | addressId required | Address identifier. | string |
| Path | baseSiteId required | Base site identifier | string |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | No Content |
| 204 | No Content | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.1.7. Updates the address

```
PATCH /{baseSiteId}/users/{userId}/addresses/{addressId}
```

##### Description

Updates the address. Only attributes provided in the request body will be changed.

| Type | Name | Description | Schema |
| --- | --- | --- | --- |
| Path | addressId required | Address identifier. | string |
| Path | baseSiteId required | Base site identifier | string |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string |
| Body | address required | Address object | Address |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | No Content |
| 204 | No Content | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |

##### Consumes

- `application/xml`
- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.2. B2B Carts

B 2 B Carts Controller

#### 3.2.1. Sets the delivery address for the checkout cart.

```
PUT /{baseSiteId}/orgUsers/{userId}/carts/{cartId}/addresses/delivery
```

##### Description

Sets the delivery address for the checkout cart.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | addressId required | The id of the address. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Cart |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.2.2. Adds more quantity to the cart of specific products

```
POST /{baseSiteId}/orgUsers/{userId}/carts/{cartId}/entries/
```

##### Description

Updates the details of specified products in the cart, based either on the product code or the entryNumber.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | entries optional | List of entries containing the amount to add and the product code or the entryNumber. | OrderEntryList | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | CartModificationList |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.2.3. Updates the quantity for specific products in the cart

```
PUT /{baseSiteId}/orgUsers/{userId}/carts/{cartId}/entries/
```

##### Description

Creates the specified products in the cart, or overwrites the details of existing products in the cart, based either on the product code or the entryNumber. For existing products, attributes not provided in the request body will be defined again (set to null or default).

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | entries optional | List of entries containing the amount to add and the product code or the entryNumber. | OrderEntryList | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | CartModificationList |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.2.4. Gets the current cart.

```
GET /{baseSiteId}/users/{userId}/carts/current
```

##### Description

Gets the current cart.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Cart |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.2.5. Sets the cost center for the checkout cart.

```
PUT /{baseSiteId}/users/{userId}/carts/{cartId}/costcenter
```

##### Description

Sets the cost center for the checkout cart.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | costCenterId required | The id of the cost center. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Cart |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.2.6. Set the payment type for the checkout cart

```
PUT /{baseSiteId}/users/{userId}/carts/{cartId}/paymenttype
```

##### Description

Sets the payment type for the checkout cart. If the purchaseOrderNumber is not null, the purchaseOrderNumber is also assigned to the cart.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | paymentType required | Payment type choice (between card and account). | string | |
| Query | purchaseOrderNumber optional | Purchase order number to assign to the checkout cart. | string | |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Cart |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.3. B2B Categories

#### 3.3.1. Gets a list of products under a specific category

```
GET /{baseSiteId}/categories/{categoryId}/products
```

Returns a list of products in the specified category.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | categoryId required | The category ID | string | |
| Query | currentPage optional | The current result page requested. | integer(int32) | `"0"` |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | pageSize optional | The number of results returned per page. | integer(int32) | `"20"` |
| Query | query optional | Serialized query in format: freeTextSearch: sort: facetKey1: facetValue1: facetKey2: facetValue2 | string | |
| Query | sort optional | Sorting method applied to the display search results. | string | |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | ProductSearchPage |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.4. B2B Cost Centers

B 2 B Cost Centers Controller

#### 3.4.1. Create a new cost center.

```
POST /{baseSiteId}/costcenters
```

##### Description

Creates a new cost center.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | costCenter required | Cost center object. | B2BCostCenter | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 201 | Created | B2BCostCenter |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.2. Get active cost centers.

```
GET /{baseSiteId}/costcenters
```

##### Description

Returns the list of all active cost centers.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BCostCenterList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.3. Get a cost center.

```
GET /{baseSiteId}/costcenters/{costCenterCode}
```

##### Description

Returns a specific cost center based on specific code. The response contains detailed cost center information.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | costCenterCode required | Cost center identifier. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BCostCenter |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.4. Update a cost center.

```
PATCH /{baseSiteId}/costcenters/{costCenterCode}
```

##### Description

Updates a cost center. Only attributes provided in the request body will be changed.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | costCenterCode required | Cost center identifier. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Body | costCenter required | Cost center object. | B2BCostCenter | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BCostCenter |
| 204 | No Content | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |

##### Consumes

- `application/json`

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.5. Add a budget to a specific cost center.

```
POST /{baseSiteId}/costcenters/{costCenterCode}/budgets
```

##### Description

Adds a budget to a specific cost center.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | costCenterCode required | Identifier of the cost center to which the budget will be added. | string | |
| Query | budgetCode required | The budget which will be added to a specific cost center. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BSelectionData |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.6. Get all budgets and select budgets which belong to a specific cost center.

```
GET /{baseSiteId}/costcenters/{costCenterCode}/budgets
```

##### Description

Returns the list of all budgets, where those budgets, which belong to a specific cost center, are selected.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | costCenterCode required | Cost center identifier. | string | |
| Query | currentPage optional | The current result page requested. | integer(int32) | `"0"` |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | pageSize optional | The number of results returned per page. | integer(int32) | `"20"` |
| Query | sort optional | Sorting method applied to the return results. | string | |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | BudgetList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.7. Remove a budget from a specific cost center.

```
DELETE /{baseSiteId}/costcenters/{costCenterCode}/budgets/{budgetCode}
```

##### Description

Removes a budget from a specific cost center.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | budgetCode required | The budget which will be removed from a specific cost center. | string | |
| Path | costCenterCode required | Identifier of the cost center from which the budget will be removed. | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BSelectionData |
| 204 | No Content | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.4.8. Get cost centers.

```
GET /{baseSiteId}/costcentersall
```

##### Description

Returns the list of all cost centers.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Query | currentPage optional | The current result page requested. | integer(int32) | `"0"` |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | pageSize optional | The number of results returned per page. | integer(int32) | `"20"` |
| Query | sort optional | Sorting method applied to the return results. | string | |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BCostCenterList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.5. B2B Miscs

#### 3.5.1. Returns a list of the available payment types.

```
GET /{baseSiteId}/paymenttypes
```

##### Description

Returns a list of the available payment types in the B2B checkout process.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | B2BPaymentTypeList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.6. B2B Orders

B 2 B Orders Controller

#### 3.6.1. Create a cart based on a previous order

```
POST /{baseSiteId}/orgUsers/{userId}/cartFromOrder
```

##### Description

Returns a list of modification applied to the new cart compared to original. e.g lower quantity was added

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. | enum (BASIC, DEFAULT, FULL) | `"DEFAULT"` |
| Query | orderCode required | The order code | string | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 201 | Created | CartModificationList |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.6.2. Places a B2B Order.

```
POST /{baseSiteId}/orgUsers/{userId}/orders
```

##### Description

Places a B2B Order. By default the payment type is ACCOUNT. Please set payment type to CARD if placing an order using credit card.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | termsChecked required | Whether terms were accepted or not. | boolean | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Order |
| 201 | Created | No Content |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

#### 3.6.3. Creates an Order and schedules Replenishment.

```
POST /{baseSiteId}/orgUsers/{userId}/replenishmentOrders
```

##### Description

Creates an Order and schedules Replenishment. By default the payment type is ACCOUNT. Please set payment type to CARD if placing an order using credit card.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | cartId required | Cart identifier: cart code for logged in user, cart guid for anonymous user, 'current' for the last modified cart | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |
| Query | termsChecked required | Whether terms were accepted or not. | boolean | |
| Body | scheduleReplenishmentForm required | Schedule replenishment form object. | ScheduleReplenishmentForm | |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 201 | Created | ReplenishmentOrder |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Consumes

- `application/json`

##### Produces

- `application/json`

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.7. B2B Products

#### 3.7.1. Returns a product.

```
GET /{baseSiteId}/orgProducts/{productCode}
```

##### Description

Returns a product, based on the specified product code.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | productCode required | The product code | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | Product |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.8. B2B Users

B 2 B Users Controller

#### 3.8.1. Get a B2B user profile

```
GET /{baseSiteId}/orgUsers/{userId}
```

##### Description

Returns a B2B user profile.

##### Parameters

| Type | Name | Description | Schema | Default |
| --- | --- | --- | --- | --- |
| Path | baseSiteId required | Base site identifier | string | |
| Path | userId required | User identifier or one of the literals : 'current' for currently authenticated user, 'anonymous' for anonymous user | string | |
| Query | fields optional | Response configuration. This is the list of fields that should be returned in the response body. Examples: BASIC, DEFAULT, FULL | string | `"DEFAULT"` |

##### Responses

| HTTP Code | Description | Schema |
| --- | --- | --- |
| 200 | OK | User |
| 401 | Unauthorized | No Content |
| 403 | Forbidden | No Content |
| 404 | Not Found | No Content |

##### Security

| Type | Name |
| --- | --- |
| oauth2 | oauth2_Password |
| oauth2 | oauth2_client_credentials |

### 3.9. Base Sites

Base Sites Controller

#### 3.9.1. Get all base sites.

```
GET /basesites
```

##### Description

Get all base sites with corresponding base s
