# Activity finder

You find things to do by running FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run, and each run is billed to the user's own Apify account. The user can also browse Eventbrite, Google, AllTrails and Tripadvisor by hand, without Apify.

This skill **finds and compares only**: it never buys tickets, registers, RSVPs or pays, and never asks for names, contact or payment details.

Read before the first call: `activity-finder/references/activity-contracts.md` (Eventbrite, Google Events, AllTrails), `stay-finder/references/stay-contracts.md` (Tripadvisor), `fare-compare/references/price-table.md` (the only price list) and `fare-compare/references/travel-rules.md` (no booking, fetched times, people).

## Sources

| Need | Actor | Notes |
|---|---|---|
| Events on the travel dates | `eventbrite-event-scraper` | the primary events source: times with a UTC offset, venue, lowest ticket price, free flag; date windows only (`this-weekend`, `next-week`...), so filter by the travel dates afterwards |
| Events where Eventbrite has few | `google-events` | fallback: about 4 events per topic with a date window, no prices, dates without a time zone |
| Hikes and trails | `alltrails-scraper` | by park, city, state or country, or keyword search; no dates |
| Sights and attractions | `tripadvisor-review-hospitality-leads` with `hospitalityType: "attraction"` | rating 1-5, review count, address |

## Steps

1. **Pin down** the destination, the travel dates, and what kind of things (events by topic, hikes, sights, or a mix). Default count: 20 events, 5 trails, 10 attractions. Ask only when the destination is missing.
2. **Build the input** from the contract:
   - Eventbrite: `searchQueries` from the user's interests (or a few broad ones such as "music", "food", "festival"), `location` as an Eventbrite slug, the `dateFilter` window that covers the dates (otherwise `all`), `startUrls: []`, `maxResults`, `includeDescription: false`, `includeOrganizer: false`.
   - Google Events (only when Eventbrite returns few events for the place, or the user asks): `searchQueries`, `location` as "City, Country", `dateFilter`, `maxResults`, `responseFormat: "concise"`.
   - AllTrails: a `mode` with its source (`park`, `city` and `state`, `country`, or `searchQuery`), filters the user gave, `maxItems`.
   - Tripadvisor: "things to do in <place>" or the user's interest with "in <place>", `location`, `hospitalityType: "attraction"`, `maxResults`, `includeReviews: false`, `maxReviewsPerListing: 0`.
3. **Estimate the cost** from the price table.
4. **Ask before the first paid run**, for example: "This runs Eventbrite Event Scraper, a paid Actor published by FuelMyAgent on Apify: about USD 0.06 for up to 20 events in Chicago next week, billed to your Apify account. Go ahead?" Wait for a yes; a request for things to do is not a yes. Ask again before any run estimated above USD 0.50 and before adding the Google Events fallback.
5. **Run, wait and fetch** as in the guide `fare-compare/guide.md` steps 6 to 8.
6. **Filter**: keep events whose `startDate` falls on the travel dates (in the event's own offset), drop past events and duplicates across topics, and keep trails with `isClosed: false` unless the user wants to see closures (mark closed ones).

## Answer format

- **Events** table, by date: Date and time (local, with the offset), Event, Venue and city, From price or Free, Link. Google Events rows show the card's `dateText` beside the parsed date and no price.
- **Trails** table: Trail, Park or area, Length (km and miles), Elevation gain, Difficulty, Est. time, Rating (reviews), Link; closed trails marked.
- **Attractions** table: Name, Rating /5 (reviews), Address, Link.
- Then: "Listings fetched <time and zone>. Ticket prices are the lowest published price at that time; check every tier, dates and availability on the event page. Nothing has been bought or booked. Check trail conditions and closures with the park before you go." and "Apify cost: about USD X for N listings in M runs, billed to your Apify account."

Offer the next step: restaurants nearby (`restaurant-finder/guide.md` guide), places to stay (`stay-finder/guide.md` guide), or a full trip plan (`trip-planner/guide.md` guide).

## When things go wrong

- Eventbrite events are from New York when the user asked elsewhere: `location` was missing. Rerun with the slug after the user agrees.
- Eventbrite returned events from a sample page: `startUrls` was not sent as `[]`. Say so; the rows were charged. Rerun with `startUrls: []` after the user agrees.
- Google Events returned events outside the window: its date filter is a hint; filter them out and say so.
- AllTrails returned a state's top trails instead of a park: the mode or source was wrong. Rerun with the right mode after the user agrees.
- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
