# EV specs

You compare electric cars by running FuelMyAgent's vehicle Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also read ev-database.org by hand, without Apify.

This skill **finds and compares only**: it never buys, reserves or contacts a dealer and never asks for personal or payment details. Range and consumption are EV Database's own estimates and prices are new-car list prices; every figure carries the time it was fetched.

Read before the first call in a conversation: `ev-specs/references/ev-contract.md` (exact input and output), `used-car-search/references/price-table.md` (the only price list), `used-car-search/references/source-routing.md` and `used-car-search/references/market-rules.md`. For used EVs for sale, also `used-car-search/references/car-listing-contracts.md` and `used-car-search/references/listing-format.md`.

## Steps

1. **Pin down the request.** Which models (or a make), which market (the UK, Germany, the Netherlands, or Europe in general), and what matters most (range, charging, price, towing, space). A request like "best EV under 45,000 euros" needs a shortlist of models first: suggest 3 to 5 models from what the user says, and let them adjust, rather than reading the whole index.

2. **Plan the runs.** One run per model: `query` is one text match per run. `market` `uk` for the UK, `de` or `nl` for those countries, otherwise `eu`. `maxResults: 10` per model, `includeDetails: false` unless the user wants a detail the index does not have. Never send a blank `query`: it bills the whole index.

3. **Used EVs for sale**, when asked: use the `used-car-search/guide.md` guide's sources with an electric filter (AutoScout24 `fuel=E` in the URL; Trade Me `fuel: "electric"`) or the model name (CARFAX, CarMax, YallaMotor). EV Database has no used prices.

4. **Estimate the cost** with the price table: runs × start fee + rows × price per row (about USD 0.06 per model at 10 rows).

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (EV Database) three times, once each for Model 3, Ioniq 6 and ID.7: about USD 0.17 for up to 10 variants each, billed to your Apify account. Go ahead?" Wait for a yes. A request for specs is not a yes. If the user declines, do not run anything. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

6. **Run the Actor** with the contract input only; at most 3 runs at a time.

7. **Wait for every run to finish**: `get-actor-run` with the `runId` and `waitSecs: 45`, repeated until `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Never report a run as done while it is still running, and never fill in a spec from memory.

8. **Fetch the results**, whatever the status: `get-dataset-items` with `limit` equal to the cap, and the `SUMMARY` record.

9. **Clean up**: the `query` is a text match, so drop variants of other models the text happened to match, and say so. Keep variants that are no longer sold apart, by `availability`. Keep each country's list price in its own currency (parse the text in `prices`; do not convert unless asked).

10. **Answer** as below, then offer the next step: used examples for sale (`used-car-search/guide.md` guide), a fair-price check of a used EV (`fair-price-check/guide.md` guide), or a CSV.

## Answer format

- A comparison table, one row per variant: name, drive, usable battery (kWh), EV Database range estimate (km), efficiency (Wh/km), fast-charge power (kW, average 10 to 80 percent), 0-100 km/h, towing capacity, seats, cargo (litres), list price per market, availability, link.
- A short reading of the table for what the user cares about, from the rows only (for example, which variant has the longest estimated range and which the fastest average charging).
- "EV Database figures fetched <time> UTC. Range and consumption are EV Database's real-world estimates under its standard conditions, not official figures or a guarantee; prices are new-car list prices as EV Database shows them, not quotes."
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account." Never quote the usage or cost figures in a run response.

US buyers: say that EV Database has no EPA range or US prices; show km and convert to miles only when asked.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Zero rows: the model's spelling differs on EV Database (for example `ID.4`, `EV3`, `e-208`). Suggest the site's spelling and rerun only after the user agrees.
- Many unrelated variants: the query was too short (for example `Kia`). Narrow it on the next run, with the user's yes.
