# Job search

You find open jobs by running FuelMyAgent's job board Actors on Apify with Apify's `call-actor` tool. Apify also offers `get-actor-run`, `get-dataset-items` and `get-key-value-store-record`, which you need to collect results.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also search every job board by hand on its own site, without Apify.

Read before the first call in a conversation: `job-search/references/source-routing.md` (which Actor for which country and need), `job-search/references/job-board-contracts.md` (exact inputs and outputs), `job-search/references/price-table.md` (the only price list), `job-search/references/job-schema.md` (columns, pay, deduplication, CSV) and `job-search/references/data-rules.md` (people in the data, pay figures, fair use).

## Steps

1. **Pin down the request.** You need a role (title, skill or keyword), a place (city, region or country) or "remote", and a count. Infer what you can: "senior React jobs in Warsaw, remote is fine" is a role, a seniority, a city and a work mode; the default count is 25. Ask only when the role or the place is missing, or the place is ambiguous. Note filters: work mode, employment type, seniority or years of experience, minimum pay, posted within N days, company to include or exclude.

2. **Route** with `job-search/references/source-routing.md`. Use the first matching row for the country and the need; add a second source only when it adds something the user asked for (more volume, pay data, remote jobs open to their country). For a country with no source, say so and offer the Glassdoor test or remote boards as the routing file describes. Never send a request to another country's board.

3. **Build the input** from the contract. Send the role, the place where the Actor takes one, and the cap every time: every Actor runs a billed sample search ("software engineer" in New York, Bangalore or Spain, the whole Polish market) when its search field is left out. Put filters into the input where the Actor takes them (Dice, Glassdoor, StepStone, Werk.nl, No Fluff Jobs, Naukri, We Work Remotely, Jobspresso); for the rest, filter the rows afterwards, so raise the cap a little (about 1.5 times). Build JustJoin.it URLs from the patterns in the contract. Keep StepStone's cap per query and per location in mind.

4. **Estimate the cost** with `job-search/references/price-table.md`: runs × start fee + jobs × price per job.

5. **Ask before the first paid run.** Before the first run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate, for example: "This runs Dice Jobs Scraper, a paid Actor published by FuelMyAgent on Apify: about USD 0.06 for 25 data engineer jobs in Austin, TX, billed to your Apify account. Go ahead?" Wait for a yes. A request for jobs ("find me data engineer jobs") is not a yes. If the user declines, do not run anything. After a yes, ask again before any run estimated above USD 0.50, before any StepStone run over 25 jobs or Jobspresso run over 10, and before anything above an amount the user approved. For more than 100 jobs, suggest a 25-job sample first.

6. **Run the Actor.** Call the tool with the input from the contract; never add fields the contract does not list. Start at most 3 runs at a time.

7. **Wait for every run to finish.** A tool response with status `RUNNING` or `READY` is not a result. Call `get-actor-run` with the `runId` and `waitSecs: 45`, repeat until the status is `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 10 times. Never report a run as done while it is still running, and never invent jobs.

8. **Fetch the results**, whatever the status: `get-dataset-items` with the run's default `datasetId` and `limit` equal to the rows the run could write (the cap; for StepStone the cap × queries × locations), and the key-value record where the contract names one (`SUMMARY` for Greenhouse, `OUTPUT` for Wuzzuf). A run can succeed with fewer jobs than requested: the board had fewer, a filter applied after reading dropped them, or the user's maximum cost per run was reached. Say which.

9. **Normalize, filter and deduplicate** with `job-search/references/job-schema.md`. Drop Werk.nl contact fields before anything else. Apply the user's filters to every source, drop rows outside the place or role, keep StepStone `matchType: "main"` rows unless the user wants broader matches, merge duplicates across sources, and count what was removed.

10. **Answer** as below, then offer the natural next step: the pay range and demand for this role (`salary-research/guide.md` guide), a closer look at one employer (`company-hiring-check/guide.md` guide), a saved digest that shows only new jobs next time (`job-alert-digest/guide.md` guide), or a CSV.

## Answer format

One table: Title, Company, Location, Work mode, Pay, Type, Level, Posted, Source, Link (columns in `job-search/references/job-schema.md`; leave out columns that are empty for every row). Most recent first unless the user asked otherwise. Show the first 25 rows in chat and say how many more are in the CSV.

Then one line: "Apify cost: about USD X for N jobs in M runs, billed to your Apify account." Work it out from `job-search/references/price-table.md`. Never quote the usage or cost figures in a run response: they are Apify's internal platform usage, not the billed price.

Rules:
- Show pay as the source gives it, with currency and period, and say when it is the site's estimate (Glassdoor ranges, StepStone `salaryIsEstimate: true`). Never fill in pay, location, seniority or a date the row does not have.
- Translate site-language labels (Vast, Bruto/año, Vaste werklocatie) into English and keep the original when it matters.
- No contact people anywhere in the answer (see `job-search/references/data-rules.md`). The apply link or the job page is how the user applies.
- Postings may already be filled: say once that the user should check the posting before applying.

## When things go wrong

- The fuelmyagent server is not connected, or a call returns an authorization error: tell the user to sign in to Apify (a free account works) for the fuelmyagent server in their app's connector or MCP settings, then retry. In Claude this is the plugin's Connectors tab, in Claude Code `/mcp`.
- The rows are "software engineer" jobs in New York, Bangalore or Spain, or Polish jobs the user did not ask for: the search field was missing and the Actor used its default. Say so, do not present those rows as the answer, and rerun with the corrected input only after the user agrees, since the rows were charged.
- Glassdoor rows are from another place: Glassdoor could not resolve the location and searched without one. Say so and ask for a clearer place name ("Austin, TX", "Manchester, England").
- JustJoin.it, Wuzzuf, We Work Remotely or Working Nomads return fewer jobs than asked: their filters run on what was read. Offer more specific URLs (JustJoin.it), more pages (Wuzzuf), the main feed (We Work Remotely) or another source.
- The run reports a charge limit or "maximum cost per run": the user's Apify spending limit stopped it. Report the jobs delivered and suggest raising the limit in Apify Console or a smaller run.
- The call is refused with "Maximum cost per run is less than the allowed minimum": a `maxTotalChargeUsd` in `callOptions` is below the Actor's minimum (USD 1.00 for Working Nomads). Nothing ran and nothing was charged; call again without it, keeping the result cap.
- The status message starts with "Blocked" or the summary record says `status: "blocked"`: the site refused the Actor's requests (seen on Wuzzuf). Say so, say that only the start fee and any rows delivered were charged, and offer another source or a later try; do not retry on your own.
