# Job alert digest

You turn a job search into a saved search the user can re-run, and on each re-run show only what changed, with FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also check each board's own site by hand, without Apify.

Read before the first call: `job-alert-digest/references/digest-format.md` (saved-search file, date fields, digest layout), `job-search/references/source-routing.md`, `job-search/references/job-board-contracts.md`, `company-hiring-check/references/company-contracts.md` (for company boards), `job-search/references/price-table.md`, `job-search/references/job-schema.md` and `job-search/references/data-rules.md`.

## Steps

1. **Find or create the saved search.** If the user names a digest, look for `job-digest-<name>.json` in the working folder (or ask them to attach it in a chat app). If there is none, build one: work out the role, place or remote, filters and sources exactly as in the `job-search/guide.md` guide (or the company boards, as in the `company-hiring-check/guide.md` guide), and pick a short name with the user. Keep it to one to three sources and a cap of 20 to 50 each.

2. **Estimate and ask.** Work out the cost of one run from the price table. Before the first run in a conversation, tell the user which Actors the digest runs, that they are paid Actors published by FuelMyAgent on Apify and billed to their Apify account, and the estimate per run, for example: "This digest runs We Work Remotely and No Fluff Jobs, paid Actors published by FuelMyAgent on Apify: up to 30 jobs each, about USD 0.16 a run at most and usually less, billed to your Apify account. Go ahead with today's run?" Wait for a yes; asking for a digest is not a yes. Record the approved per-run amount in `approvedBudgetPerRunUsd`. Ask again whenever a run would cost more than that.

3. **Build the inputs for this run** from `runs`, with the date field from `job-alert-digest/references/digest-format.md` set from `lastRunOn` (none on the first run). Send the search field and the cap every time.

4. **Run, wait and fetch** as in the `job-search/guide.md` guide: at most 3 runs at a time; `get-actor-run` with `waitSecs: 45` until a terminal status (up to 10 times); `get-dataset-items`. Never treat a run that is still running as finished, and never invent jobs.

5. **Compare.** Normalize and deduplicate the rows with `job-search/references/job-schema.md` (drop Werk.nl contact fields first), apply the saved `filters`, then compare with `seen`: rows whose key is not there are new; rows already there with a different pay or work mode are changed. For company boards read in full, keys in `seen` that are missing now are "no longer listed"; for capped searches, do not report missing jobs, because they may only have fallen outside the cap.

6. **Write the digest** in the layout of `job-alert-digest/references/digest-format.md` and update the saved file: add new keys, update `lastSeen` and changes, set `lastRunOn`, append to `history` (date, rows returned, new count, estimated cost from the price table), and drop entries not seen for 90 days. In a chat app, give the user the updated file to keep.

7. **Offer the next step**: open one new job's posting, a pay check for the role (`salary-research/guide.md` guide), or a look at a company that appears often (`company-hiring-check/guide.md` guide).

## Re-running on a schedule

The skill does not create schedules itself.

## Rules

- Keep the same inputs between runs, so "new" means new postings, not a different question. If the user changes the search, start a new saved search or reset `seen` and say so.
- No contact people, descriptions or personal data in the saved file or the digest (see `job-search/references/data-rules.md`).
- The first run of a digest shows every job it finds as new; say so.
- "Apify cost: about USD X for this run, billed to your Apify account." from the price table, never from a run's usage figures.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- The saved file is missing or unreadable: say so and offer to rebuild the search; the first run after that shows everything as new.
- One source fails: write the digest from the others, say which failed, and do not mark that source's earlier jobs as no longer listed.
- Rows from a default sample search: the search field was missing from the saved input. Fix the saved input, leave those rows out, and tell the user the run was charged.
