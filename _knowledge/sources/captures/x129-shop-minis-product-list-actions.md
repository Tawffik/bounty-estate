# X129 - Shop Minis `useProductListActions`: the product-list mutations a mini can call, and the id each takes
fetched 2026-12-10 07:16 EET from https://shopify.dev/docs/api/shop-minis/hooks/product/useproductlistactions

Vendor documentation for the hook that carries the product-list mutations. Read as a public page over HTTPS with a
browser user-agent; the page renders its body from a script, so the text below is the page's own words after tags
were removed, not a hand copy, and the tag strip leaves word splits in place (`privacy Status`, `set Product List
Visibility`) wherever the page wrapped a term in markup. Nothing was sent to a Shopify host to produce this capture.

## The actions, the id each takes, and the scopes they need

The useProductListActions hook provides mutation functions for managing product collections. The hook returns the following actions:
 addProductList() creates a new collection.
 removeProductList() deletes a collection.
 renameProductList() updates a collection name.
 setProductListVisibility() sets the visibility of a collection to PRIVATE or PUBLIC . Pass the collection id , its current name so that the name is preserved, and the new privacyStatus .
 addProductListItem() saves a product to a collection.
 removeProductListItem() removes a product from a collection.
 All actions automatically handle Shop app integration. Caution This hook requires adding the following scopes to the manifest file: product_list:write product_list_item:write For more details, see manifest.json . Caution : This hook requires adding the following scopes to the manifest file: product_list:write product_list_item:write For more details, see manifest.json . Anchor to useProductListActions use Product List Actions( ) Anchor to useProductListActions-returns Returns UseProductListActionsReturns UseProductListActionsReturns UseProductListActionsReturns UseProductListActionsReturns UseProductListActionsReturns addProductList Add a product list (params: AddProductListParams) => Promise<ProductList> addProductListItem Add a product to a product list (params: AddProductListItemParams) => Promise<void> removeProductList Remove a product list (params: RemoveProductListParams) => Promise<void> removeProductListItem Remove a product from a product list (params: RemoveProductListItemParams) => Promise<void> renameProductList Rename a product list (params: RenameProductListParams) => Promise<ProductList> setProductListVisibility Set the visibility (privacy status) of a product list (params: SetProductListVisibilityParams) => Promise<ProductList> AddProductListParams description A description of the product list. string name The name of the product list. string privacyStatus The privacy status of the product list. Defaults to 'PRIVATE'. ProductListPrivacyStatus ProductListPrivacyStatus 'PRIVATE' | 'PUBLIC' ProductList id string name string | null privacyStatus ProductListPrivacyStatus products Product[] publicId string | null
