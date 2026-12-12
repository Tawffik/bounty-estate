# X130 - Shop Minis changelog, January 2026: the product-list privacy field and the call that takes an id
fetched 2026-12-10 07:16 EET from https://shopify.dev/changelog/posts/shop-minis-january-2026-update

The vendor's own changelog entry that introduced the privacy controls on product lists, including a code sample
that calls the visibility mutation with the list's `id` and the list's current `name`. Fetched the same way as
X129: public page, HTTPS, tags removed, word splits left where the page wrapped a term. The page prints the sample
twice, once inline and once as a block, and both copies are kept. Nothing was sent to a Shopify host.

## Product List Privacy Controls

Product List Privacy Controls
 Partners can now control the visibility of user product lists with new privacy features:
 privacy Status field : Exposed on Product List type - check if a list is PUBLIC or PRIVATE .
 set Product List Visibility action : Toggle visibility of existing product lists.
 Privacy option in add Product List : Create public lists via optional privacy Status parameter.
 Copy 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 import { useProductListActions } from '@shopify/shop-minis-react' function MyComponent() { const { setProductListVisibility, addProductList } = useProductListActions() // Create a public list await addProductList({ name: 'My Wishlist', privacyStatus: 'PUBLIC' }) // Toggle existing list visibility await setProductListVisibility({ id: listId, name: listName, // Required to prevent data loss privacyStatus: 'PRIVATE' }) } import { useProductListActions } from '@shopify/shop-minis-react'
function MyComponent() {
 const { setProductListVisibility, addProductList } = useProductListActions()
 // Create a public list
 await addProductList({
 name: 'My Wishlist',
 privacyStatus: 'PUBLIC'
 })
 // Toggle existing list visibility
 await setProductListVisibility({
 id: listId,
 name: listName, // Required to prevent data loss
 privacyStatus: 'PRIVATE'
 })
