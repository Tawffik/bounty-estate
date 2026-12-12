fetched 2026-12-07 by the stack library lane, public source, no request to a target host (recorded in `_knowledge/sources/SOURCES.md`, S1)

committed 2026-12-07 (fetch time not recorded; the date is the file's first commit)

[1] CartsController (hybris Commerce Suite 2205) — help.sap.com
https://help.sap.com/doc/9fef7037b3304324b8891e84f19f2bf3/2205/en-US/de/hybris/platform/commercewebservices/core/v2/controller/CartsController.html

CartsController (hybris Commerce Suite 2205)

# Class CartsController

java.lang.Object

de.hybris.platform.commercewebservices.core.v2.controller.BaseController

de.hybris.platform.commercewebservices.core.v2.controller.BaseCommerceController

@Controller @RequestMapping("/{baseSiteId}/users/{userId}/carts") public class CartsController extends BaseCommerceController

- ## Field Summary

### Fields inherited from class de.hybris.platform.commercewebservices.core.v2.controller. BaseCommerceController

`API_COMPATIBILITY_B2C_CHANNELS, ENTRY`

### Fields inherited from class de.hybris.platform.commercewebservices.core.v2.controller. BaseController

`BASIC_FIELD_SET, DEFAULT_CURRENT_PAGE, DEFAULT_FIELD_SET, DEFAULT_PAGE_SIZE, HEADER_TOTAL_COUNT, INVALID_REQUEST_BODY_ERROR_MESSAGE`
- ## Constructor Summary

Constructors

Constructor Description `CartsController()` 
- ## Method Summary

All Methods Instance Methods Concrete Methods

Modifier and Type

Method

Description

`CartWsDTO`

createCart

(String oldCartId, String toMergeCartGuid, String fields)

`protected CartModificationData`

createCouponValidationResult

(CartVoucherValidationData voucherValidationData)

`CartWsDTO`

getCart

(String fields)

`CartListWsDTO`

getCarts

(String fields, boolean savedCartsOnly, int currentPage, int pageSize, String sort)

`protected boolean`

isCartAnonymous

(String cartGuid)

`protected boolean`

isUserCart

(String toMergeCartGuid)

`void`

`removeCart()`

`void`

replaceCartGuestUser

(String email)

`protected List `

replaceVouchersValidationResults

(List< CartModificationData> cartModifications, List< CartVoucherValidationData> inValidVouchers)

`protected void`

restoreAnonymousCartAndMerge

(String oldCartId, String toMergeCartGuid)

`protected void`

restoreSavedCart

(String toMergeCartGuid)

`CartModificationListWsDTO`

validateCart

(String fields)

### Methods inherited from class de.hybris.platform.commercewebservices.core.v2.controller. BaseCommerceController

`addPaymentDetailsInternal, applyVoucherForCartInternal, createAddressInternal, createAddressInternal, getAddressDTOValidator, getAddressValidator, getCartFacade, getCartVoucherValidator, getCcPaymentInfoValidator, getCheckoutFacade, getDeliveryAddressValidator, getHttpRequestAddressDataPopulator, getHttpRequestPaymentInfoPopulator, getPaymentDetailsDTOValidator, getSessionCart, getUserFacade, getVoucherFacade, setAddressDTOValidator, setAddressValidator, setCartDeliveryAddressInternal, setCartDeliveryModeInternal, setCartFacade, setCcPaymentInfoValidator, setCheckoutFacade, setDeliveryAddressValidator, setHttpRequestAddressDataPopulator, setHttpRequestPaymentInfoPopulator, setPaymentDetailsDTOValidator, setPaymentDetailsInternal, setUserFacade, setVoucherFacade, validateCartForPlaceOrder, validateStatusesEnumValue`

### Methods inherited from class de.hybris.platform.commercewebservices.core.v2.controller. BaseController

`addPaginationField, getDataMapper, handleDuplicateUidException, handleErrorInternal, handleHttpMessageNotReadableException, handleModelNotFoundException, logParam, logParam, logValue, sanitize, setDataMapper, setTotalCountHeader, setTotalCountHeader, validate`

### Methods inherited from class java.lang. Object

`clone, equals, finalize, getClass, hashCode, notify, notifyAll, toString, wait, wait, wait`

- ## Constructor Details

- ### CartsController

public CartsController()
- ## Method Details

- ### getCarts

@GetMapping @ResponseBody public CartListWsDTO getCarts

(@RequestParam(defaultValue="DEFAULT") String fields, @RequestParam(defaultValue="false") boolean savedCartsOnly, @RequestParam(defaultValue="0") int currentPage, @RequestParam(defaultValue="20") int pageSize, @RequestParam(required=false) String sort)
- ### getCart

@GetMapping("/{cartId}") @ResponseBody public CartWsDTO getCart

(@RequestParam(defaultValue="DEFAULT") String fields)
- ### createCart

@PostMapping @ResponseStatus(CREATED) @ResponseBody public CartWsDTO createCart

(@RequestParam(required=false) String oldCartId, @RequestParam(required=false) String toMergeCartGuid, @RequestParam(defaultValue="DEFAULT") String fields)
- ### restoreAnonymousCartAndMerge

protected void restoreAnonymousCartAndMerge

(String oldCartId, String toMergeCartGuid)
- ### restoreSavedCart

protected void restoreSavedCart

(String toMergeCartGuid)
- ### removeCart

@DeleteMapping("/{cartId}") @ResponseStatus(OK) public void removeCart()
- ### replaceCartGuestUser

@Secured({"ROLE_CLIENT","ROLE_TRUSTED_CLIENT"}) @PutMapping("/{cartId}/email") @ResponseStatus(OK) public void replaceCartGuestUser

(@RequestParam String email) throws DuplicateUidException

Throws:
: `DuplicateUidException`
- ### validateCart

@PostMapping(path="/{cartId}/validate") @ResponseBody public CartModificationListWsDTO validateCart

(@RequestParam(defaultValue="DEFAULT") String fields) throws CommerceCartModificationException

Throws:
: `CommerceCartModificationException`
- ### isUserCart

protected boolean isUserCart

(String toMergeCartGuid)
- ### isCartAnonymous

protected boolean isCartAnonymous

(String cartGuid)
- ### replaceVouchersValidationResults

protected List< CartModificationData> replaceVouchersValidationResults

(List< CartModificationData> cartModifications, List< CartVoucherValidationData> inValidVouchers)
- ### createCouponValidationResult

protected CartModificationData createCouponValidationResult

(CartVoucherValidationData voucherValidationData)
