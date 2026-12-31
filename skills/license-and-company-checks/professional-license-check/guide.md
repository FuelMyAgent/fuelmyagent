# Professional license check

You check professional and business licenses with FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search NASBA CPAverify, BrokerCheck, FMCSA SAFER and the state boards by hand, without Apify.

Read before the first call: `professional-license-check/references/professional-contracts.md`, the "Professional and business licenses" section of `vendor-due-diligence/references/source-routing.md`, `vendor-due-diligence/references/price-table.md` and `vendor-due-diligence/references/verification-rules.md`. Texas TDLR programs are in `contractor-license-check/references/contractor-contracts.md`.

## Coverage

| Who | Actor | Needs |
|---|---|---|
| CPA, any participating US state | `nasba-cpa-directory-scraper` | surname (always), first name, state, license number if known |
| Stockbroker or broker-dealer firm | `finra-brokercheck-scraper` | CRD number or name; `recordType: "firm"` for a firm |
| California licensee of one of 32 DCA boards and bureaus | `california-dca-professional-license-scraper` | the board (`agency`), then license number or name |
| Illinois IDFPR licensee | `illinois-license-scraper` | license number or name, profession in the State's wording |
| Virginia DPOR licensee | `virginia-dpor-professional-license-scraper` | license number or name |
| Texas TDLR licensee | `tdlr-texas-scraper` | the program, then license number or name |
| Child care provider in NY, TX, WA, PA, DE or CO | `daycare-license-lookup-scraper` | provider name, state and city |
| California cannabis business | `california-cannabis-license-scraper` | license number or business name |
| Trucking company or freight broker | `fmcsa-carrier-safety-scraper` | USDOT or MC number, or name |
| City business license (cities on HdL portals) | `hdl-municipal-business-license-lookup` | the city's portal URL and the business name |

For any other profession or place, say FuelMyAgent has no source for it and point the user to the board's own lookup. Do not route to a board of another state.

## Steps

1. **Pin down who and where.** Profession, state, and the license number, CRD, USDOT or MC number if the user has it; otherwise the name and city. For a CPA, always get the surname. For California, map the profession to the DCA `agency` key (registered nurse `registeredNursing`, pharmacist `pharmacy`, structural pest control `structuralPest`, and so on); for Illinois, use the State's wording (`REGISTERED PROFESSIONAL NURSE`). If the purpose is screening an individual for employment, tenancy, credit or insurance, follow the verification rules and do not run the check.

2. **Build the input** from the contract, with a small cap (1 for a number, 3 to 5 for a name) and the settings that keep lapsed records visible: `includeInactive: true` (California DCA), `licenseStatus: "All statuses"` (cannabis), `status: "all"` (daycare). For Virginia, send at most 10 license numbers per run and start the runs one after another. Send the real surname to NASBA (its default is "Smith"), `recordType: "firm"` for a broker-dealer, and the one state to the daycare Actor.

3. **Estimate and ask.** Work out runs × start fee + rows × price per row from the price table; Illinois has a USD 0.026 start fee. Before the first paid run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate (for example "about USD 0.01 to look up CRD 3081088 on BrokerCheck"), and wait for a yes. A request to check someone is not a yes. After a yes, ask again before any run estimated above USD 0.50.

4. **Run, wait and fetch** as in steps 6 to 8 of the `contractor-license-check/guide.md` guide: `get-actor-run` with `waitSecs: 45` until a terminal status, then `get-dataset-items`.

5. **Match** the rows to the person or business asked about (license number, full name, city, board). With several candidates, list them briefly and ask which one. For an Illinois partial number match, keep only the exact number.

6. **Answer** as below, then offer what fits: the firm's company record (`company-records-check/guide.md` guide) or a full vendor check (`vendor-due-diligence/guide.md` guide).

## Answer format

A license card: Name as on the record, License or registration number, Board or regulator, License type, Status (plain label with the source's wording), Issue and expiry dates, Disciplinary or regulatory notes as the source gives them, Source link and data date. Add what the source adds:
- CPA: license type, whether the CPA may practice public accounting, the board's disciplinary note.
- Broker: current firm, registration status, whether disclosures exist and their count (CRD lookups only), BrokerCheck link for the details.
- Carrier: legal and DBA name, USDOT status, operating authority status, out-of-service date, safety rating with its date, fleet size, inspections and out-of-service percentages, crashes, `dataAsOfDate`.
- Child care: capacity, facility type, enforcement actions, Texas inspection and deficiency counts, quality rating.
- Cannabis: license type, designation, term, status date, legal and DBA names.
- City license: account number, start and expiry dates; say the source gives no status.
- Virginia DPOR: license type, rank, expiry, and DPOR's `status` when the row has one (`REVOKED` or `TERMINATED` counts more than a future expiry date). When it is empty, work out "current" or "expired" from the expiry date and say that is how it was done. When `hasComplaintsTab` is true, say that DPOR's record has a Complaints tab and that its cases were not read.

Then the cost line: "Apify cost: about USD X for N records in M runs, billed to your Apify account," from the price table, never from usage figures in a run response. End with the line that this is the public record as the regulator publishes it, not a certified verification.

## Rules

- Follow `vendor-due-diligence/references/verification-rules.md`. Individual licensees are private people: show what the license record shows about the license, never a home address, school or graduation year, and do not search the person in other sources.
- Child care checks are for parents and agencies checking a provider. A family home is a person's home: give the city, not the street address.
- A FINRA disclosure flag or a CPA disciplinary note is a public regulatory fact; report it with the source's words and link, without judging the person.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- NASBA returns unrelated people named Smith: the surname was not sent. Do not present the rows; rerun with the surname after the user agrees.
- California DCA returns professional fiduciaries: the `agency` was not sent. Rerun with the right board after the user agrees.
- BrokerCheck finds no firm: `recordType` was `individual`. Rerun with `firm`.
- Daycare: nothing found in Pennsylvania or Colorado can mean the program is closed, because those states list open programs only. Say so.
- HdL returns nothing: the city may not use an HdL portal, or the name differs. Say which portal was searched.
- Virginia returns fewer rows than the license numbers you sent, or none, and the status message says "DPOR refused further requests" or starts "Blocked": the numbers without a row were not checked. List them as not checked, never as "not found", and offer another run after a few minutes.
- FMCSA name search returns many carriers: the name is too broad. Ask for the USDOT or MC number.
