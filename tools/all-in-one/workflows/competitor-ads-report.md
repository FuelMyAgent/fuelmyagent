---
name: competitor-ads-report
---
# Report on competitors' ads

A ready workflow of four scrapers for one job: the active ads of a few competitor brands in the Meta, Google, LinkedIn and TikTok ad libraries, compared brand by brand.

1. **Collect** the brands, the country and how many ads per library (we used 20). For Meta, find each brand's Facebook Page: a search by name mixes in other advertisers. For Google, use each brand's website domain.
2. **Ask once.** Each library bills a start fee per brand and a price per row, rows you throw away included. Show all four steps with their cost and the total, and wait for a yes. In the recorded run of 23 December 2026, three UK brands in four libraries cost about USD 0.62.
3. **Search each library**, one run per brand, with `facebook-ads-library-scraper`, `google-ads-library-scraper`, `linkedin-ads-library-scraper` and `tiktok-ads-library-scraper` (inputs in `../competitor-ad-research/references/ad-library-contracts.md`). TikTok's library covers ads shown in Europe and the UK only.
4. **Drop other advertisers**: check the advertiser on every row, keep only the brand's own ads and count the rows left out.
5. **Compare the brands**: offers, buttons, formats and how long each ad has been running.
6. **Answer** with every kept ad in a CSV file, one page on what each brand is doing, the rows left out and why, and the cost of all steps. The libraries show ads, not spend, clicks or results. Run, change and post nothing.
