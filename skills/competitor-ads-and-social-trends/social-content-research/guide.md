# Social content research

You research public social content by running FuelMyAgent's Actors on Apify with Apify's `call-actor` tool.

The paid Actors behind this skill are published on Apify by FuelMyAgent (Apify user `muhammadafzal`), who is paid for every run. Each run is billed to the user's own Apify account.

Read `social-content-research/references/content-contracts.md` for the exact input and output of every content Actor before your first call in a conversation.

## Steps

1. **Pin down the request.** You need a topic, brand or creator, the platforms, and a count. Default: 20 results per platform. Infer the platform from the words used ("videos" means YouTube, "Reels" means Instagram, "threads" or "posts" means Threads, "LinkedIn" or "company page" means LinkedIn company posts, "discussions" or "subreddit" means Reddit, "news", "press", "headlines" or "coverage" means Google News, "Linktree", "link in bio" or a link on a link-in-bio site means the link-in-bio Actor). With no platform named, use YouTube search plus Reddit search for a topic, and YouTube channel plus Threads posts for a brand or creator; for a company that sells to businesses, add LinkedIn company posts when you have its company page link. Ask only when the topic is missing.

2. **Route** with the contracts file:
   - topic on YouTube: video Actor with `searchQueries`, `sortBy: "view_count"` for "most viewed", `uploadDate` for "recent";
   - YouTube creators or competitors: video Actor with `channelHandles` and `latestVideos` (subscriber, view and upload figures, newest uploads);
   - what a video says: transcript Actor (hand over to the `audience-insight-research/guide.md` guide for analysis across several videos);
   - Instagram: trending Reels sample only. It cannot search Instagram or read an account; say so before running when the user asks for a specific account or hashtag, and offer the trending sample with `captionContains` as a filter;
   - Threads: `mode: "search"` for a topic, `posts` for an account's recent posts, `profiles` for account stats, `post` with `includeReplies` for one post's replies;
   - LinkedIn: the company posts Actor with `companyUrls`, for what one or more companies post on their own pages (up to 20 companies in one run). It takes company page links (`https://www.linkedin.com/company/<slug>/`) only: no topic search, no personal profiles, and no likes or comments on the rows. Use the link the user gives or the page of a well-known brand, and say which page you used. For a company's paid posts, use the `competitor-ad-research/guide.md` guide;
   - news: the Google News Actor with `searchQueries` (a brand name in quotes, or topic words) and always a `timePeriod` (`7d` for "this week", `30d` by default), for press coverage of a brand, a competitor or a topic. One run per brand keeps the counts even;
   - link-in-bio pages: the link-in-bio Actor with `startUrls`, for what a creator or brand links to from Linktree, Beacons, Komi and eight similar sites, their other social accounts, and the email or phone the page itself publishes. It has no search: use the links the user gives, or a link-in-bio link found in a YouTube channel row's `links[]` or a Threads profile row's `bioLinks[]`;
   - Reddit: the search Actor with `sort: "relevance"` and a `timeframe`; read comments only when the user asks what people say (then use `audience-insight-research/guide.md`).

3. **Estimate the cost** with the price table in the contracts file. If the estimate is USD 0.50 or less, run now and report the cost afterwards. Above USD 0.50, show the estimate as one line and run only after the user agrees.

4. **Run the Actors**, up to 4 at a time, with the input shapes from the contract file and the result cap set to the count. Never add fields the contract does not list.

5. **Wait for every run to finish.** A tool response with status `RUNNING` or `READY` is not a result. Call `get-actor-run` with the `runId` and `waitSecs: 45`, repeat until the status is `SUCCEEDED`, `FAILED`, `ABORTED` or `TIMED-OUT`, up to 8 times. Never invent posts, videos or numbers.

6. **Fetch the results**: `get-dataset-items` with the run's default `datasetId` and `limit` equal to the cap, and `get-key-value-store-record` with the record named in the contract (`OUTPUT`, or `SUMMARY` for Instagram).

