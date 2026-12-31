# Resale price check

You compare one item's price with comparable listings, sold prices or auction results by running FuelMyAgent's resale Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also compare listings by hand on each site, without Apify.

The result is **what comparable items were listed for, sold for or reached at auction, in this sample, at the time shown**: not a valuation, appraisal, authentication or a price the user will get or pay. This skill never buys, bids, makes offers, signs in or contacts sellers, and never asks for or enters personal or payment details.

Read before the first call in a conversation: `resale-price-check/references/price-method.md` (which sources, comparables, figures, layout), `classifieds-search/references/source-routing.md`, the contract for the source used (`classifieds-search/references/classifieds-contracts.md`, `used-device-prices/references/swappa-contract.md`, `fashion-resale/references/fashion-contracts.md`, `collectibles-auctions/references/liveauctioneers-contract.md`, `rare-book-search/references/vialibri-contract.md`), `classifieds-search/references/price-table.md`, `classifieds-search/references/listing-format.md` and `classifieds-search/references/resale-rules.md`.

## Steps

1. **Pin down the item**: what it is (brand and model, designer and item, author and title, maker and object), its condition, size or storage when it matters, the place or market, and the price to check (a listing the user found, a price they plan to ask, an offer they received). Ask only when the item or market is missing. Never ask for the user's name, contact details or finances.

2. **Choose the sources** with `resale-price-check/references/price-method.md`: sold prices where they exist (Grailed sold for fashion, LiveAuctioneers price results for collectibles at auction), otherwise asking prices from the right source for the item and place. Tell the user plainly when only asking prices exist.

3. **Build each input** from the source's contract, with FuelMyAgent's price-check caps: 40 listings for a local site, Swappa, Grailed sold or viaLibri; 20 for Vestiaire Collective and LiveAuctioneers results. Always send the search field, the place and the cap, and override every billed default in the price table.

4. **Estimate and ask.** Work out each run's cost from `classifieds-search/references/price-table.md` (runs × start fee + rows × price per row) and list every run with its cost. Before the first run in a conversation, tell the user which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the total, for example: "This runs a paid Actor published by FuelMyAgent on Apify (Grailed, sold listings): about USD 0.21 for 40 sold Margiela Tabi boots, billed to your Apify account. Go ahead?" Wait for a yes. A request for a price check is not a yes. If the user declines, do not run anything, and mention they can compare listings by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

5. **Run, wait and fetch.** Start at most 3 runs at a time. Call `get-actor-run` with the `runId` and `waitSecs: 45` until a terminal status (up to 10 times), then `get-dataset-items` with `limit` equal to the cap and the summary record the contract names. Never report a run as done while it is still running, and never invent a listing, a price or a result.

6. **Pick the comparables and work out the figures** exactly as `resale-price-check/references/price-method.md` says: same item, condition band, size or storage, market and currency; median from 5 comparables, middle half from 10; kinds of price summarized separately; say how many rows were left out and why.

## Rules

- Never write "worth", "market value", "you should pay" or "you will get". Say "comparable items in this sample asked or sold for".
- Asking prices are often above what items sell for; say so whenever the figures are asking prices.
- Never put bids, estimates, sold prices and asking prices into one figure, and never mix currencies.
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account." from the price table, never from a run's usage figures.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Fewer than 5 comparables: list them and say the sample is too small for a range; offer a second source or a broader search, which costs more and needs a yes.
- A sample search's rows (a field was missing): leave them out, say the run was charged, and rerun only after the user agrees.
- A run failed or was blocked: give the check from the other sources and say which failed.
