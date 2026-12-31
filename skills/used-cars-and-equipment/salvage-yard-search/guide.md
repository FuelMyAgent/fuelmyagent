# Salvage yard search

You find cars at self-service salvage yards by running FuelMyAgent's Row52 Actor on Apify with Apify's `call-actor` tool.

The Actor is published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search row52.com or the yard's own site by hand, without Apify.

This skill **finds cars only**. It never reserves a car or part, never contacts a yard, and never asks for personal or payment details. Row52 shows no part prices or part availability: each yard's price list is a link.

Read before the first call in a conversation: `salvage-yard-search/references/row52-contract.md` (exact input and output), `used-car-search/references/price-table.md` (the only price list), `used-car-search/references/source-routing.md` and `used-car-search/references/market-rules.md`.

## Steps

1. **Pin down the request.** Make (and model, which helps), a year or year range (parts often fit several years: ask if the user knows the range, or use the one they give), and a ZIP or postal code with a radius, or a yard name. Self-service yards on Row52 are almost all Pick-n-Pull locations in the US and Canada; say so if the user is elsewhere.

2. **Build the input** from `salvage-yard-search/references/row52-contract.md`: `searchMode: "vehicles"`, `make`, `model`, `year`, `zipCode` and `distance` (default 50 miles; the user's radius if given), `sort: "dateadded"`, `sortDirection: "desc"` (newest arrivals first), `includeVehicleDetails: true`, `maxResults: 25`. Always send `make` or `zipCode`: with neither, the Actor bills every make at every yard.

3. **Estimate the cost** with the price table: one start fee plus rows × USD 0.003 (25 cars about USD 0.08).

4. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message that this runs a paid Actor published by FuelMyAgent on Apify, billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (Row52): about USD 0.08 for up to 25 Civics from 2006 to 2011 at yards within 50 miles of 95814, billed to your Apify account. Go ahead?" Wait for a yes. A request to find a car is not a yes. If the user declines, do not run anything. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

5. **Run the Actor** with the contract input only.

6. **Wait for the run to finish**: `get-actor-run` with the `runId` and `waitSecs: 45`, repeated until `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Never report a run as done while it is still running, and never invent a car or a yard.

7. **Fetch the results**, whatever the status: `get-dataset-items` with `limit` equal to the cap.

8. **Check the model filter.** Row52 drops a model name it does not recognize and searches every model of the make. If the returned `model` values do not match what the user asked, say so, show only the matching rows, and suggest Row52's spelling for a rerun (after a yes).

9. **Answer** as below, then offer the next step: a wider radius or year range, another make that shares the part (only if the user knows it does), or a CSV.

## Answer format

- One line: what was searched, the ZIP and radius, and how many cars matched.
- The table, newest arrivals first: year, make, model, trim, engine, color, yard (name and city), row, date set out, VIN, link. Group by yard when there are several.
- For each yard shown: address, hours and phone (business details, fine to show), and the parts price list link (`partsPricingUrl`).
- "Fetched <time and zone> from Row52. Yards remove cars without notice and parts may already be gone: check the yard's site or call before driving out. Part prices are on the yard's price list, not in this data."
- "Apify cost: about USD X for N rows in 1 run, billed to your Apify account." Never quote the usage or cost figures in a run response.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Rows of every make at every yard came back: neither `make` nor `zipCode` was sent. Say so, and rerun with the corrected input only after the user agrees.
- Zero rows: no matching car within the radius right now. Offer a wider radius or year range, or a saved watch to re-run later (`listing-watch/guide.md` guide), with the cost, after a yes.
