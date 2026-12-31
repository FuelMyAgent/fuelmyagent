# FuelMyAgent plugins

One marketplace for every [FuelMyAgent](https://fuelmyagent.com) plugin. The plugins are free and open source: your AI agent fetches live web data and hands back one clean table. Lookups run as Apify Actors on your own Apify account: Apify bills each result and, for most sources, a start fee per run.

## One plugin for everything, or one for one job

- **`fuelmyagent`** has the jobs of the first eleven single plugins in one: 12 skills, 66 guides, 8 ready-made workflows and 359 scrapers, with one install and one Apify sign-in. Install it if you want more than one job.
- **A single plugin** from [the table below](#plugins) does one job. Install it if you want just that job.
- **Four single plugins are newer** and not part of `fuelmyagent` yet: `finance-markets-data`, `software-market-research`, `b2b-prospecting` and `scholarly-research`. `fuelmyagent` can start their scrapers through its `live-web-data` skill, but it does not have their detailed guides.
- **Not both.** With `fuelmyagent` and one of the first eleven installed together, your AI sees the same skills twice. Install one or the other. The four newer plugins can be installed beside `fuelmyagent`.

The skills of `fuelmyagent`:

| Skill | What it does |
|---|---|
| `package-tracking` | Track parcels and containers, and sort out late ones |
| `local-business-leads` | Local business lists with phones, sites and emails |
| `competitor-ads-and-social-trends` | Competitor ads, social trends and customer voice |
| `product-prices-and-suppliers` | Prices, best sellers, store audits and suppliers |
| `ai-search-visibility` | See if AI assistants mention your brand, and fix it |
| `homes-and-property-data` | Homes, sold prices, records and neighborhoods |
| `license-and-company-checks` | Licenses, company records and UK sanctions |
| `jobs-and-salaries` | Open jobs, company hiring and pay ranges |
| `travel-fares-and-trips` | Train, bus and flight fares, and whole trip plans |
| `used-cars-and-equipment` | Used cars, auctions, EV specs and heavy equipment |
| `second-hand-and-resale` | Second-hand listings and resale prices |
| `live-web-data` | Any other website or public source |

## Install

The examples install `fuelmyagent`. For a single plugin, use its install name from [the table below](#plugins) instead.

### Claude Code

```bash
claude plugin install fuelmyagent --marketplace FuelMyAgent/fuelmyagent
```

This needs Git and Claude Code 2.1.292 or newer (`claude update`). On an older version, use two commands:

```bash
claude plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
claude plugin install fuelmyagent@fuelmyagent
```

### Claude app (chat and Cowork)

1. [Add FuelMyAgent to Claude](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=fuelmyagent), or press **Add** beside a single plugin in [the table below](#plugins). Claude's **Add marketplace** window comes up with the address filled in.
2. Press **Sync**.
3. Choose the plugin and press **Add**.
4. Add the FuelMyAgent connector once. In the Claude app, open **Customize > Connectors**, choose **Add custom connector**, name it `FuelMyAgent` and paste `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`. On a Team or Enterprise plan, an owner adds it once for the organization in **Organization settings > Connectors**, and each member then presses **Connect**. That one connector serves `fuelmyagent` and every single plugin, and Apify's own connector can stay on beside it.

To do it by hand, open **Customize > Plugins**, choose **Add > Add marketplace > Add from a repository** and enter `FuelMyAgent/fuelmyagent`.

### OpenAI Codex

Needs Codex CLI 0.142 or newer (`codex update`).

```bash
codex plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
codex plugin add fuelmyagent@fuelmyagent
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
copilot plugin install fuelmyagent@fuelmyagent
```

### Factory Droid

```bash
droid plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
droid plugin install fuelmyagent@fuelmyagent --scope user
```

### Augment (Auggie CLI)

```bash
auggie plugin marketplace add FuelMyAgent/fuelmyagent
```

Then run `/plugins` in Auggie and enable the plugin you want.

### Gemini CLI

```bash
gemini extensions install https://github.com/FuelMyAgent/fuelmyagent
```

Qwen Code installs the same extension:

```bash
qwen extensions install FuelMyAgent/fuelmyagent:fuelmyagent
```

### Grok Build

```bash
grok plugin install FuelMyAgent/fuelmyagent --trust
```

`--trust` confirms that you trust the plugin; without it, Grok installs nothing.

### OpenCode and other agents that read skills

```bash
npx skills add FuelMyAgent/fuelmyagent
```

Then add the server below in the agent's MCP settings as a remote (streamable HTTP) server named `fuelmyagent`, with OAuth. In OpenCode:

```bash
opencode mcp add fuelmyagent --url "https://mcp.apify.com/?tools=call-actor,fetch-actor-details"
```

```bash
opencode mcp auth fuelmyagent
```

The server address:

```
https://mcp.apify.com/?tools=call-actor,fetch-actor-details
```

### Hermes Agent

`fuelmyagent` is not offered for Hermes here. Hermes has its own bundle, [FuelMyAgent/fuelmyagent-hermes](https://github.com/FuelMyAgent/fuelmyagent-hermes), and each single plugin's README shows how to install that plugin in Hermes.

### Then connect Apify

Connect the plugin's server. Your browser opens, and you sign in to Apify there. The server of `fuelmyagent` is called `fuelmyagent`; a single plugin's server name is in [the table below](#plugins).

| Agent | Connect the server |
|---|---|
| Claude Code | run `/mcp`, choose `fuelmyagent`, then **Authenticate** |
| Claude app | open **Customize > Connectors**, choose the FuelMyAgent connector and press **Connect** |
| OpenAI Codex | `codex mcp login fuelmyagent` |
| GitHub Copilot CLI | run `/mcp auth fuelmyagent` in a session |
| Gemini CLI and Qwen Code | run `/mcp auth fuelmyagent` in a session |
| Grok Build | open `/mcps`, select `fuelmyagent` and press `i` |
| Other agents | open the agent's MCP servers and sign in to `fuelmyagent` |

In the browser:

1. If you are not signed in to Apify yet, sign in or create a free account.
2. On the page **Sign in with Apify**, click your account.
3. On the next page, **Claude Code asks for permission** (or the name of your AI app), click **Allow access**.

What you will see on the way:

- Both pages ask for full access to your Apify account. This access goes to your AI app, not to FuelMyAgent. You can remove it at any time in Apify, under **Settings > API & Integrations**.
- With Claude Code, the second page has an orange notice: Apify has not verified the application, and you should allow access only if you trust `claude.ai`. The notice is about Claude Code, not about the plugin. Other AI apps can show the same notice with their own address.
- Before you sign in, Claude Code shows "couldn't load tools" beside the server. That is normal.

Free Apify accounts include monthly usage credit, so you can try a plugin without adding a card.

### Make your AI use it

For some questions, an AI does a normal web search instead of opening FuelMyAgent. There are two ways to change that:

- Start your request with "Use FuelMyAgent to ...".
- Or, with the plugin `fuelmyagent`, add this line to the file with your standing instructions: `CLAUDE.md` for Claude Code, `AGENTS.md` for Codex, `GEMINI.md` for Gemini CLI.

```
When I ask for live data from websites (prices, listings, business lists, jobs, parcels, reviews, statistics, public records), open the matching FuelMyAgent skill first. Use a web search only when no FuelMyAgent skill fits.
```

A scraper run costs money on your Apify account, a web search does not. Your AI still asks before it starts runs that can cost more than USD 0.50 together.

## Plugins

| Plugin | Install name | Server | Claude app | What your agent can do |
|---|---|---|---|---|
| [Package Tracker](https://github.com/FuelMyAgent/trackbuddy-parcel-tracker) | `trackbuddy-parcel-tracker` | `package-tracking` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=trackbuddy-parcel-tracker) | Track parcels from DHL, FedEx, UPS, Amazon Shipping, Maersk and 1,000+ carriers via 17TRACK, and flag the late ones in a whole list |
| [Local Business Leads](https://github.com/FuelMyAgent/local-business-leads) | `local-business-leads` | `business-leads` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=local-business-leads) | Build lead lists for any business type in any city, with phones, websites, ratings and, for five niches, business emails |
| [Social Media & Ad Library Research](https://github.com/FuelMyAgent/social-media-ad-research) | `social-media-ad-research` | `social-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=social-media-ad-research) | See what a brand advertises on Meta, TikTok, LinkedIn and Google, what trends on YouTube and Reels, and what Reddit says |
| [E-commerce Product & Price Research](https://github.com/FuelMyAgent/ecommerce-product-research) | `ecommerce-product-research` | `ecommerce-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=ecommerce-product-research) | Find where a product is cheapest across Amazon, Walmart, Target, eBay and Google Shopping, audit a Shopify store, find Alibaba suppliers |
| [AI Visibility Tracker & GEO Audit](https://github.com/FuelMyAgent/ai-visibility-geo-audit) | `ai-visibility-geo-audit` | `ai-visibility` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=ai-visibility-geo-audit) | See whether ChatGPT, Gemini, Perplexity and Claude mention your brand, which sources they cite instead, and what to fix |
| [Real Estate Research](https://github.com/FuelMyAgent/real-estate-research) | `real-estate-research` | `property-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=real-estate-research) | Find homes for sale and to rent in 11 countries, check sold prices and comps, pull property records, get US neighborhood reports |
| [Business Verification](https://github.com/FuelMyAgent/business-verification) | `business-verification` | `business-records` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=business-verification) | Check contractor and professional licenses, company registry records and UK sanctions, and build due-diligence reports from public records |
| [Job Market Research](https://github.com/FuelMyAgent/job-market-research) | `job-market-research` | `job-market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=job-market-research) | Search jobs on 13 boards, see what a company is hiring for, benchmark pay, send job digests |
| [Travel Fare Finder](https://github.com/FuelMyAgent/travel-fare-finder) | `travel-fare-finder` | `travel-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=travel-fare-finder) | Compare train, bus and flight fares, find the cheapest day and plan trips. Never books |
| [Vehicle & Equipment Market](https://github.com/FuelMyAgent/vehicle-equipment-market) | `vehicle-equipment-market` | `vehicle-market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=vehicle-equipment-market) | Search used cars in the US, Europe, New Zealand and the Gulf, check a fair price, follow auctions, price heavy equipment. Never bids or buys |
| [Resale & Classifieds](https://github.com/FuelMyAgent/resale-classifieds) | `resale-classifieds` | `resale-listings` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=resale-classifieds) | Search second-hand listings in eight countries, compare used phone prices, check resale and collectibles prices. Never buys, bids or contacts sellers |
| [Finance & Markets Data](https://github.com/FuelMyAgent/finance-markets-data) | `finance-markets-data` | `market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=finance-markets-data) | Look up stock, ETF and crypto quotes, FRED and IMF economic figures, 13F holdings, fund ratings and market news. Data only: no advice, no trading |
| [Software Market Research](https://github.com/FuelMyAgent/software-market-research) | `software-market-research` | `software-market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=software-market-research) | Turn App Store and Google Play reviews into counted themes, list software alternatives, find GitHub repositories, see what developers ask, get tech news |
| [B2B Prospecting](https://github.com/FuelMyAgent/b2b-prospecting) | `b2b-prospecting` | `prospecting-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=b2b-prospecting) | Look up LinkedIn company pages from your links, shortlist agencies on Clutch, add company data and a fit score to your lead list, flag throwaway email domains. Never sends messages |
| [Scholarly Research](https://github.com/FuelMyAgent/scholarly-research) | `scholarly-research` | `scholarly-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=scholarly-research) | Find papers on OpenAlex, Semantic Scholar and Google Scholar, check citation counts, write literature overviews with a source for each claim |

## What it costs

- The plugins are free. The scraper runs are paid: each run is billed to your own Apify account, and FuelMyAgent, which publishes the scrapers on Apify, is paid for every run.
- Before the first run of a scraper, your AI reads its live price. When all runs for a request together can cost more than USD 0.50, it shows the steps with the total and waits for your yes. Every run gets a spending limit, and Apify stops charging there.
- The plugin's connection can start any Actor on Apify. The skills tell your AI to run only FuelMyAgent's own scrapers, never Actors of other publishers.
- The prices of each job: the "Pricing" part of each single plugin's README, linked in [the table above](#plugins).

## Data and privacy

- Your request (a tracking number, a place, a product, a website) is sent to Apify's hosted MCP server (`mcp.apify.com`), which runs the scraper on your Apify account. The scrapers read public pages and public records. No scraper signs in to an account.
- Results are stored in your Apify account's datasets for your plan's retention period. The plugins store nothing themselves and send nothing to any other service.
- You sign in to Apify with OAuth in your app's connector or MCP settings. The plugins hold no Apify account details.
- Our privacy policy: [fuelmyagent.com/privacy](https://fuelmyagent.com/privacy). The details for each job are in the "Data and privacy" part of each single plugin's README.

## Permitted use

- Use the results for your own research and business, and follow the terms of the websites the data comes from.
- The skills do not look up private people: no home address, private phone number or whereabouts of a person.
- The license and company checks use public records only. They are not a consumer report: do not use them to screen people for jobs, housing, credit or insurance.
- Our terms for the plugins: [fuelmyagent.com/terms](https://fuelmyagent.com/terms#plugins).

## Updates

In Claude Code, `claude plugin update fuelmyagent@fuelmyagent` fetches the newest version. To get updates on their own, turn on auto-update for `fuelmyagent` under `/plugin` > Marketplaces.

In the Claude app, open **Customize > Plugins**, choose **Add > Manage marketplaces**, open the menu beside this marketplace and choose **Check for updates**.

A plugin you installed from its own repository keeps working and updating. To switch it to this marketplace, remove the old marketplace first (`claude plugin marketplace list` shows its name, `claude plugin marketplace remove <name>` removes it and its plugin), then install the plugin again as above.

## Support

Website: [fuelmyagent.com](https://fuelmyagent.com). Email: [info@fuelmyagent.com](mailto:info@fuelmyagent.com). Problems with one plugin: open an issue in that plugin's repository.
