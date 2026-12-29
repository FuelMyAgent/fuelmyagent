# Scrapers for news-events

Covers news, press, public events, disasters.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **google-news-scraper**: Google News Scraper & API — Headlines, Publishers & Dates. Scrape Google News by keyword, topic or RSS feed into JSON: headline, publisher, publish date and article link. Topic sections also list related headlines. Basic rows have no summary or image; article text is a paid option. Google News API alternative for monitoring. General tool: any news topic, company or person in public life. Websites: news.google.com, Google News. Places: world. Not: It has 25 country editions; for news about another country, put the country's name in the search words. Basic rows have no summary or image, and article text is a paid option. Guide: `../competitor-ads-and-social-trends/competitor-ad-research/guide.md`.
- **google-events**: Google Events API & Scraper — Local Event Listings. Search Google Events by topic and city: event title, start date and time, venue and a Google search link for each event, as JSON. No event description, street address, ticket link or image. For event apps and local calendars. General tool: events on any topic. Websites: google.com, Google Events. Places: world. Not: No event description, street address, ticket link or image. Guide: `../travel-fares-and-trips/activity-finder/guide.md`.
- **eventbrite-event-scraper**: Eventbrite Scraper — Events, Dates, Venues & Organizers. Scrape public Eventbrite events by keyword and city or by URL: dates, venues, addresses and organizers, no API key. General tool: any kind of event. Websites: eventbrite.com, Eventbrite. Places: world. Not: For ticket prices, it gives only the lowest listed price and an all-free indicator. Guide: `../travel-fares-and-trips/activity-finder/guide.md`.

## The others

- **freightwaves-news-scraper**: FreightWaves News Scraper — Logistics & Trucking News. Scrape FreightWaves news into JSON: headline, author, dates, section, tags, and full article text for freight and logistics news monitoring. Websites: freightwaves.com, FreightWaves. Places: any.
- **gdacs-disaster-alerts-scraper**: GDACS Disaster Alerts Scraper — GeoJSON & Filters. Extract official GDACS alerts for earthquakes, floods, cyclones, volcanoes, droughts, and wildfires. Use for crisis monitoring, research, newsrooms, and automation. Not for official warnings. Returns typed alerts with severity, country, dates, coordinates, sources, and report URLs. Websites: gdacs.org, GDACS. Places: world. Not: It is not meant to be used for official warnings. Guide: `../travel-fares-and-trips/trip-planner/guide.md`.
- **marketwatch-scraper**: MarketWatch News Scraper — Headlines, Authors & Dates. Scrape MarketWatch news from its public feeds into structured records: headlines, descriptions, authors, publish dates, images and URLs. Websites: marketwatch.com, MarketWatch. Places: any. Not: Quote and search pages are currently challenged by the site.
- **slashdot-scraper**: Slashdot Scraper — Tech News Stories & Comment Counts. Scrape Slashdot tech news stories into JSON: title, source link, topic, department, posted time, comment count and summary. Websites: slashdot.org, Slashdot. Places: any.
- **techmeme-scraper**: Techmeme Scraper — Tech News Headlines, Sources & Links. Scrape Techmeme homepage and River stories to JSON: headline, publisher, article URL, summary, image and related coverage links. Websites: techmeme.com, Techmeme. Places: any.
- **us-power-outages-by-county-scraper**: US Power Outage Tracker — Current Outages by County. Get current US power outages by county, state and utility: customers affected, outage count, cause, start and estimated restoration. Reporting utilities only. Websites: odin.ornl.gov, ODIN. Places: USA. Not: Not working now: the outage feed has been offline since 25 December 2026, and a run still costs the start fee.

## Also useful here (the whole line is in the file named)

- **seeking-alpha-articles-scraper**: Seeking Alpha Articles Scraper & API — Tickers, Authors. See `finance.md`.
- **smart-article-extractor**: Article Scraper — Extract Article Text & Metadata. See `convert.md`.
