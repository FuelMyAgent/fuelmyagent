# Equipment prices

You find and compare heavy equipment and machinery by running FuelMyAgent's vehicle and equipment Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search each site by hand, without Apify.

This skill **finds and compares only**. It never bids, buys, makes offers, requests quotes, registers, signs in or contacts a dealer, and never asks for or enters personal or payment details. Every price it shows carries the time it was fetched and the note that it is a listing snapshot, not an offer or a valuation.

Read before the first call in a conversation: `equipment-prices/references/equipment-contracts.md` (exact inputs and outputs), `used-car-search/references/source-routing.md`, `used-car-search/references/price-table.md` (the only price list), `used-car-search/references/listing-format.md` (equipment columns) and `used-car-search/references/market-rules.md`.

## Steps

1. **Pin down the request.** The machine (category such as mini excavator, skid steer, wheel loader, CNC lathe, forklift; make and model when known), year and hours if given, the place (US state, European country, or anywhere), and whether the user wants dealer listings, auctions, or specifications.

2. **Choose the sources** with the routing file: US dealer listings → Rock & Dirt (second source Machinery Trader); Europe → MachineryZone; industrial and workshop machines, or a keyword search by model → Machineseeker; auctions open now → IronPlanet and AuctionTime; specs of a current Cat model → Caterpillar. Say which you will search and what is not covered (auction results, rental rates, other makes' specs).

3. **Build each input** from `equipment-prices/references/equipment-contracts.md`. Most of these Actors take URLs only: use the URL forms the contract documents, and when a needed filter (make, state, year, hours) is not documented, ask the user to filter on the site and paste the result URL. Machineseeker takes keywords. Caterpillar needs the cat.com product page URL from the user. Always send the URL or keyword and the cap: every Actor except Caterpillar bills a sample search when it is missing. Keep Rock & Dirt `includeSellerContact: false`; send AuctionTime `maxDetailPages` equal to `maxItems`.

4. **Estimate the cost** with the price table: runs × start fee + rows × price per row. Default caps: 20 listings for dealer sites, 10 for IronPlanet and AuctionTime (USD 0.05 a row), one product per Cat URL. Note the large start fees: AuctionTime about USD 0.087, MachineryZone and Caterpillar USD 0.05 a run.

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs two paid Actors published by FuelMyAgent on Apify (Rock & Dirt and Machinery Trader): about USD 0.61 for 20 mini excavator listings from each, billed to your Apify account. Go ahead?" Wait for a yes. A request for listings is not a yes. If the user declines, do not run anything. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

6. **Run the Actors** with the contract inputs only; at most 3 runs at a time.

7. **Wait for every run to finish**: `get-actor-run` with the `runId` and `waitSecs: 45`, repeated until `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Rock & Dirt's default timeout is 300 seconds and Caterpillar takes about 49 seconds a page. Never report a run as done while it is still running, and never invent a listing, price or spec.

8. **Fetch the results**, whatever the status: `get-dataset-items` with `limit` equal to the cap, and the key-value record the contract names. Rock & Dirt and the European sites sometimes block pages; the summary says how many.

9. **Normalize and filter** with the equipment columns in `used-car-search/references/listing-format.md`: keep sale listings apart from auction lots, rentals and wanted ads (Rock & Dirt `isAuction`, MachineryZone `adType`, Machineseeker `listingType`); leave out parts, attachments and dismantled machines unless asked; treat a null price as "price on request"; keep currencies apart; drop duplicates by serial number or VIN between Rock & Dirt and Machinery Trader (AuctionTime rows have neither). Never show phone numbers, emails, AuctionTime or IronPlanet `seller`, or MachineryZone seller names without a business marker.

10. **Answer** as below, then offer the next step: a fair-price check for one machine (`fair-price-check/guide.md` guide), a saved watch (`listing-watch/guide.md` guide), Cat specs for a model found, or a CSV.

## Answer format

- One line on what was searched, where and on which sites.
- For 5 or more asking prices of one currency: median and range (middle half from 10) with the count; auction bids and displayed auction prices listed separately.
- The table (first 15 rows in chat): source, machine (year, make, model or title), price and currency, kind, hours, condition, location, dealer, serial, link.
- For Cat specs: model, key specifications (with units as Cat shows them), and the product page link; say they are Cat's published figures for current models.
- "Fetched <time and zone> (<site>). Prices are listing snapshots: asking prices or current bids as each site displayed them, not offers, appraisals or valuations. Confirm with the dealer or auction site."
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account." Never quote the usage or cost figures in a run response.

If the user wants to buy, bid or get a quote, give the listing link and say that contact, bidding and payment happen on the site, by them; suggest an inspection and a check of hours, serial and service records first.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The rows are excavators, mini excavators, tractors, CNC lathes or a US auction mix when the user asked for something else: a field was missing and the Actor ran its sample search. Say so, do not present those rows, and rerun with the corrected input only after the user agrees.
- `BLOCKED`, `PARTIAL` or zero rows from Rock & Dirt, Machinery Trader, MachineryZone or AuctionTime: the site showed a verification page. Report what came back; offer a retry later or another source.
- IronPlanet or AuctionTime returned fewer rows than asked: each URL gives only its first results page. Offer more URLs (more category or make pages), with the cost, after a yes.
