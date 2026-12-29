# Scrapers for business-for-sale

Covers buying a business or a franchise: asking prices, start-up costs.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

- **bizbuysell-scraper**: BizBuySell Scraper. Scrape public BizBuySell business-for-sale listings with asking price, cash flow, revenue, EBITDA, location, category, descriptions, images and more. Websites: bizbuysell.com, BizBuySell. Places: USA. Not: Some runs are currently refused, delivering nothing but still costing the start fee.
- **bizquest-scraper**: BizQuest Scraper — Business-for-Sale Listings. Collect public BizQuest business-for-sale search cards with title, asking price, location, description, and source URL. Websites: bizquest.com, BizQuest. Places: USA. Not: BizQuest refused it in the last test (9 December 2026), so a run may deliver nothing but still cost the start fee.
- **franchise-direct-scraper**: Franchise Direct Scraper — Franchise List & Investment Data. Export a franchise list from Franchise Direct with category, franchise fee, minimum cash and investment range for investors and brokers. Websites: franchisedirect.com, Franchise Direct. Places: USA.
- **franchise-resale-scraper**: Franchise Resale Scraper — Listings & Prices. Extract public FranchiseRESALES.com resale listings for acquisition sourcing. Returns one listing per row with brand, location, asking price, description, image, and source URL. Websites: franchiseresales.com, FranchiseRESALES.com. Places: USA, Canada.
- **vettedbiz-franchise-scraper**: Vetted Biz Franchise Scraper — Franchise Cost & Fee Data. Extract franchise cost data from Vetted Biz: franchise fee, investment range, minimum cash, industry and unit count for up to 1,000 brands a run. Websites: vettedbiz.com, Vetted Biz. Places: USA.

## Also useful here (the whole line is in the file named)

- **crexi-commercial-real-estate-scraper**: Crexi Scraper & API: Commercial Real Estate Listings. See `property.md`.
- **minnesota-franchise-registrations-scraper**: Minnesota Franchise Registration Scraper — FDD Search. See `company-check.md`.
- **wisconsin-franchise-search-scraper**: Wisconsin Franchise Search — DFI Active Registrations. See `company-check.md`.
