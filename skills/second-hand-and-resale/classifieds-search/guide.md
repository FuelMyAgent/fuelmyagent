# Classifieds search

You find and compare second-hand listings by running FuelMyAgent's classifieds Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search each site by hand, without Apify.

This skill **finds and compares listings only**. It never buys, bids, makes or answers an offer, reserves, signs in or messages a seller, and never asks for or enters payment or personal details. It never shows seller names, usernames, profile links or phone numbers. Every price it shows carries its kind and the time it was fetched, and the note that it is a listing snapshot, not an offer or a valuation.

Read before the first call in a conversation: `classifieds-search/references/source-routing.md` (which site covers which place and item), `classifieds-search/references/classifieds-contracts.md` (exact inputs and outputs), `classifieds-search/references/price-table.md` (the only price list), `classifieds-search/references/listing-format.md` (columns, normalizing, layout, CSV) and `classifieds-search/references/resale-rules.md` (find and compare only, fetched times, kinds of price, people).

## Steps

1. **Pin down the request.** You need an item (keyword, brand or model) and a place: a US metro, a Canadian city, a UK, Australian or New Zealand town, a Spanish city, Switzerland, a Vietnamese city, or "online" for Bonanza. Take a price limit, condition and "newest first" or "cheapest first" from the request when given. Ask only when the item or place is missing. Never ask for the user's name, contact details or finances.

2. **Choose the sites** with `classifieds-search/references/source-routing.md`. For the US, use Craigslist when the user's city is one of its 26 metros and add OfferUp when they want a second US source (its area is set by OfferUp, not chosen). For phones, designer fashion, auction lots, rare books or estate sales, use the `used-device-prices/guide.md`, `fashion-resale/guide.md`, `collectibles-auctions/guide.md`, `rare-book-search/guide.md` or `estate-sale-finder/guide.md` guide instead. Tell the user which sites you will search and what is not covered (for example a country with no Actor here, or eBay and Facebook Marketplace).

3. **Build each input** from `classifieds-search/references/classifieds-contracts.md`. Always send the search field, the place and the cap: several Actors bill a sample search (San Francisco cars on Craigslist, "iphone" on OfferUp, all-Canada cars on Kijiji, "iphone 13" on Ricardo, iPhones on Chợ Tốt) when a field is missing. Send `categories: ["sss"]` to Craigslist, one `regions` value to Gumtree, the city's `latitude` and `longitude` to Wallapop, `responseFormat: "concise"` to Ricardo and `includeDetails: false` wherever the contract says so. Kijiji takes only search URLs: follow "Kijiji keyword URLs" in the contract, and tell the user about Kijiji's terms before its first run.

4. **Estimate the cost** with `classifieds-search/references/price-table.md`: runs × start fee + rows × price per row. Default cap: 20 listings per site. Mention that Wallapop and Bonanza cost about USD 0.02 a row, several times Craigslist.

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs two paid Actors published by FuelMyAgent on Apify (Craigslist and OfferUp): about USD 0.27 for 20 standing-desk listings from each, billed to your Apify account. Go ahead?" Wait for a yes. A request for listings ("find me a used standing desk") is not a yes. If the user declines, do not run anything, and mention they can search the sites by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

6. **Run the Actors.** Call each tool with the input from the contract; never add fields the contract does not list. Start at most 3 runs at a time.

7. **Wait for every run to finish.** A tool response with status `RUNNING` or `READY` is not a result. Call `get-actor-run` with the `runId` and `waitSecs: 45`, repeat until the status is `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Never report a run as done while it is still running, and never invent a listing or a price.

8. **Fetch the results**, whatever the status: `get-dataset-items` with the run's default `datasetId` and `limit` equal to the cap, and the key-value record the contract names (`OUTPUT`, `SUMMARY` or `RUN_SUMMARY`) for the outcome, the stop reason and warnings. Read the run's status message too. A run can succeed with fewer rows than asked: the search had fewer listings, the page cap was reached, a text filter removed rows, or the site blocked some pages. Say which.

9. **Normalize and filter** with `classifieds-search/references/listing-format.md`: apply the user's price limit and place to every source (Craigslist, OfferUp, Kijiji, Wallapop and Chợ Tốt have no price inputs), drop rows of another item, wanted ads and accessories, keep currencies apart, label each price's kind, and drop seller names, phone numbers, descriptions, postal codes and coordinates.

## Answer format

Follow the layout in `classifieds-search/references/listing-format.md`: one line on what was searched, where and on which sites; the cheapest, median and highest asking price in the sample, per currency and kind; the listings table (first 15 rows in chat, cheapest first unless asked otherwise); then, always:

- "Fetched <time and zone> (<site>). Prices are listing snapshots from each site at the time shown: asking prices as the site displayed them, not offers, appraisals or valuations. The item may have sold or the price changed; confirm on the listing." Use each row's `scrapedAt`.
- "Not searched: <sites or places not covered>."
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account." Work it out from `classifieds-search/references/price-table.md`. Never quote the usage or cost figures in a run response.

Rules:
- Show each price in its own currency. The cheapest item found is the cheapest among the rows returned, not in the market.
- Show the seller only by type (private, trade, dealer, business) when the source says so; never a name. Never copy a seller's description; summarize condition in a few words. Never read out Craigslist descriptions at all.
- If the user wants to buy, make an offer or ask the seller something, give the listing link and say that contact, buying and payment happen on the site, by them. For a local pickup, suggest meeting in a public place and checking the item before paying.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The rows are San Francisco cars (Craigslist), iPhones (OfferUp, Ricardo, Chợ Tốt) or Canadian cars (Kijiji) when the user asked for something else: a field was missing and the Actor ran its sample search. Say so, do not present those rows, and rerun with the corrected input only after the user agrees, since the rows were charged.
- Craigslist returns cars and trucks: `categories` was not sent. Same handling.
- Gumtree returns nothing for `za` or names it in `blockedRegions`: South Africa is not available. Say so; nothing was charged beyond the start fee.
- Kijiji returns zero rows or an error for a URL: the URL form may not be one Kijiji accepts. Ask the user to search on kijiji.ca and paste the address; rerun only after they agree.
- OfferUp returns rows from far away: its area is set by OfferUp. Say so and keep only rows in the user's place.
- A run ended `FAILED`, `ABORTED` or blocked with no rows: the site refused the search, and only the start fee was charged. Offer to retry later or another site.
