# FuelMyAgent plugins

One marketplace for every [FuelMyAgent](https://fuelmyagent.com) plugin. Each plugin is free, open source and does one job: your AI agent fetches live web data and hands back one clean table. Lookups run as Apify Actors on your own Apify account: Apify bills each result and, for most sources, a start fee per run.

## Install

The examples install the Package Tracker. For another plugin, use its install name from [the table below](#plugins).

### Claude Code

```bash
claude plugin install trackbuddy-parcel-tracker --marketplace FuelMyAgent/fuelmyagent
```

This needs Git and Claude Code 2.1.292 or newer (`claude update`). On an older version, use two commands:

```bash
claude plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
claude plugin install trackbuddy-parcel-tracker@fuelmyagent
```

### Claude app (chat and Cowork)

1. [Add this marketplace to Claude](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent), or press **Add** beside a plugin in [the table below](#plugins). Claude's **Add marketplace** window comes up with the address filled in.
2. Press **Sync**.
3. Choose the plugin and press **Add**.

To do it by hand, open **Customize > Plugins**, choose **Add > Add marketplace > Add from a repository** and enter `FuelMyAgent/fuelmyagent`.

### OpenAI Codex

Needs Codex CLI 0.142 or newer (`codex update`).

```bash
codex plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
codex plugin add trackbuddy-parcel-tracker@fuelmyagent
```

### GitHub Copilot CLI

```bash
copilot plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
copilot plugin install trackbuddy-parcel-tracker@fuelmyagent
```

### Factory Droid

```bash
droid plugin marketplace add FuelMyAgent/fuelmyagent
```

```bash
droid plugin install trackbuddy-parcel-tracker@fuelmyagent --scope user
```

### Augment (Auggie CLI)

```bash
auggie plugin marketplace add FuelMyAgent/fuelmyagent
```

Then run `/plugins` in Auggie and enable the plugin you want.

### Gemini CLI, Grok, Hermes Agent, OpenCode and more

These install a plugin straight from its own repository. Open the plugin in the table below and follow "Other AI agents" in its README, or pick your agent on the plugin's page at [fuelmyagent.com/plugins](https://fuelmyagent.com/plugins).

### Then connect Apify

Every plugin brings one server; [the table below](#plugins) has its name. Connect it, and sign in to Apify or create a free account in the browser window that opens. For the Package Tracker's server, `package-tracking`:

| Agent | Connect the server |
|---|---|
| Claude Code | run `/mcp` and choose `package-tracking` |
| Claude app | open the plugin's **Connectors** tab |
| OpenAI Codex | `codex mcp login package-tracking` |
| GitHub Copilot CLI | run `/mcp auth package-tracking` in a session |
| Other agents | open the agent's MCP servers and sign in to `package-tracking` |

Free Apify accounts include monthly usage credit, so you can try a plugin without adding a card.

## Plugins

| Plugin | Install name | Server | Claude app | What your agent can do |
|---|---|---|---|---|
| [Package Tracker](https://github.com/FuelMyAgent/trackbuddy-parcel-tracker) | `trackbuddy-parcel-tracker` | `package-tracking` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=trackbuddy-parcel-tracker) | Track parcels from DHL, FedEx, UPS, Amazon Shipping, Maersk and 1,000+ carriers via 17TRACK, and flag the late ones in a whole list |
| [Local Business Leads](https://github.com/FuelMyAgent/local-business-leads) | `local-business-leads` | `business-leads` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=local-business-leads) | Build lead lists for any business type in any city, with phones, websites, ratings and, for five niches, business emails |
| [Social Media & Ad Research](https://github.com/FuelMyAgent/social-media-ad-research) | `social-media-ad-research` | `social-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=social-media-ad-research) | See what a brand advertises on Meta, TikTok, LinkedIn and Google, what trends on YouTube and Reels, and what Reddit says |
| [E-commerce Product Research](https://github.com/FuelMyAgent/ecommerce-product-research) | `ecommerce-product-research` | `ecommerce-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=ecommerce-product-research) | Find where a product is cheapest across Amazon, Walmart, Target, eBay and Google Shopping, audit a Shopify store, find Alibaba suppliers |
| [AI Visibility & GEO Audit](https://github.com/FuelMyAgent/ai-visibility-geo-audit) | `ai-visibility-geo-audit` | `ai-visibility` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=ai-visibility-geo-audit) | See whether ChatGPT, Gemini, Perplexity and Claude mention your brand, which sources they cite instead, and what to fix |
| [Real Estate Research](https://github.com/FuelMyAgent/real-estate-research) | `real-estate-research` | `property-research` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=real-estate-research) | Find homes for sale and to rent in 11 countries, check sold prices and comps, pull property records, get US neighborhood reports |
| [Business Verification](https://github.com/FuelMyAgent/business-verification) | `business-verification` | `business-records` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=business-verification) | Check contractor and professional licenses, company registry records and UK sanctions, and build due-diligence reports from public records |
| [Job Market Research](https://github.com/FuelMyAgent/job-market-research) | `job-market-research` | `job-market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=job-market-research) | Search jobs on 13 boards, see what a company is hiring for, benchmark pay, send job digests |
| [Travel Fare Finder](https://github.com/FuelMyAgent/travel-fare-finder) | `travel-fare-finder` | `travel-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=travel-fare-finder) | Compare train, bus and flight fares, find the cheapest day and plan trips. Never books |
| [Vehicle & Equipment Market](https://github.com/FuelMyAgent/vehicle-equipment-market) | `vehicle-equipment-market` | `vehicle-market-data` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=vehicle-equipment-market) | Search used cars in the US, Europe, New Zealand and the Gulf, check a fair price, follow auctions, price heavy equipment. Never bids or buys |
| [Resale & Classifieds](https://github.com/FuelMyAgent/resale-classifieds) | `resale-classifieds` | `resale-listings` | [Add](https://claude.ai/customize/plugins/new?marketplace=FuelMyAgent%2Ffuelmyagent&plugin=resale-classifieds) | Search second-hand listings in eight countries, compare used phone prices, check resale and collectibles prices. Never buys, bids or contacts sellers |

## Updates

In Claude Code, `claude plugin update trackbuddy-parcel-tracker@fuelmyagent` fetches a plugin's newest version. To get updates on their own, turn on auto-update for `fuelmyagent` under `/plugin` > Marketplaces.

In the Claude app, open **Customize > Plugins**, choose **Add > Manage marketplaces**, open the menu beside this marketplace and choose **Check for updates**.

A plugin you installed from its own repository keeps working and updating. To switch it to this marketplace, remove the old marketplace first (`claude plugin marketplace list` shows its name, `claude plugin marketplace remove <name>` removes it and its plugin), then install the plugin again as above.

## Support

Website: [fuelmyagent.com](https://fuelmyagent.com). Email: [info@fuelmyagent.com](mailto:info@fuelmyagent.com). Problems with one plugin: open an issue in that plugin's repository.
