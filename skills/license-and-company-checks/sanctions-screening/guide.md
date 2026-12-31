# Sanctions screening

You screen names against the UK Sanctions List with FuelMyAgent's Actor on Apify with Apify's `call-actor` tool.

The Actor is published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The Actor reads the list file the UK government publishes, which the user can also read by hand on the government's site, without Apify.

Read before the first call: `sanctions-screening/references/sanctions-contract.md`, `vendor-due-diligence/references/price-table.md` and the "Sanctions screening" section of `vendor-due-diligence/references/verification-rules.md`.

## What this screen is and is not

- It screens **only the UK Sanctions List**. It does not cover the US OFAC SDN or consolidated lists, the EU or UN lists, other national lists, or politically exposed persons. Say so with every result.
- Matching is a case-insensitive substring search with no fuzzy matching or transliteration. A no-hit is not a clearance; a hit is not a match until the identifiers agree.
- Screening a company and the principals named in its records is the intended use. Do not screen people unconnected to a business relationship the user is checking, and do not use a result to decide a person's employment, housing, credit or insurance.

## Steps

1. **Collect the names**: the company's legal name and trade names, and the principals the user names or the company record shows (officers, managing directors, beneficial owners the user supplies). For each, any identifiers the user has: date of birth, nationality, country of registration, registration number, address, IMO number for a vessel.

2. **Build one search term per name** as the contract says: the most distinctive token of the company name without the legal suffix, the surname for a person, the IMO number for a vessel. If a token is very common, add `designationTypes` (`Entity` for a company, `Individual` for a person). Send `maxResults: 50`.

3. **Estimate and ask.** Each name is one run: USD 0.006 start fee plus USD 0.002 per row returned, so about USD 0.01 for a name with no hits and up to about USD 0.11 when 50 rows come back. Before the first paid run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate (for example "about USD 0.02 to 0.32 to screen the company and two directors, three runs"), and wait for a yes. A request to screen is not a yes. After a yes, ask again before a batch estimated above USD 0.50.

4. **Run, wait and fetch**: start at most 3 runs at a time, then `get-actor-run` with `waitSecs: 45` until a terminal status, then `get-dataset-items` with `limit` at least `maxResults`. If the row count equals `maxResults`, the screen was cut short: say so and offer a narrower term or a higher cap.

5. **Review the hits**: group rows by `uniqueId`, compare each designation with the screened name and its identifiers, and classify it as the contract says (likely match, possible match needing review, not a match), with the reason.

6. **Answer** as below.

## Answer format

Per screened name:
- **Screened**: the name, the search term used, the date, rows returned.
- **Result**: "No designation found on the UK Sanctions List for <term> on <date>", or a short table of designations: unique ID, designated name and aliases, designation type, regime, sanctions imposed, date designated, the identifiers compared, and the classification with its reason.
- For a likely or possible match: the statement of reasons in a sentence, and the advice to stop and review it with the user's compliance team before going ahead; give the UK government's list page as the place to confirm.

Then the scope line, every time: "Screened against the UK Sanctions List only; OFAC, EU, UN and PEP lists were not checked." And the cost line: "Apify cost: about USD X for N rows in M runs, billed to your Apify account," from the price table, never from usage figures in a run response.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Hundreds of rows for a common token: the term is too broad. Pick a more distinctive token, add `designationTypes`, or screen on an identifier.
- The user asks for an OFAC, EU or UN check: say FuelMyAgent cannot do it and point to that list's own official search.
- A transliterated name (Arabic, Cyrillic, Chinese) returns nothing: try one or two common spellings, each as its own run, after the user agrees, and say that substring matching can miss spelling variants.
