# Estate sale finder

You find upcoming US estate, moving, garage and tag sales by running FuelMyAgent's estate-sale Actor on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also browse EstateSales.NET by hand, without Apify.

This skill **finds sales only**. It never registers, buys, reserves or contacts an organizer, and never asks for or enters payment or personal details. It shows city and state, never ZIP codes or street addresses: the sale link has the address, hours and terms. Every list carries the time it was fetched.

Read before the first call in a conversation: `estate-sale-finder/references/estate-sale-contract.md` (exact inputs, outputs and columns), `classifieds-search/references/price-table.md` (the only price list) and `classifieds-search/references/resale-rules.md` (find only, fetched times, people).

## Steps

1. **Pin down the place and dates**: one or more US cities with their two-letter state codes (up to 10), and the days the user cares about ("this weekend", a date). Take sale types from the request (estate, moving, garage, tag, online auctions). Ask only when the city is missing. Never ask for the user's address, name or contact details.

2. **Build the input** from `estate-sale-finder/references/estate-sale-contract.md`: always `locations` (the default is New York, NY), `saleTypes` (send `[]` to include auctions), `maxResults` and `includeSourceAddress: false`. There is no ZIP code, radius or date input, and sales 60 miles away can come back: filter by `distanceMiles` and dates afterwards.

3. **Estimate the cost** with the price table: one run × start fee + sales × USD 0.015. Default cap: 25 sales for one city; up to 100 across several cities.

4. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (EstateSales.NET finder): about USD 0.38 for up to 25 upcoming sales around Columbus, OH, billed to your Apify account. Go ahead?" Wait for a yes. A request for sales is not a yes. If the user declines, do not run anything, and mention they can browse EstateSales.NET by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

5. **Run, wait and fetch.** Call `get-actor-run` with the `runId` and `waitSecs: 45` until a terminal status (up to 10 times), then `get-dataset-items` with `limit` equal to the cap and the `SUMMARY` record. Never report a run as done while it is still running, and never invent a sale.

6. **Filter and sort**: leave out sales whose `endDate` has passed, keep those in the user's dates when given (say how many were outside them), keep those within the distance the user wants (30 miles when they give none; say how many were farther away), mark sales already in progress, and sort by start date.

7. **Answer** as below, then offer the next step: a saved watch for new sales in the city (`resale-watch/guide.md` guide), or a CSV.

## Answer format

- One line: the cities, the sale types, how many sales, fetched when.
- A table with the columns in `estate-sale-finder/references/estate-sale-contract.md`: Dates, Sale, Type, Place, Distance, Link.
- Always: "Fetched <time and zone> (EstateSales.NET). Sale dates as the site listed them; check the sale page for the address, hours and terms before going." and "Apify cost: about USD X for N sales, billed to your Apify account." from the price table.
- Say that the Actor lists sales, not items or prices; for prices of something seen at a sale, offer the `resale-price-check/guide.md` guide.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The sales are in New York when the user asked for another city: `locations` was missing. Say so, do not present those rows, and rerun only after the user agrees, since the rows were charged.
- No garage or tag sales: EstateSales.NET lists them only when organizers post them there. Say so.
- `SUMMARY` outcome `BLOCKED` or `FAILED` with no rows: only the start fee was charged. Offer a retry later.