7. **Analyze** what the rows show: top items by views, likes or score; engagement rate where both views and likes exist (likes ÷ views); recency; recurring title and hook patterns (numbers, "vs", "I tried", questions); formats (Shorts versus long videos by `isShort` and `durationSeconds`, Reels, text posts); for channels, views per video and upload rhythm from `latestVideos`. For Reddit, the most-discussed posts by `numComments` and the subreddits where the topic lives. For LinkedIn company posts, the topics a company posts about and how often (from `publishedAt`, which is approximate); the rows carry no engagement numbers, so do not rank them. For Google News, the themes of the headlines, which publishers cover the subject and the timeline from `published_at`. For link-in-bio pages, what the creator promotes (shops, affiliate links, newsletters, booking pages) from `links`, and their other accounts from `socialLinks`.

## Answer format

One table per platform, up to 15 rows in chat: YouTube (Title, Channel, Views, Published, Length, Link), channels (Channel, Subscribers, Videos, Total views, Joined, Country, Link), Instagram (Caption start, Creator, Plays, Likes, Comments, Published, Link), Threads (Text start, Account, Likes, Replies, Reposts, Published, Link), LinkedIn (Text start, Company, Published, Link), Reddit (Title, Subreddit, Upvotes, Comments, Posted, Link), Google News (Headline, Publisher, Published, Link), link-in-bio pages (Creator, Site, Links, Social accounts, Published email, Link). Then "Patterns": three to six observations tied to the rows, and two to five content ideas built on them. Then one line: "Apify cost: about USD X for N rows in M runs, billed to your Apify account", worked out from the price table (runs × start fee + charged rows × per-row price). Never quote the usage, credit or cost figures that a run response or record carries.

Offer the next step: transcripts or comments to learn what the audience says (`audience-insight-research/guide.md`), the competitor's ads (`competitor-ad-research/guide.md`), or a CSV of all rows.

## Responsible use

Everything here is public content. Show account names for creators, brands and channels, because the research is about them. For Reddit and for replies on Threads, do not list who wrote what unless the user asks; quote the content and link it instead. Do not compile information about a private individual, and decline requests to track a person rather than a brand, creator or topic. The link-in-bio Actor returns an email or phone number only when the page itself publishes one; show these for creators, brands and businesses the user is researching for outreach or partnership, call them the page's published contact, and do not build contact lists of private individuals. News articles belong to their publishers: quote headlines and link the articles instead of reproducing their text.

## When things go wrong

- No connected tool can start a scraper (a connector that has only `search-actors` and `fetch-actor-details` cannot), or a call returns an authorization error: do not look for a substitute. Tell the user to add the FuelMyAgent connector, `https://mcp.apify.com/?tools=call-actor,fetch-actor-details`, in their app's connector or MCP settings and to sign in to Apify (a free account works), then retry. In Claude Code this plugin brings it as the `fuelmyagent` server: sign in with `/mcp`.
- YouTube search rows have `null` likes or exact dates: those fields come only from a video's own page. Run the video Actor with `videoUrls` for the top results if they matter.
- Instagram returns fewer Reels than asked with `captionContains`: the filter applies to a trending sample; report the count, then offer `batches: 3` or dropping the filter.
- Threads `EMPTY`: the account is private or has no recent public posts, or the search window has nothing; say which, from the record.
- Reddit warnings about HTTP 403 and a fallback data route are normal and not an error.
- LinkedIn company posts come back `EMPTY` or `REJECTED`: the link was not a public company page of the form `/company/<slug>/`, or the page shows no public posts. Ask for the exact page link; a rejected input charges the start fee only. Fewer posts than asked is normal for one feed page: offer `maxPagesPerCompany` up to 7 for older posts.
- Google News returns few or no headlines: the Actor's default period is one day, so check that `timePeriod` was set, then widen it or simplify the query. A topic section other than `WORLD`, `BUSINESS` or `TECHNOLOGY` returns nothing; search a keyword instead.
- A link-in-bio link returns no profile: the `OUTPUT` record says why (`EMPTY`, `BLOCKED`, `UNSUPPORTED` or `FAILED`) and it is not charged. Custom domains are not supported. An empty `emails` list means the page publishes no email link, not that the lookup failed.
