---
name: ai-visibility-audit
---
# Audit a prospect's AI visibility

A ready workflow of two scrapers for one job before a sales call: which AI answers name the prospect, and what its pages lack for AI answers.

1. **Collect** the prospect's brand and website, about five questions its buyers would ask an AI assistant (without the brand name), up to four rivals and the pages to audit (homepage, a category page, a product page). Open each page first.
2. **Ask once.** Each question in each engine is one check. Show both steps with their cost and the total, and wait for a yes. In the recorded run of 23 December 2026, 5 questions in 4 engines (20 checks, names only) and 1 page read cost about USD 1.27.
3. **Ask the engines** with `ai-visibility-rank-tracker` (input in `../ai-visibility-check/references/actor-contracts.md`): the questions in Perplexity, ChatGPT, Claude and Gemini, with the rivals.
4. **Score the pages** with `geo-content-auditor` (input in the same file). Refused pages are not billed.
5. **Count** for every answer whether it names the prospect and which rivals it names.
6. **Answer** with a one-page summary for the call: where the prospect is named, where it is missing, the page scores with their main issues, three things to fix on the site, and the cost of both steps. One run is a snapshot.
