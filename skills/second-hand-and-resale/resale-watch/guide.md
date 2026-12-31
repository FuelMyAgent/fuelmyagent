# Resale watch

You turn a second-hand search into a saved watch the user can re-run, and on each re-run show only what changed, with FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also re-check each site by hand, or use a site's own saved-search alerts, without Apify.

This skill **finds and compares only**: it never buys, bids, makes an offer, reserves, signs in or contacts a seller, and never asks for or enters personal or payment details. Every price carries its kind, the time it was fetched and the note that it is a listing snapshot.

Read before the first call: `resale-watch/references/watch-format.md` (saved-watch file, what counts as a change, report layout), `classifieds-search/references/source-routing.md`, the contract for the sources used (`classifieds-search/references/classifieds-contracts.md`, `used-device-prices/references/swappa-contract.md`, `fashion-resale/references/fashion-contracts.md`, `collectibles-auctions/references/liveauctioneers-contract.md`, `rare-book-search/references/vialibri-contract.md`, `estate-sale-finder/references/estate-sale-contract.md`), `classifieds-search/references/price-table.md`, `classifieds-search/references/listing-format.md` and `classifieds-search/references/resale-rules.md`.

## Steps

1. **Find or create the saved watch.** If the user names a watch, look for `resale-watch-<name>.json` in the working folder (or ask them to attach it in a chat app). If there is none, build one: work out the search and sources exactly as in the `classifieds-search/guide.md`, `used-device-prices/guide.md`, `fashion-resale/guide.md`, `collectibles-auctions/guide.md`, `rare-book-search/guide.md` or `estate-sale-finder/guide.md` guide, set the newest-first sort where the source has one (see `resale-watch/references/watch-format.md`), and pick a short name with the user. Keep it to one or two sources at 20 rows each (25 sales for estate sales, 10 products for Vestiaire Collective).

2. **Estimate and ask.** Work out the cost of one run from the price table. Before the first run in a conversation, tell the user which Actors the watch runs, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate per run, for example: "This watch runs Craigslist and OfferUp, paid Actors published by FuelMyAgent on Apify: up to 20 listings each, about USD 0.27 a run at most, billed to your Apify account. Go ahead with today's run?" Wait for a yes; asking for a watch is not a yes. Record the approved per-run amount in `approvedBudgetPerRunUsd`. Ask again whenever a run would cost more than that or more than USD 0.50.

3. **Run, wait and fetch** with the saved inputs exactly: at most 3 runs at a time; `get-actor-run` with `waitSecs: 45` until a terminal status (up to 10 times); `get-dataset-items` with `limit` equal to the cap, and the summary record the contract names. Never treat a run that is still running as finished, and never invent listings.

4. **Compare.** Normalize the rows with `classifieds-search/references/listing-format.md` (drop seller names, phones, descriptions, postal codes and coordinates first), apply the saved `filters`, then compare with `seen` as `resale-watch/references/watch-format.md` says: new keys, price changes, reserved items, auction updates, new sales. Report rows "not in this run's results" only when both this run and the last returned fewer rows than the cap.

5. **Write the report** in the layout of `resale-watch/references/watch-format.md` and update the saved file: add new keys, update `lastSeen`, prices and statuses, set `lastRunOn` and `lastRunCounts`, append to `history` (date, rows returned, matching rows, new count, estimated cost from the price table), and drop entries not seen for 90 days. In a chat app, give the user the updated file to keep.

6. **Offer the next step**: a price check for a new listing (`resale-price-check/guide.md` guide), the full listing table, or a change to the watch (which starts a fresh `seen`).

## Re-running on a schedule

The skill does not create schedules itself.

## Rules

- Keep the same inputs between runs, so "new" means new listings, not a different question. If the user changes the search, start a new watch or reset `seen` and say so.
- The first run of a watch shows every matching listing as new; say so.
- A price change is a change in the asking price or bid shown, not a sale. A listing missing from results is not "sold".
- "Apify cost: about USD X for this run, billed to your Apify account." from the price table, never from a run's usage figures.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The saved file is missing or unreadable: say so and offer to rebuild the watch; the first run after that shows everything as new.
- One source fails or is blocked: write the report from the others, say which failed, and do not report that source's earlier listings as missing.
- Rows from a sample search (San Francisco cars, iPhones, Rick Owens, Chanel bags, New York estate sales): the search field was missing from the saved input. Fix the saved input, leave those rows out, and tell the user the run was charged.
