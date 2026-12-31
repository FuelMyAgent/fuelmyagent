# Fair price check

You compare one vehicle's or machine's price with comparable listings by running FuelMyAgent's vehicle Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also compare listings by hand on each site, without Apify.

The result is **what comparable cars or machines were listed for, or reached at auction, in this sample, at the time shown**: not a valuation, appraisal, trade-in value or a price the user will get or pay. This skill never buys, bids, makes offers, signs in or contacts sellers, and never asks for or enters personal or payment details.

Read before the first call in a conversation: `fair-price-check/references/price-method.md` (comparables, minimum sample sizes, figures, layout), `used-car-search/references/source-routing.md`, `used-car-search/references/car-listing-contracts.md`, `car-auctions/references/auction-contracts.md` (for Cars & Bids), `equipment-prices/references/equipment-contracts.md` (for machines), `used-car-search/references/price-table.md` (the only price list), `used-car-search/references/listing-format.md` and `used-car-search/references/market-rules.md`.

## Steps

1. **Pin down the target.** You need make, model and year (trim helps), mileage or hours, and the country. A price the user is weighing (a listing or an offer) lets you say where it falls. A pasted listing link gives most of this; read the details from the user's words, and do not run an Actor just to read one listing unless the user agrees. Ask only for what is missing; never for names, contacts or finances.

2. **Plan the sample** with `fair-price-check/references/price-method.md` and the routing file. Our defaults:
   - **US car**: CARFAX 40 listings near the user's ZIP code (`maxPages: 2`) plus CarMax 20; for an enthusiast or collector car, also 20 Cars & Bids auctions of the model.
   - **European car**: AutoScout24 50 listings on autoscout24.com with the country's `cy=` code, `fregfrom`/`fregto` around the year and `kmfrom`/`kmto` around the mileage, sent as three URLs (`page=1`, `2`, `3`) in one run with `maxListings: 50` and `scrapeDetailPages: true`; if fewer than 50 come back, say so.
   - **New Zealand**: Trade Me 50 with `make`, `model`, `minYear`, `maxYear`, `listedAs: classifieds`, `condition: used`, `sortOrder: default`.
   - **Gulf or Egypt**: YallaMotor 50 (`maxPages: 3`) for the make and model in the user's city or country.
   - **Equipment in the US**: Rock & Dirt 40 (`maxPages: 3`) from a category or filtered URL; add Machinery Trader 20 as a second source when the user wants more rows. **Europe**: MachineryZone 20 from a category or model URL. **Industrial machinery**: Machineseeker 50 by model keyword (`maxPages: 2`).
   Never mix countries, currencies, or new and used.

3. **Build each input** from the contracts, with the search field and the cap always sent; filter on the site and paste the URL when a contract has no input for a needed filter.

4. **Estimate the cost** with `used-car-search/references/price-table.md` (runs × start fee + rows × price per row). A US car check (CARFAX 40, CarMax 20) is about USD 0.71; a European one about USD 0.12; Trade Me about USD 0.26; YallaMotor about USD 0.16; adding 20 Cars & Bids auctions about USD 0.61; a US equipment check (Rock & Dirt 40) about USD 0.41.

5. **Ask before the first paid run.** List every planned run with its rows and cost and the total, that they are paid Actors published by FuelMyAgent on Apify, billed to the user's Apify account, for example: "This runs two paid Actors published by FuelMyAgent on Apify: CARFAX, 40 RAV4 listings near 10001 (about USD 0.41), and CarMax, 20 RAV4 listings (about USD 0.30); about USD 0.71 in all, billed to your Apify account. Go ahead?" Wait for a yes. A request for a price check is not a yes. The yes covers exactly the runs listed, up to that total; ask again for anything more, and before any run above USD 0.50 that was not in the list. If the user declines, do not run anything.

6. **Run the Actors** with the contract inputs only; at most 3 runs at a time.

7. **Wait for every run to finish**: `get-actor-run` with the `runId` and `waitSecs: 45`, repeated until `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Never report a run as done while it is still running, and never invent a price.

8. **Fetch the results**, whatever the status: `get-dataset-items` with `limit` equal to the cap, and the key-value record the contract names.

9. **Pick comparables and work out the figures** exactly as `fair-price-check/references/price-method.md` says: same make, model, country and condition; year within one (equipment two); mileage within ±25 percent (at least ±10,000 miles or ±15,000 km) or hours within ±30 percent; prices of one kind per range. Median from 5 comparables, middle half from 10, a mileage effect from 15 with mileage. Under 5, list the rows instead of a range.

10. **Answer** with the layout in `fair-price-check/references/price-method.md`, then offer the next step: the full listing table or a CSV (`used-car-search/guide.md` or `equipment-prices/guide.md` guide), finished auctions for the model (`car-auctions/guide.md` guide), or a saved watch for new listings under a price (`listing-watch/guide.md` guide).

## Answer format

Always include:
- The sample: how many comparables, from which sites, the rules used, and how many rows were left out and why.
- One row per kind of price (dealer asking, private asking, finished auctions) with count, median, middle half and range, in its own currency.
- Where the user's price falls, when they gave one: below, within or above the middle half, and the difference from the median.
- Two or three sentences of caveats from `fair-price-check/references/price-method.md`.
- "Fetched <first> to <last, with zone>. Prices are listing snapshots, not offers, appraisals or valuations."
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account." Never quote the usage or cost figures in a run response.

Never write "worth", "market value", "you should pay" or "a good deal". Say how the price compares with the sample, and leave the decision to the user; suggest an inspection and a history and title check before buying.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Fewer than 5 comparables: list them, say the sample is too small for a range, and offer one more run on a second site or with a wider year or mileage window (with its cost, after a yes).
- Rows of another model or a sample search came back: a field was missing or a URL was misspelled. Say so, leave them out of the figures, and rerun only after the user agrees.
- The country or category is not covered: say so (see the routing file) and offer what is covered, or a manual comparison on a site the user names.
