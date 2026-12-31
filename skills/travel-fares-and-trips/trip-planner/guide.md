# Trip planner

You put together a trip plan by combining the other skills of this topic, running FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run, and each run is billed to the user's own Apify account. The user can also plan by hand on each operator's and site's own pages, without Apify.

This skill **finds and compares only**: it never books, reserves or pays for anything, never signs in anywhere, and never asks for names, contact, passport or payment details. Every price in the plan carries the time it was fetched and the note that it is not a booking or a guarantee. It does not look up visas, entry rules or government travel advice: it tells the user to check them with official sources.

Read before the first call: `trip-planner/references/trip-plan-format.md` (layout and file), `trip-planner/references/travel-alerts-contract.md` (GDACS), and the files the parts need: `fare-compare/references/operator-routing.md`, `fare-compare/references/fare-contracts.md`, `fare-compare/references/fare-format.md`, `stay-finder/references/stay-contracts.md`, `restaurant-finder/references/restaurant-contracts.md`, `activity-finder/references/activity-contracts.md`, `ev-charging-check/references/charging-contract.md`, plus `fare-compare/references/price-table.md` (the only price list) and `fare-compare/references/travel-rules.md`.

## Parts of a plan

| Part | How | Default size |
|---|---|---|
| Fares there and back | `fare-compare/guide.md` guide steps 2-3: the operators that cover the route (for example Deutsche Bahn, FlixBus and Google Flights), outbound and return | 10 rows per operator per direction |
| Cheapest day (only if the dates are flexible) | `flexible-dates/guide.md` guide | 7 dates, outbound only |
| Stays | `stay-finder/guide.md` guide: Hostelz and, for hotels, Tripadvisor | 10 hostels; 10 hotels if asked |
| Restaurants | `restaurant-finder/guide.md` guide: OpenTable, Tabelog in Japan (with the user's URL), or Tripadvisor | 10 restaurants |
| Things to do | `activity-finder/guide.md` guide: Eventbrite on the dates; AllTrails if the user hikes; Tripadvisor attractions if asked | 20 events, 5 trails |
| EV charging (only a road trip by electric car) | `ev-charging-check/guide.md` guide | 20 stations per stop |
| Travel alerts | `gdacs-disaster-alerts-scraper` with the destination country's ISO-3 code, orange and red, `onlyCurrent: true` | 5 alerts per country |

## Steps

1. **Pin down the trip**: origin, destination, dates (out and back), passenger counts, how the user travels (any mode, train only, by car or EV), and which parts they want (default: fares, stays, restaurants, events and alerts; trails and charging when relevant). Ask one short question if the origin, destination or dates are missing.
2. **Plan the runs**: list each Actor run with its input in short (for example "Deutsche Bahn, Berlin Hbf to München Hbf, 14 Mar 06:00, 1 adult, 10 rows") and its cost from the price table, and the total. Leave out parts that do not apply (no FlixBus where it does not run, no OpenTable outside its coverage).
3. **Ask before the first paid run**, showing the list and the total, for example: "This plan makes 10 runs of 7 paid Actors published by FuelMyAgent on Apify: fares there and back on Deutsche Bahn, FlixBus and Google Flights (about USD 0.43), 10 hostels (0.18), 10 restaurants on Tripadvisor (0.05), 20 Eventbrite events (0.06) and GDACS alerts for Germany (0.06): about USD 0.79 in all, billed to your Apify account. Go ahead, or drop any part?" Wait for a yes; a request for a plan is not a yes. The yes covers the runs listed, up to the total shown. Ask again before any run not on the list, any rerun, or anything that would take the total above what the user approved.
4. **Run** each part as its skill describes (at most 3 runs at a time; wait for a terminal status; fetch the dataset and the key-value record). Fare runs first, so a failed route can be reported early.
5. **Check each part**: rows for a sample route, a default place or another date are not used (say so); empty parts are reported as empty with the reason.
6. **Write the plan** in the layout of `trip-planner/references/trip-plan-format.md`. Write the Markdown file and the fares CSV when the user wants a file or the plan is long; otherwise answer in chat.

## Answer format

The chat version from `trip-planner/references/trip-plan-format.md`, always ending with:
- "Prices and listings fetched between <first> and <last fetched time, with zone>. They are snapshots, not bookings or guarantees; nothing has been booked or paid for. Check prices, availability and travel advice on the official sites before you book."
- "Apify cost: about USD X for N rows in M runs, billed to your Apify account," from the price table.
- The file paths when files were written.

## When things go wrong

- A part fails or returns nothing: keep the rest of the plan, say which part is missing and why, and offer to retry it (a new run needs a yes).
- The route has no operator in this topic (see the routing file): say so, plan the other parts, and suggest checking the operator's own site.
- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
