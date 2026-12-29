---
name: customer-language-brief
---
# Customer language brief for ad copy

A ready workflow of four scrapers for one job: what buyers say about a product or category in Reddit threads and YouTube reviews, grouped and counted, in their own words.

1. **Collect** the product or category, how far back to look (we used a year), and how many comments and videos to read (we used about 200 comments and 10 videos).
2. **Ask once.** Show all four steps with their cost and the total, and wait for a yes. The comments are the largest part: each one is billed, deleted ones included. In the recorded run of 23 December 2026 the four steps cost about USD 0.62.
3. **Find threads and videos** with `reddit-buyer-intent-brand-monitor` (posts from the past year) and `youtube-video-channel-scraper`. Inputs in `../social-content-research/references/content-contracts.md`.
4. **Read the comments** of the most useful threads with `reddit-comment-scraper`, and the transcripts of the best videos with `youtube-transcript-extractor` (inputs in the same file). Hand on the post links and video links from step 3.
5. **Group, count and quote**: group what people say, count the comments in each group, and pick two or three short quotes per group, without usernames.
6. **Answer** with the groups and counts, the quotes, five headline ideas in the customers' own words, and the cost of all steps. Say that the counts show how people put things, not a share of all customers, and never repeat what a comment says about a company as fact.
