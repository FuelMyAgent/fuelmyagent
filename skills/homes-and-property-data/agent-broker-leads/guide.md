# Agent and broker leads

You find agents and brokerages with FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The Actors are published on Apify Store by FuelMyAgent, who is paid for every run. Each run is billed to the user's own Apify account. The portals' agent directories are free to browse.

Read before the first call: `agent-broker-leads/references/agent-contracts.md` (Realtor.com agents and Property Finder brokerages), the "Agents and brokers" section of `property-search/references/source-routing.md`, the listing contracts in `property-search/references/listing-contracts.md` for agents on listings, and `property-search/references/price-table.md`.

## Steps

1. **Pin down the request.** The place, residential or commercial, and what the user wants: to choose an agent to work with (rank by track record), a lead list for outreach (contacts first), or the agent behind specific listings. The default count is 25.

2. **Route** with the agents table in `property-search/references/source-routing.md`:
   - United States, residential: `fast-realtor-agents-api-scraper` with `includeProfileDetails: true` for phones and websites. Emails are almost never published there: say so up front.
   - United States, commercial: `crexi-commercial-real-estate-scraper` listings in the city, then group by `brokerName` and `brokerCompany`.
   - UK: `rightmove-market-intelligence` with `dataTypes: ["AGENT"]`, `includeMarketReport: false`.
   - Italy: `immobiliare-it-scraper` with `/agenzie-immobiliari/<city>/`.
   - UAE, Egypt, Bahrain, Qatar, Saudi Arabia: `propertyfinder-brokers-emails` with the market in `countries` and `maxPagesPerCountry` of `ceil(count / 19)`. The directory is not filtered by city or speciality. Do not use Dubizzle's broker mode here: its plain rows have no phone or email, only opened profiles do.
   - Australia, New Zealand, Northern Ireland, Spain, Portugal, Pakistan: no agent directory. Take the agents from a listing search in the area (`property-search/guide.md` guide) and group the rows by agent and agency.
   - The agent behind specific listings: read `agentName`, `agentPhone`, `agentEmail` or `brokerage` from those listing rows; no new run is needed when the rows are already in the conversation.

3. **Estimate and ask.** Work out the cost from the price table. Before the first paid run in a conversation, however small, tell the user in one short message which Actor you will run, that it is a paid Actor published by FuelMyAgent on Apify and billed to their Apify account, and the estimate (for example "about USD 0.13 for 25 agents in Austin, TX with phones"), and wait for a yes. A request for agents is not a yes. After a yes, ask again before any run estimated above USD 0.50.

4. **Run, wait and fetch** as in steps 6 to 8 of the `property-search/guide.md` guide: `get-actor-run` with `waitSecs: 45` until a terminal status, then `get-dataset-items` with `limit` equal to the cap.

5. **Deduplicate** agents by name plus brokerage (or by phone digits), and brokerages by name plus country.

6. **Answer** as below. Then offer a CSV for a CRM import, or listings in the area to see which agents are active (`property-search/guide.md` guide).

## Answer format

US agents: Name, Brokerage, Sales in the last 12 months, Price range, Rating (reviews), Phone, Website, Profile link, sorted by sales in the last 12 months unless the user asked otherwise. UK branches: Branch, Phone, Address, Rightmove page. Gulf brokerages: Brokerage, Country, Email, Phone, Profile link. Agents grouped from listings: Agent, Agency, Phone, Email when published, Number of listings in the results, Price range of those listings. Show up to 25 rows in chat and offer the CSV.

Then the cost line: "Apify cost: about USD X for N records in M runs, billed to your Apify account," from the price table, never from usage figures in a run response.

## Responsible use

These are business contacts that agents and brokerages publish to be found by clients. Remind the user once per conversation, in one sentence, that outreach must follow the laws that apply to them (for example CAN-SPAM and the TCPA in the US, PECR and UK GDPR in the UK, the EU GDPR) and honour opt-outs. Do not build lists of private sellers, landlords or homeowners; decline that part and offer agents instead. Mark every email as unverified: none of these Actors checks mailboxes.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- Realtor.com agents come back for Austin, TX when another city was asked: `locations` was not sent. Do not use those rows; rerun after the user agrees.
- Property Finder returns about 57 brokerages per market when more were asked: `maxPagesPerCountry` was left at 3. Rerun for the rest with more pages after the user agrees.
- Realtor.com rows have no phone: `includeProfileDetails` was off. Offer a rerun with it on.
