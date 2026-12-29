---
name: reddit-brand-watch
---
# Watch Reddit for a client's brand

A ready workflow of one scraper, run once a week: Reddit posts about a brand, with the noise taken out and the posts that need a reply first.

1. **Collect** the brand name and the other spellings people use, how far back to look (we used a week), how many posts (we used 100) and what counts as noise for this name (referral links, promo codes, job ads, posts that only share the brand's words).
2. **Cost.** Each post returned is billed, noise included. In the recorded run of 23 December 2026, 100 posts cost about USD 0.51. If it costs USD 0.50 or less, run it and say the cost afterwards; otherwise show the cost and wait for a yes.
3. **Search Reddit** with `reddit-buyer-intent-brand-monitor` (input in `../social-content-research/references/content-contracts.md`): one search for the brand over the period, sorted by relevance.
4. **Take out the noise** by the rules from step 1. Do not filter on the scraper's own brand flag alone: in the recorded run it marked only 4 of the 14 real posts.
5. **Read the rest** and sort posts about the brand from posts that mention it in passing.
6. **Answer** with the posts that need a reply from the brand first, then the rest: date, community, number of comments, a one-line summary and the link, without usernames. Say how many posts were left out and why, and the cost. Post and reply to nothing: replying is a person's job.
