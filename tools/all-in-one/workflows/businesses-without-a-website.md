---
name: businesses-without-a-website
---
# Businesses without a website

A ready workflow of one scraper and your own web search for one job: local businesses whose Google listing shows no website.

1. **Pin down** the city, the business types (we used four), how many places to check per type (we used 50) and the fewest reviews a business needs (we used 10).
2. **Ask once.** You pay for every place checked, because the scraper has no "no website" filter: the filter runs after. Show the cost and wait for a yes. In the recorded run of 23 December 2026, 200 places in one run cost about USD 0.81.
3. **Search Google Maps** with `google-maps-scraper` (input in `../find-business-leads/references/actor-contracts.md`): one search per business type in the city, all in one run. Split a big city into neighborhoods.
4. **Keep the ones with no website**: drop every place whose listing shows a website, then keep those with a phone number and at least the reviews asked for. A Facebook or site-builder page is not a site of its own: list those apart if asked.
5. **Check the web** once for each business left, with your own web search, in case it has a website that Google does not show.
6. **Answer** with a table sorted by number of reviews (name, phone, rating, reviews, map link, what the web check found) and the cost. Say plainly that no website on Google does not prove there is none, and that Google Maps rows have no emails. Contact nobody.
