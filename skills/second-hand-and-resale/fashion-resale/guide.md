# Fashion resale

You find and compare designer and streetwear resale listings by running FuelMyAgent's Grailed and Vestiaire Collective Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search Grailed and Vestiaire Collective by hand, without Apify.

This skill **finds and compares listings only**. It never buys, makes an offer, signs in, likes or messages a seller, never authenticates an item, and never asks for or enters payment or personal details. It never shows seller names or usernames. Every price carries its kind (asking, sold, last asking before sale) and the time it was fetched.

Read before the first call in a conversation: `fashion-resale/references/fashion-contracts.md` (exact inputs and outputs), `classifieds-search/references/price-table.md` (the only price list), `classifieds-search/references/listing-format.md` (columns, layout, CSV) and `classifieds-search/references/resale-rules.md` (find and compare only, fetched times, kinds of price, people).

## Steps

1. **Pin down the item**: designer and item (for example "Margiela Tabi boots"), and, when given, department (menswear or womenswear), size, condition and a price limit. Ask whether they want current listings, sold prices or both when it is unclear; "what does it sell for" means sold prices. Never ask for the user's name or contact details.

2. **Choose the sources**: Grailed for designer and streetwear clothing, shoes and accessories, active or sold (two runs for both). Vestiaire Collective for luxury bags, small leather goods, jewelry, watches and luxury clothing, asking prices only. Both when the user wants a wider view of a luxury item. Say that sold prices come from Grailed only.

3. **Build each input** from `fashion-resale/references/fashion-contracts.md`. Always send `query` and the cap (Grailed bills a "Rick Owens" search and Vestiaire a "chanel bag" search otherwise). Grailed: `department`, `condition`, and `minPrice` and `maxPrice` on active runs when given (on sold runs, filter `soldPrice` afterwards); `sortBy: "lowestPrice"` for cheapest listings and `"newest"` for sold prices; put the size in the query or filter `size` afterwards. Vestiaire: `includeDescription: false`.

4. **Estimate the cost** with the price table: runs × start fee + rows × price per row. Defaults: 20 active Grailed listings, 40 sold Grailed listings, 10 Vestiaire Collective products (20 for a price check). Mention that Vestiaire Collective's start fee is USD 0.10 a run and that it is slow (up to a few minutes).

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actors you will run, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify twice (Grailed active and sold): about USD 0.31 for 20 listings and 40 sold prices of Margiela Tabi boots, billed to your Apify account. Go ahead?" Wait for a yes. A request for prices is not a yes. If the user declines, do not run anything, and mention they can search the sites by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

6. **Run, wait and fetch.** Start at most 3 runs at a time. Call `get-actor-run` with the `runId` and `waitSecs: 45` until a terminal status (up to 10 times; Vestiaire Collective may need several), then `get-dataset-items` with `limit` equal to the cap and the summary record (`SUMMARY` for Grailed, `OUTPUT` for Vestiaire Collective). Grailed returns about 100 rows at most per run; read `totalHits`. Never report a run as done while it is still running, and never invent a listing or a price.

7. **Normalize**: drop rows of another designer or item, and other sizes when the user gave one (say how many); keep sold, last-asking and asking prices apart; drop seller usernames, seller names and profile links.

8. **Answer** as below, then offer the next step: a price check with the method (`resale-price-check/guide.md` guide), a saved watch (`resale-watch/guide.md` guide), or a CSV.

## Answer format

- One line: what was searched, on which sites, how many rows, fetched when.
- Grailed sold prices (when run): count, median (from 5), middle half (from 10), lowest and highest `soldPrice` in USD, with the `soldAt` span; then a few recent sales (title, size, condition, sold price, sold date, link).
- Current listings: a table with Source, Item, Size, Condition, Price, Kind, Ships from or seller country, Link (first 15, cheapest first).
- Always: "Fetched <time and zone> (<site>). Prices are listing snapshots: asking prices and Grailed sold prices as the site displayed them, not offers, appraisals or valuations." and "Apify cost: about USD X for N rows in M runs, billed to your Apify account." from the price table.
- Never vouch for authenticity: say that the sites run their own authentication programs and that an independent expert can check an item.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The rows are Rick Owens (Grailed) or Chanel bags (Vestiaire Collective) when the user asked for something else: `query` was missing. Say so, do not present those rows, and rerun only after the user agrees, since the rows were charged.
- Vestiaire Collective `OUTPUT` says `BLOCKED` or the run timed out: only the start fee and any rows written were charged. Offer Grailed instead or a retry later.
- Fewer Grailed rows than asked: read `totalHits` and `stopReason` in `SUMMARY` and say whether the search had fewer matches or hit the Actor's limit.
