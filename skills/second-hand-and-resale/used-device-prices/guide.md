# Used device prices

You find and compare used phone listings on Swappa by running FuelMyAgent's Swappa Actor on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also browse Swappa by hand, without Apify.

This skill **finds and compares listings only**. It never buys, makes an offer, signs in or messages a seller, and never asks for or enters payment or personal details. It never shows seller names or profile links. Every price it shows is labelled as an asking price with the time it was fetched.

Read before the first call in a conversation: `used-device-prices/references/swappa-contract.md` (exact inputs and outputs), `classifieds-search/references/price-table.md` (the only price list), `classifieds-search/references/listing-format.md` (columns, layout, CSV) and `classifieds-search/references/resale-rules.md` (find and compare only, fetched times, kinds of price, people).

## Steps

1. **Pin down the device**: brand and model (for example iPhone 14 Pro), and, when the user gives them, storage, carrier or unlocked, and condition. Ask only when the model is missing. Never ask for an IMEI, the user's name or contact details.

2. **Get the Swappa product page** as `used-device-prices/references/swappa-contract.md` says. For an iPhone, use `https://swappa.com/listings/apple-iphone-<model>` (add `?carrier=unlocked` for an unlocked phone); the iPhone 15 and iPhone 14 Pro pages are confirmed, and any other iPhone gets a cap of 5 on the first run and a check of `productName`. For every other device, ask the user to open the model's page on swappa.com, set carrier, storage and condition filters there, and paste the address; send it as given. Never build a product URL for a device that is not an iPhone. Send `includeDetails: false`. For tablets, laptops or watches, say the Actor's tests used phone pages and use a cap of 5 first.

3. **Add a local source only when asked** ("and on Craigslist", "near me"): build it with the `classifieds-search/guide.md` guide's contract (`classifieds-search/references/classifieds-contracts.md`), with the model as the keyword, and keep its rows apart from Swappa's.

4. **Estimate the cost** with the price table: runs × start fee + rows × price per row. Default cap: 20 Swappa listings, 40 for a price comparison. Swappa costs USD 0.02 a row.

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (Swappa): about USD 0.41 for 20 unlocked iPhone 14 Pro listings, billed to your Apify account. Go ahead?" Wait for a yes. A request for prices ("how much is a used iPhone 14 Pro") is not a yes. If the user declines, do not run anything, and mention they can browse Swappa by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

6. **Run, wait and fetch.** Call the tool with the input from the contract; never add fields it does not list. A run takes about 90 seconds for 20 rows. Call `get-actor-run` with the `runId` and `waitSecs: 45` until the status is `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT` (up to 10 times), then `get-dataset-items` with `limit` equal to the cap and the `OUTPUT` record. Never report a run as done while it is still running, and never invent a listing or a price.

7. **Normalize**: drop rows of another model or storage than asked, group by `condition` grade and storage, and drop seller names, profile links and the seller's headline text.

8. **Answer** as below, then offer the next step: a price check against more rows (`resale-price-check/guide.md` guide), a saved watch (`resale-watch/guide.md` guide), or a CSV.

## Answer format

- One line: model, storage, carrier and how many listings, fetched when.
- Per condition grade: the number of listings and the lowest, median (from 5 or more) and highest asking price, in USD.
- A table: Condition, Storage, Color, Carrier, Battery, Price, Ships from (city and state), Link. First 15 rows, cheapest first.
- Always: "Fetched <time and zone> (Swappa). These are asking prices of active listings, not sold prices, offers or valuations; Swappa sold prices are not available from this Actor. Confirm on the listing." and "Apify cost: about USD X for N rows in M runs, billed to your Apify account." from the price table, never from a run's usage figures.
- When the user is about to buy: suggest checking on Swappa and with the carrier that the device is not blacklisted, locked or financed, and that contact and payment happen on Swappa, by them.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The rows are unlocked iPhone 15 listings when the user asked for another model: `startUrls` was missing and the Actor ran its default page. Say so, do not present those rows, and rerun only after the user agrees, since the rows were charged.
- Zero rows, rows of another model, or an error that the URL was rejected: the address built for the iPhone may not exist, or the URL may be a search or account page rather than a product page (`swappa.com/listings/...`). Ask the user to paste the model's product page; rerun only after they agree.
- The run failed or was blocked with no rows: only the start fee was charged. Offer to retry later.
