# Skills to learn

You match the skills employers ask for to edX courses, with FuelMyAgent's edX Actor on Apify with Apify's `call-actor` tool.

The Actor is published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The user can also browse edX by hand, without Apify.

Read before the first call: `skills-to-learn/references/course-contract.md` (the edX input, topic slugs and output), `job-search/references/price-table.md` and `salary-research/references/salary-method.md` (how skills are counted from postings).

## Steps

1. **Get the skills.** Use the skills list from a `salary-research/guide.md` answer in this conversation, a list the user gives, or skills the user reads off postings they have. If there is none, offer to run the `salary-research/guide.md` guide for the role first (its own cost and consent apply), or ask the user to list the skills. Ask which skills the user already has, and drop those.

2. **Pick up to three skills** to start with, the most asked for first, and map each to an edX topic slug from `skills-to-learn/references/course-contract.md` (`python`, `machine-learning`, `data-analysis`, `computer-science`, `excel`, and so on). For a skill with no known slug, use `searchQuery` with `"topic": ""`, and say the Actor may not find a topic page for it.

3. **Estimate and ask before the first paid run.** One run per skill, 10 courses each by default. Tell the user in one short message that this runs edX Courses Scraper, a paid Actor published by FuelMyAgent on Apify, billed to their Apify account, and the estimate, for example: "This runs edX Courses Scraper, a paid Actor published by FuelMyAgent on Apify: 10 courses each for Python, SQL and Airflow, about USD 0.17, billed to your Apify account. Go ahead?" Wait for a yes; a question about what to learn is not a yes.

4. **Run** with `topic` (or `searchQuery` and `"topic": ""`), `maxResults` and `includeDetails: true`; always send the topic, because the Actor's default topic ("python") is billed. Start at most 3 runs at a time. **Wait** with `get-actor-run` (`waitSecs: 45`, up to 10 times) until a terminal status, then fetch with `get-dataset-items`. Never invent courses.

5. **Choose and answer.** Per skill, pick three to five courses that fit the user's level (Beginner first for a new skill), mixing providers, and show them as below.

## Answer format

```
## Courses for <role>: <skills>

### <Skill> (asked for in <x>% of the <role> postings in the sample) <- when the share is known
| Course | Provider | Level | Length | Effort | Type | Link |
```

Then: "edX does not publish prices, ratings or start dates in this data: check each course page for cost and dates. Apify cost: about USD X for N courses in M runs, billed to your Apify account." from the price table, never from a run's usage figures.

Rules:
- Show only what the rows give; never rate a course, invent a price, or say a course guarantees a job.
- Courses are a suggestion for learning the skill, not advice that a role needs a particular certificate.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- A skill returns no courses: there is no edX topic page for it. Say so and suggest a broader topic (for example `data-analysis` for a specific BI tool).
- Python courses come back for another skill: the topic was not sent and the Actor used its default. Leave them out and tell the user the run was charged.
