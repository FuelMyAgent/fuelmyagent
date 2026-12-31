# Rare book search

You find and compare rare and antiquarian book listings by running FuelMyAgent's viaLibri Actor on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search viaLibri by hand, without Apify.

This skill **finds and compares listings only**. It never buys, reserves, signs in or contacts a bookseller, never verifies an edition, printing or signature, and never asks for or enters payment or personal details. Every price is labelled as an asking price (converted by viaLibri) with the time it was fetched.

Read before the first call in a conversation: `rare-book-search/references/vialibri-contract.md` (exact inputs and outputs), `classifieds-search/references/price-table.md` (the only price list), `classifieds-search/references/listing-format.md` (columns, layout, CSV) and `classifieds-search/references/resale-rules.md` (find and compare only, fetched times, kinds of price, people).

## Steps

1. **Pin down the book**: author and title, and what matters (first edition, first printing, signed, a year, a publisher, a binding). Take a currency and a price limit from the request; use USD when none is given and the user's place does not suggest another. Ask only when the title or author is missing. Never ask for the user's name or contact details.

2. **Build the input** from `rare-book-search/references/vialibri-contract.md`: one or more `searchQueries` with author, title and the edition words; `listingTypes: ["used"]` (add `auction` only when the user asks); `currency`; `sort: "price.asc"` for the cheapest copies (for a first or early edition, add the first publication year to the query and use a cap of 40, because modern reprints come first), `price.desc` for the top of the market, `added.desc` for new listings. Always send `sort` (the default orders by publication year) and the cap.

3. **Estimate the cost** with the price table: runs × start fee + rows × price per listing. Default cap: 20 listings, 40 for a price check.

4. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs a paid Actor published by FuelMyAgent on Apify (viaLibri): about USD 0.15 for up to 40 listed copies of The Great Gatsby, kept to those dated 1925, billed to your Apify account. Go ahead?" Wait for a yes. A request for listings is not a yes. If the user declines, do not run anything, and mention they can search viaLibri by hand. After a yes, ask again before any run estimated above USD 0.50 and before anything above an amount the user approved.

5. **Run, wait and fetch.** Call `get-actor-run` with the `runId` and `waitSecs: 45` until a terminal status (up to 10 times), then `get-dataset-items` with `limit` equal to the cap and the `OUTPUT` record (`stopReason`). Never report a run as done while it is still running, and never invent a listing or a price.

6. **Normalize**: check `author`, `title` and `year` on every row, since the search matches words anywhere in a listing. Drop rows of another author or title, rows whose `year` does not fit the edition asked for, later editions when the user asked for a first edition and the title text says otherwise (say how many), book-club or facsimile copies when the text says so, and note likely duplicates of one copy across marketplaces. Read each description to note in a few words the edition statement, binding, jacket, signature and condition; never copy it and never show bookseller names.

7. **Answer** as below, then offer the next step: a price check (`resale-price-check/guide.md` guide), a saved watch for new listings (`resale-watch/guide.md` guide), or a CSV.

## Answer format

- One line: the book, the search words, how many listings, the currency, fetched when.
- Lowest, median (from 5) and highest asking price in the chosen currency, and the middle half (from 10).
- A table: Author, Title, Year, Notes (edition, binding, jacket, signature, condition in a few words), Price (converted), Seller's price, Marketplace, Country, Link. First 15 rows, cheapest first unless asked otherwise.
- Always: "Fetched <time and zone> (viaLibri). Asking prices converted by viaLibri into <currency>, with the seller's own price beside them; listing snapshots, not offers, appraisals or valuations. Edition and signature claims are the booksellers', not verified." and "Apify cost: about USD X for N rows in M runs, billed to your Apify account." from the price table.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The rows are the oldest editions rather than the cheapest: `sort` was missing. Say so and rerun with `price.asc` only after the user agrees, since the rows were charged.
- Zero rows: the query may be too narrow. Offer a shorter one (author and title only), and rerun only after the user agrees.
- `stopReason` is `timeout`: only the listings already saved came back and were charged. Say so.
