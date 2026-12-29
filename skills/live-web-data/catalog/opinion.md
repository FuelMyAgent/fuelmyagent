# Scrapers for opinion

Covers what people say: posts, comments, forums and reviews.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **reddit-buyer-intent-brand-monitor**: Reddit Buyer Intent & Brand Monitor. Search public Reddit for buyer intent and brand mentions. Return posts with text, subreddit, engagement, matched terms, intent score, signals, source, and URL. Direct Reddit first, with a fallback data route when blocked. No Reddit login or cookies. General tool: any brand or topic. Websites: reddit.com, Reddit. Places: any. Guide: `../ai-search-visibility/ai-overview-check/guide.md`.
- **reddit-comment-scraper**: Reddit Comment Scraper. Scrape public Reddit comments from post URLs for research, moderation analysis, and AI-agent workflows. Returns comment text, author, score, timestamps, thread depth, parent IDs, permalinks, and post metadata. General tool: comments on any Reddit post. Websites: reddit.com, Reddit. Places: any. Not: Reddit may block access to its public endpoints. Guide: `../competitor-ads-and-social-trends/social-content-research/guide.md`.

## The others

- **analyze-agency-reviews**: Agency Review Analysis — Client Pain Points & Emails. Analyze agency client reviews you are allowed to use: ranked pain points, strengths, dealbreakers and agency-site emails. per agency analyzed. Places: any. Not: It does not supply the reviews; you provide the review text.
- **dcard-posts-scraper**: Dcard Scraper — Search Posts by Keyword, Forum & Sort. Search Dcard posts by keyword, forum and sort: title, excerpt, forum, likes, comments and link, for Taiwan social listening. Websites: dcard.tw, Dcard. Places: Taiwan.
- **devrant-scraper**: devRant Scraper — Developer Rants, Tags & Scores. Scrape devRant rants from the Recommended, Recent and Top feeds or the all-time archive: text, tags, score, author and links. Websites: devrant.com, devRant. Places: any. Not: Results are capped at 500 per run.
- **yandex-maps-reviews-scraper**: Yandex Maps Reviews Scraper & API. Scrape Yandex Maps reviews for any business: rating, full text, date, reviewer, owner response and likes. Yandex reviews API alternative. General tool: any kind of business. Websites: yandex.com, Yandex Maps. Places: world.

## Also useful here (the whole line is in the file named)

- **angi-scraper**: Angi (Angie's List) Scraper. See `local-business.md`.
- **apple-app-store-review-intelligence**: App Store Reviews Scraper — iOS Sentiment & Themes. See `software.md`.
- **blind-by-guidepoint-scraper**: Blind Company Reviews & Salary Scraper (Teamblind). See `job.md`.
- **checkatrade-tradespeople-scraper**: Checkatrade Tradespeople Scraper. See `local-business.md`.
- **clutch-agency-leads-intelligence**: Clutch Scraper — Agency Leads, Reviews & Pricing. See `local-business.md`.
- **goodreads-scraper**: Goodreads Scraper — Book Ratings, Authors & Metadata. See `entertainment.md`.
- **google-maps-restaurant-scraper**: Google Maps Restaurant Scraper — Reviews, Phones & Leads. See `local-business.md`.
- **google-play-reviews-scraper**: Google Play Reviews Scraper — Play Store Reviews & Ratings. See `software.md`.
- **greatschools-scraper**: GreatSchools Scraper — School Ratings, Reviews & Demographics. See `education-research.md`.
- **houzz-scraper**: Houzz Scraper. See `local-business.md`.
- **kakao-map-scraper**: Kakao Map Scraper — Korea Business Data & Reviews. See `local-business.md`.
- **opentable-scraper**: OpenTable Scraper & API — Restaurants and Reviews. See `local-business.md`.
- **skool-content-scraper**: Skool Scraper — Community Posts, Comments & Classroom. See `social-media.md`.
- **stack-overflow-questions-scraper**: Stack Overflow Questions Scraper — Tags, Scores & Views. See `software.md`.
- **tabelog-japan-restaurant-scraper**: Tabelog Japan Restaurant Scraper. See `local-business.md`.
- **threads-posts-profiles-search-scraper**: Threads Scraper — Posts, Profiles & Search, No Login. See `social-media.md`.
- **tradingview-ideas-scraper**: TradingView Ideas Scraper. See `finance.md`.
- **tripadvisor-review-hospitality-leads**: Tripadvisor Review & Hospitality Leads. See `travel.md`.
- **truth-social-scraper**: Truth Social Scraper — Posts, Profiles & Engagement. See `social-media.md`.
