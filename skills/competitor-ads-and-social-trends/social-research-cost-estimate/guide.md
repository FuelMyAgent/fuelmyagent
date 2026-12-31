# Social research cost estimate

Prices are in `competitor-ad-research/references/ad-library-contracts.md` and `social-content-research/references/content-contracts.md` (FREE-tier Apify Store prices, verified 2026-12-11). Use those files as the only source; do not quote other numbers.

The paid Actors priced here are published on Apify by FuelMyAgent (Apify user `muhammadafzal`), who is paid for every run. Each run is billed to the user's own Apify account.

## How billing works (two or three sentences when asked)

The guide is free. Each source is a pay-per-event Actor on Apify Store, billed to the user's own Apify account: one event per row written to the dataset, plus a small start event per run. Inputs that return nothing (no ads, no captions, no profile) charge no rows. Free Apify accounts include monthly usage credit; paid plans get tiered discounts of up to 20 percent per row (up to 30 percent on Google News headlines).

## Price summary (FREE tier)

| Source | Per row | Per run start |
|---|---|---|
| Meta ad library | USD 0.003 per ad | USD 0.015 |
| TikTok ad library | USD 0.005 per ad | USD 0.01 |
| LinkedIn ad library | USD 0.005 per ad | USD 0.01 |
| Google ads transparency | USD 0.0015 per ad (+ USD 0.003 with details) | USD 0.005 |
| YouTube videos and channels | USD 0.003 per video or channel | USD 0.005 |
| YouTube transcripts | USD 0.003 per transcript | USD 0.005 |
| Instagram trending Reels | USD 0.005 per Reel | USD 0.016 |
| Threads | USD 0.01 per post, reply or profile | USD 0.02 |
| LinkedIn company posts | USD 0.01 per post | USD 0.02 |
| Reddit search | USD 0.005 per post | USD 0.006 |
| Reddit comments | USD 0.002 per comment | USD 0.006 |
| Google News | USD 0.01 per article (+ USD 0.02 with full text) | USD 0.005 |
| Link-in-bio pages | USD 0.02 per profile | USD 0.01 |

## Estimate

1. Turn the request into runs with the routing in `competitor-ad-research/guide.md`, `social-content-research/guide.md` or `audience-insight-research/guide.md`: one run per platform for ads (TikTok: one per brand or keyword), one run per Actor for content (several queries, handles, company pages or links fit in one run; Google News: one run per brand when the count per brand matters).
2. Cost per Actor = runs × start fee + rows × per-row price.
3. Present a small table (Source, rows, runs, per row, subtotal) and the total as "about USD X". Say that the real charge is lower when a library or search holds fewer items than requested.
4. Reference figures: one brand on all four ad libraries at 20 ads each about USD 0.33, at 100 each about USD 1.49; 20 YouTube results about USD 0.065; a default audience-insight-research plan (25 Reddit posts, 300 comments, a 10-video YouTube search, 3 transcripts) about USD 0.79; 10 LinkedIn company posts about USD 0.12; 20 Google News headlines about USD 0.205; 5 link-in-bio profiles about USD 0.11; a weekly report on three competitors across four ad libraries at 20 ads each about USD 1.00 per week, or at most about USD 1.63 with up to 10 LinkedIn company posts and 10 news headlines per competitor.
5. Add the rough time: seconds for Meta, LinkedIn (ads and company posts), Google, YouTube, Google News, link-in-bio pages and Reddit comments; up to a minute for TikTok with details and for Reddit search.

Do not run any Actor from this guide. If the user then says to go ahead, hand over to `competitor-ad-research/guide.md`, `social-content-research/guide.md` or `audience-insight-research/guide.md`.
