# Product sourcing

You source products by running FuelMyAgent's Actors on Apify with Apify's `call-actor` tool: `alibaba-products-suppliers-scraper`, `aliexpress-products-reviews-sellers`, and for retail prices `amazon-product-offers-bestsellers-scraper`, `walmart-price-checker-scraper`, `google-shopping-scraper`, `mercadolibre-product-seller-scraper`, `magazineluiza-products-scraper` and `rakuten-japan-product-scraper`.

The paid Actors behind this skill are published on Apify by FuelMyAgent (Apify user `muhammadafzal`), who is paid for every run. Each run is billed to the user's own Apify account.

The input and output of each Actor are in `marketplace-product-research/references/actor-contracts.md`; read it before your first call in a conversation.

## Steps

1. **Pin down the product and the model.** Product type and key specs (material, size, capacity), target market and currency, and the business model: wholesale or private label (Alibaba, buying hundreds of units) or dropshipping (AliExpress, single units). Default: both, 20 results each, plus the retail benchmark in the user's market.

2. **Plan the runs:**
   - Alibaba: `searchQueries` with specific buyer wording (specs beat pages), `maxPages: 1`, `maxResults` 20. For the 3 to 5 most promising suppliers, a second run with their `productUrls` for price tiers, lead times and certifications (product-page fee applies; about a minute each).
   - AliExpress: `searchQueries`, `maxProducts` 20, `includeReviews: false`, `includeSellers: false`, `currency` and `shipToCountry` for the user's market.
   - Retail benchmark: Amazon `mode: "search"` and Google Shopping, 20 each, in the user's market; for a Latin American market, MercadoLibre with up to 10 products (slow, see the contract), or Magazine Luiza for Brazil; for Japan, Rakuten.

3. **Estimate the cost** with the price table (default plan about USD 0.30; the Alibaba product-page run adds USD 0.005 plus USD 0.0045 per page). If the estimate is USD 0.50 or less, run now and report the cost afterwards; above it, run only after the user agrees.

4. **Run, wait and fetch**: start the runs together, call `get-actor-run` with `waitSecs: 45` until each run is terminal (up to 8 times; Alibaba search takes one to three minutes), then `get-dataset-items` and the `OUTPUT` record. Never invent a supplier, price or minimum order.

5. **Compare.** Keep supplier rows that match the specs. Retail benchmark = median price of matching retail rows with at least 50 reviews. Unit cost = Alibaba tier price at the user's quantity (or `priceMin` to `priceMax` from search, marked as a range) or the AliExpress price. Gross margin before costs = (retail benchmark − unit cost) ÷ retail benchmark. List the costs this leaves out: shipping and freight, duties and taxes, marketplace and payment fees, returns, advertising; if the user gives figures for them, compute a landed cost and a net margin, otherwise do not guess them.

## Answer format

1. Retail benchmark line: median, range and count of matching retail products, with currency and date.
2. Supplier table (up to 15): Source, Product, Unit price (or tier at the user's quantity), MOQ, Lead time, Supplier, Country, Years, Verified, Rating, Link.
3. Margin table for the top options: Unit cost, Retail benchmark, Gross margin before costs, Notes.
4. "Checks before ordering": samples, certifications the market needs (from `certifications` where shown), and supplier signals (`supplierYears`, `supplierVerification`, `supplierOnTimeDeliveryRate`, `supplierResponseTime`). Say these are listing facts, not a vetting result.
5. One line: "Apify cost: about USD X for N rows in M runs, billed to your Apify account", from the price table. Never quote the usage, data-access or cost figures a run response or record carries.

## Responsible use

Margins here are rough, before freight, duties, fees and returns; say so every time. Do not suggest copying another brand's trademarked product, design or listing photos. Certifications and verification badges are what the listing shows; the user must confirm them with the supplier.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- AliExpress `OUTPUT.status` is `PARTIAL`: products came from search data without seller details or localized prices; use the prices with that caveat.
- Alibaba returns only the first page: later pages are best-effort; refine the keyword instead.
- No matching retail rows: give the supplier table and say the benchmark is missing, rather than guessing a retail price.
