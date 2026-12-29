---
name: ai-visibility-report
---
# Monthly AI visibility report

A ready workflow of one scraper, run once a month for a client: how many AI answers name the client and cite its site, with the change since last month.

1. **Collect** the client's brand and domain, 4 rivals, about 10 buyer questions (one per line in a file such as questions.txt) and one tracking id for the client, such as `asana-monthly`. Keep both the same every month, or months cannot be compared.
2. **Ask once.** Each question in each engine is one check, billed once for the answer and once more for its cited sources. Show the cost and wait for a yes. In the recorded run of 23 December 2026, 37 checks with sources cost about USD 4.08; without sources, 40 checks cost about USD 2.41.
3. **Ask the engines** with `ai-visibility-rank-tracker` (input in `../ai-visibility-check/references/actor-contracts.md`): all questions in Perplexity, ChatGPT, Claude and Gemini, with cited sources on, the rivals and the tracking id. Refused checks are not billed.
4. **Count** for each question and engine: does the answer name the client, does it cite the client's site, which rivals are named and which sites are cited most.
5. **Compare with last month** if last month's report is in the folder: answers gained and lost. The first run is the baseline.
6. **Answer** with the report, saved with the month in its name: the counts by question and engine, the most cited sites, the changes and the cost.
