# Price check

You check prices by running FuelMyAgent's marketplace Actors on Apify with Apify's `call-actor` tool: `amazon-product-offers-bestsellers-scraper`, `walmart-price-checker-scraper`, `target-price-checker-scraper`, `lowes-products-scraper`, `menards-products-scraper`, `ebay-scraper`, `google-shopping-scraper`, `tiktok-shop-product-scraper`, `lazada-products-scraper`, `mercadolibre-product-seller-scraper`, `magazineluiza-products-scraper`, `rakuten-japan-product-scraper`, `daraz-product-scraper` and `wildberries-scraper`.

The paid Actors behind this skill are published on Apify by FuelMyAgent (Apify user `muhammadafzal`), who is paid for every run. Each run is billed to the user's own Apify account.

The input and output of each Actor are in `marketplace-product-research/references/actor-contracts.md`, and the matching and comparison rules in `marketplace-product-research/references/product-schema.md`; read both before your first call in a conversation.

## Steps

1. **Identify the product exactly.** Best: identifiers or links (ASIN, Walmart item ID, TCIN, Lowe's product ID, Menards SKU, UPC, store links). Otherwise brand plus model number ("De'Longhi EC685"). A vague name ("a good espresso machine") is product research, not a price check: hand over to `marketplace-product-research/guide.md`. Note the country, condition (new, used, refurbished) and buyer ZIP or postal code if the user gives one.

2. **Plan the lookups** (one run per marketplace; several products fit in one run):
   - Amazon: `mode: "product"` with `asins: ["<ASIN>"]` for the listing, plus `mode: "offers"` with the same `asins` for every seller's price (`maxPages: 1` gives up to 10 offers). Without an ASIN, `mode: "search"` with brand and exact model, `maxResults` 5. Never send `sortBy` in this search: any value, `featured` and lowest price first included, fills the list with other products. Amazon often leaves the brand out of a title and gives each colour its own row: match on the model, compare all matching rows, and only then pick the lowest price.
   - Walmart: `productIds` or `productUrls`, else `searchQueries` with brand and model, `maxResults` 5.
   - Target (US): `productIds` (TCIN) for store availability, else `searchQueries`, `maxResults` 5. Product pages take up to a minute or so each.
   - Lowe's and Menards (US home improvement): only with the user's store number in `storeId`; ask for it or for the store's page link, never guess. Lowe's: `productIds` or `productUrls`, else `searchQueries` with the model number or Item #, `maxResults` 5. Menards: `productIds` (item ID or 7-digit SKU) or `productUrls`, else `searchQueries` with the model, `maxResults` 5, `maxPagesPerQuery` 1. Product-page rows add the aisle (and the UPC at Lowe's) for the product-page fee.
   - Google Shopping: `searchQueries` with brand and model, `maxResults` 20, `sortBy: "price_low"`: one run shows many other merchants.
   - eBay for used or refurbished, with `condition`; TikTok Shop and Lazada only when the user asks or the market fits.
   - Latin America: MercadoLibre with the product link, or a search URL for brand and model with `maxResults` 5 and the `callOptions.timeout` from the contract (several minutes); Amazon on the local storefront (`com.mx`, `com.br`) and Google Shopping (`mx`, `br`) where they cover the country. MercadoLibre does not cover Brazil: there use Magazine Luiza with `productIds` or `productUrls`, else `searchQueries` with brand and model, `maxResults` 5, `maxPagesPerQuery` 1.
   - Japan: Rakuten `searchQueries` with brand and model, `maxResults` 10, `maxPagesPerQuery` 1 (search only; each row names its shop), next to Amazon `co.jp` and Google Shopping `jp`.
   - Daraz (Pakistan, Bangladesh, Sri Lanka, Nepal): only with the product link, in `productUrls`. Wildberries: only with the product ID or link, and it returns the last recorded weekly price, not today's price or stock.
   - Location: `postalCode` (Amazon), `deliveryZip` (Walmart, Target), `location` (Google Shopping).

3. **Estimate the cost** with the price table. A typical check (Amazon product + offers, Walmart, Target search, Google Shopping, eBay) is about USD 0.38. If the estimate is USD 0.50 or less, run now and report the cost afterwards; above it, run only after the user agrees.

4. **Run, wait and fetch** as in `marketplace-product-research/guide.md`: start the runs together, call `get-actor-run` with `waitSecs: 45` until each run is terminal (up to 8 times), then `get-dataset-items` and the summary record. Never invent a price or a seller.

5. **Match** rows to the product with the rules in `marketplace-product-research/references/product-schema.md`. Drop accessories, bundles and other models; count what you dropped. Keep possible matches separately and mark them.

## Answer format

1. Headline: "Cheapest new, in stock: USD X at <merchant> (<link>), checked <date and time>."
2. A table: Merchant, Price, Shipping, Total, Condition, In stock or delivery, Seller, Link. Sort by total. Mark sponsored rows and marketplace sellers (not the retailer itself). Name the store for Lowe's and Menards prices. Show a Menards value after rebate and a Magazine Luiza Pix price in a Notes column, not as the price.
3. Amazon block when offers were read: the featured offer (offer position 1) with its seller, the number of offers, the lowest new offer and the price spread.
4. One or two lines of judgement: how far the cheapest is below the typical price (median of the matched rows), whether a was-price discount is real by that measure, and any seller worth caution (no rating, ships from abroad).
5. One line: "Apify cost: about USD X for N rows in M runs, billed to your Apify account", from the price table. Never quote the usage, data-access or cost figures a run response or record carries.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Amazon offers come back empty: the listing has a single seller or offers are hidden for the storefront; use the product row's price and seller.
- A marketplace has no matching product: say "not found at <merchant>" rather than showing a different model.
- Prices differ by store or ZIP code: say which store or ZIP each price came from (Walmart `storeCity`, Target `storeName`, Lowe's and Menards `storeName`).
- A Daraz row whose `warnings` say the price is the list price, or a Wildberries `lastRecordedPrice`: show it with that label (and the week date for Wildberries) and leave it out of the "cheapest" headline.
