# Scrapers for finance

Covers shares, funds, crypto, interest rates, economic figures.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **yahoo-finance**: Yahoo Finance API — Stock Quotes & Historical Data. Get Yahoo Finance data by API: stock quotes, historical OHLCV price bars and ticker search for stocks, ETFs, indices and crypto. General tool: any stock, fund or crypto. Websites: finance.yahoo.com, Yahoo Finance. Places: any.

## The others

- **fred-economic-data-scraper**: FRED Data Scraper — Economic Series Without API Key. Download FRED economic data by series ID with no API key: dated values, units, frequency, source and notes for GDP, CPI, rates. Websites: fred.stlouisfed.org, FRED. Places: USA.
- **imf-world-economic-outlook-scraper**: IMF World Economic Outlook Scraper — GDP & Inflation Data. Export IMF World Economic Outlook data by country, region and year: GDP growth, inflation, debt, unemployment and projections. Websites: imf.org, IMF. Places: world.
- **morningstar-fund-etf-scraper**: Morningstar Fund & ETF Scraper — Quote Data API. Get Morningstar ETF and mutual fund data by ticker: category, star rating, expense ratio, yield, assets and price as JSON. Websites: morningstar.com, Morningstar. Places: USA.
- **phemex-crypto-tickers-scraper**: Phemex Crypto Tickers Scraper. Scrape public Phemex 24-hour spot and perpetual tickers for market monitoring, quantitative research, dashboards, and AI agents. Returns normalized prices, spreads, 24h change, volume, funding, mark/index price, and open interest. Not for trading or historical data. Websites: phemex.com, Phemex. Places: any. Not: It is not for trading or historical data.
- **sec-13f-holdings-scraper**: SEC 13F Holdings Scraper. Parse official SEC EDGAR Form 13F information tables into structured institutional holdings records for investment research and AI-agent workflows. Websites: sec.gov, SEC EDGAR. Places: USA.
- **sec-edgar-scraper**: SEC EDGAR Scraper — 10-K, 8-K, Form 4 & 13F. Scrape official SEC EDGAR 10-K annual reports, 8-K material events, Form 4 insider trading transactions, and 13F institutional holdings with full URLs and CIK lookup. General tool: any SEC-filing company. Websites: sec.gov, SEC EDGAR. Places: USA. Guide: `../license-and-company-checks/company-records-check/guide.md`.
- **sec-form-d-scraper**: SEC Form D Scraper — Offering Data. Scrape SEC EDGAR Form D and Form D/A filings by CIK or keyword: issuer, offering amount, amount sold, investors, exemptions, fund type and related persons, as JSON. No SEC API key needed. Websites: sec.gov, SEC EDGAR. Places: USA. Guide: `../license-and-company-checks/company-records-check/guide.md`.
- **seeking-alpha-articles-scraper**: Seeking Alpha Articles Scraper & API — Tickers, Authors. Export public Seeking Alpha articles from RSS or URLs: title, author, primary tickers, date, summary bullets and premium flag. Websites: seekingalpha.com, Seeking Alpha. Places: any. Not: It does not return the full text of premium articles, only metadata, summary bullets and public opening lines.
- **tradingview-ideas-scraper**: TradingView Ideas Scraper. Scrape public TradingView ideas from a feed or chart URL: title, analysis text, symbol, Long or Short label, author, boosts, comment count, chart image and link, for market research. No publication time, and hashtags only rarely. Websites: tradingview.com, TradingView. Places: any. Not: It gives no publication time, and hashtags only rarely.

## Also useful here (the whole line is in the file named)

- **guidestar-propublica-nonprofit-scraper**: ProPublica Nonprofit Explorer Scraper — 990 Data by EIN. See `company-check.md`.
- **marketwatch-scraper**: MarketWatch News Scraper — Headlines, Authors & Dates. See `news-events.md`.
- **poland-krs-financial-statements-scraper**: KRS Financial Statements Scraper — Poland Company Filings. See `company-check.md`.
- **us-census-bureau-scraper**: US Census Bureau Data API Scraper. See `government.md`.
