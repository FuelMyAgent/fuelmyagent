# Scrapers for search-ai

Covers search results and rankings, search trends, answers of AI assistants.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **google-trends-api**: Google Trends API — Trending Searches & Keywords. Google Trends API: interest over time, by region and related queries for up to 100 keywords or 5-term comparisons, plus Trending now searches by country with volume and growth. Accepts Google Trends URLs. General tool: any search keyword. Websites: trends.google.com, Google Trends. Places: world.
- **ai-answers-scraper**: AI Answers Scraper — ChatGPT, Gemini & Google AI Mode. Scrape ChatGPT, Gemini and Google AI Mode answers with citations: answer text, markdown and cited sources for each prompt, plus related queries from Gemini. Free plan: 5 answers in total. General tool: any question or prompt. Websites: chatgpt.com, ChatGPT, gemini.google.com, Gemini, google.com, Google AI Mode. Places: world. Guide: `../ai-search-visibility/ai-visibility-check/guide.md`.

## The others

- **ai-search-visibility-audit**: AI Visibility Audit — AI Search & AEO Audit for Websites. Run an AI visibility audit of a website: AI crawler access, llms.txt, sitemap, schema, answer blocks and authors, scored per page. General tool: any website. Places: world. Not: It audits only one website per run.
- **ai-visibility-rank-tracker**: AI Visibility Tracker — Brand Rank & Share of Voice. Track AI visibility in ChatGPT, Claude, Gemini and Perplexity: brand mentions, rank vs competitors, share of voice, cited domains, sentiment, a GEO score with fixes, and changes between runs. citations and sentiment each, optional. General tool: any brand or company. Websites: chatgpt.com, ChatGPT, claude.ai, Claude, gemini.google.com, Gemini, perplexity.ai, Perplexity. Places: world. Guide: `../ai-search-visibility/ai-visibility-check/guide.md`.
- **bing-search-results-scraper**: Bing Search Results API — Rankings, URLs & Snippets. Bing search results API: rank, title, URL, displayed URL and snippet for each organic result, 12 markets, up to 5 pages per keyword. General tool: any search keyword. Websites: bing.com, Bing. Places: world. Not: It has 12 markets (USA, United Kingdom, Canada, Australia, India, Germany, France, Spain, Italy, Brazil, Mexico, Japan); for another country, put the place name in the keyword. Ranks come from Bing's mobile results page and may differ slightly from desktop views.
- **geo-content-auditor**: GEO Content Auditor — GEO Audit & AI Answerability Score. Run a GEO audit on any web page: AI answerability score 0-100, five sub-scores, quick wins, missing schema and Q&A ideas. General tool: any web page. Places: any. Not: It audits only the pages you list, reading the HTML the server returns, rather than crawling the whole site. Guide: `../ai-search-visibility/geo-site-audit/guide.md`.
- **google-ai-overviews-scraper**: Google AI Overview Checker — Text, Bullets & Cited Sources. Check which Google searches trigger an AI Overview and export its text, bullets and cited sources for each query. General tool: any search query. Websites: google.com, Google Search, Google AI Overviews. Places: world. Guide: `../ai-search-visibility/ai-overview-check/guide.md`.
- **yandex-search-parser**: Yandex (Яндекс) Search Results Parser. Parse public Yandex search results for SEO and market research. Query by keyword or URL and export titles, URLs, snippets, domains, ads, pagination, region, and language metadata. General tool: any search query. Websites: yandex.com, Yandex, yandex.ru, yandex.com.tr. Places: world.

## Also useful here (the whole line is in the file named)

- **ai-readiness-auditor**: AI SEO Audit — AI Crawler Access, llms.txt & Schema. See `software.md`.
- **ai-readiness-checker**: AI Readiness Checker — AEO Checker for Web Pages. See `software.md`.
