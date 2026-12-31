# Restaurant finder

You find restaurants by running FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run, and each run is billed to the user's own Apify account. The user can also browse OpenTable, Tabelog and Tripadvisor by hand, without Apify.

This skill **finds and compares only**: it never books a table, joins a waitlist or pays, and never asks for names, contact or payment details.

Read before the first call: `restaurant-finder/references/restaurant-contracts.md` (OpenTable and Tabelog), `stay-finder/references/stay-contracts.md` (Tripadvisor), `fare-compare/references/price-table.md` (the only price list) and `fare-compare/references/travel-rules.md` (no booking, fetched times, reviews and people).

## Sources

| Destination or need | Actor | Notes |
|---|---|---|
| Cities where OpenTable has coverage (mostly US; also London, Toronto and others it lists) | `opentable-scraper` | free-text search; ratings, cuisine, price band, address; reviews off by default (billed per review) |
| Japan | `tabelog-japan-restaurant-scraper` | needs a Tabelog search or restaurant URL; ask the user to paste one for their area and cuisine |
| Anywhere, or as a second view | `tripadvisor-review-hospitality-leads` with `hospitalityType: "restaurant"` | rating 1-5, review count, price level, address; reviews off by default |

For a city outside OpenTable's coverage and outside Japan, use Tripadvisor. If OpenTable returns few or no restaurants for a city, say so and offer Tripadvisor.

## Steps

1. **Pin down** the destination (and neighborhood or hotel area if given), cuisine, budget, count (default 10) and filters (minimum rating, outdoor seating, open on a given day). Ask only when the destination is missing.
2. **Build the input** from the contract: OpenTable `searchTerms` that include the place (for example "sushi San Francisco"), `maxResults`, `includeReviews: false`; Tabelog `startUrls` from the user (never run it without one: the default URL is a billed Shibuya ramen search), `maxResults`, `maxPages: 1`; Tripadvisor a query with "in <place>", `location`, `hospitalityType: "restaurant"`, `maxResults`, `includeReviews: false`, `maxReviewsPerListing: 0`.
3. **Estimate the cost** from the price table (OpenTable reviews cost USD 0.003 each when turned on).
4. **Ask before the first paid run**, for example: "This runs OpenTable Scraper, a paid Actor published by FuelMyAgent on Apify: about USD 0.10 for 10 Italian restaurants in Chicago, billed to your Apify account. Go ahead?" Wait for a yes; a request for restaurants is not a yes. Ask again before any run estimated above USD 0.50 and before turning on reviews.
5. **Run, wait and fetch** as in the guide `fare-compare/guide.md` steps 6 to 8.
6. **Filter and sort** by the user's criteria, then by rating with review counts beside it. Keep each source's rating scale in its own column (OpenTable 1-5, Tripadvisor 1-5, Tabelog its own scale).

## Answer format

One table per source: Name, Cuisine, Area or address, Rating (reviews), Price band or budget, Hours when known, Link. Leave out empty columns. Then:
- "Listings fetched <time and zone>. No table has been booked; check opening hours and book on the restaurant's or OpenTable's own page."
- "Apify cost: about USD X for N restaurants in M runs, billed to your Apify account," from the price table.
- When reviews were requested: short themes with counts, no reviewer names, initials or locations.

Offer the next step: things to do nearby on the travel dates (`activity-finder/guide.md` guide), places to stay (`stay-finder/guide.md` guide), or a trip plan (`trip-planner/guide.md` guide).

## When things go wrong

- Tabelog returned Shibuya ramen when the user asked for something else: `startUrls` was missing. Say so and rerun with the user's URL after they agree.
- OpenTable returned restaurants from another city: the search term did not include the place. Rerun with the place in the term after the user agrees.
- Tabelog `warnings` mention a challenge page: Tabelog refused some pages; report what came back.
- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
