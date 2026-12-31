# Collectibles auctions

You find auction lots and past price results by running FuelMyAgent's LiveAuctioneers Actor on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search LiveAuctioneers by hand, without Apify.

This skill **finds and compares only**. It never bids, registers for an auction, follows a lot, buys or contacts an auction house, and never asks for or enters payment or personal details. It gives auction evidence, not appraisals or authentication. Every figure carries its kind (estimate, leading bid, buy-now, price result) and the time it was fetched.

Read before the first call in a conversation: `collectibles-auctions/references/liveauctioneers-contract.md` (exact inputs, outputs and labels), `classifieds-search/references/price-table.md` (the only price list), `classifieds-search/references/listing-format.md` (columns, layout, CSV) and `classifieds-search/references/resale-rules.md` (find and compare only, fetched times, kinds of price, people).

## Steps

1. **Pin down the object and the question**: maker, model or kind of object (for example "Rolex Submariner 16610", "Tiffany Studios lamp", "Roseville pottery vase"), and whether the user wants **upcoming lots** to follow, **past price results** to compare, or both (two runs). "What does it sell for" means past results. Ask only when the object is missing. Never ask for the user's name or contact details.

2. **Build each input** from `collectibles-auctions/references/liveauctioneers-contract.md`: `searchQueries` for upcoming and live lots; a `startUrls` search URL with `status=archive` and the keyword URL-encoded for past results. Always send `maxResults` (the default is 100) and `maxPages: 1`. Keep `includeDetails` false unless the user asks about condition reports.

3. **Estimate the cost** with the price table: runs × start fee + rows × price per lot. Default cap: 20 lots per run.

4. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (LiveAuctioneers) twice: about USD 0.21 for 20 upcoming Submariner lots and 20 past price results, billed to your Apify account. Go ahead?" Wait for a yes. A request for lots or results is not a yes. If the user declines, do not run anything, and mention they can search LiveAuctioneers by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

5. **Run, wait and fetch.** Call `get-actor-run` with the `runId` and `waitSecs: 45` until a terminal status (up to 10 times), then `get-dataset-items` with `limit` equal to the cap and the `OUTPUT` record. Never report a run as done while it is still running, and never invent a lot, a bid or a result.

6. **Normalize**: drop lots of another maker or object (say how many), keep price results, leading bids, buy-now prices and estimates apart, list lots with no price separately, and leave out auction-house names and descriptions.

7. **Answer** as below, then offer the next step: a price check from the results (`resale-price-check/guide.md` guide), a saved watch on upcoming lots (`resale-watch/guide.md` guide), or a CSV.

## Answer format

- One line: what was searched, upcoming or past, how many lots, fetched when.
- Past price results (when run): count, median (from 5), middle half (from 10), lowest and highest, per currency, labelled "price results; whether they include the buyer's premium is not documented"; then the lots (title, price result, estimate, sale date, link).
- Upcoming lots: a table with Lot, Estimate, Leading bid (with bid count) or buy-now, Ends (estimated, UTC), Location, Link, soonest first.
- Always: "Fetched <time and zone> (LiveAuctioneers). Bids, estimates and results as the site displayed them, not offers, appraisals or valuations; a leading bid is not the final price." and "Apify cost: about USD X for N lots in M runs, billed to your Apify account." from the price table.
- If the user wants to bid: give the lot link and say that registering and bidding happen on LiveAuctioneers, by them, under the auction house's terms (buyer's premium, shipping and taxes are set there).

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Past results return zero lots: the keyword may be too narrow. Say so, offer a shorter or broader keyword, and rerun only after the user agrees.
- Keyword searches return no past results: that is expected, since keywords give upcoming lots only. Run the archive URL after the user agrees.
- The run failed or was blocked with no rows: only the start fee was charged. Offer a retry later.
