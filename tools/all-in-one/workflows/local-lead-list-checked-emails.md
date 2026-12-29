---
name: local-lead-list-checked-emails
---
# Local lead list with checked emails

A ready workflow of two scrapers for one job: local businesses of one trade with phone, website and email, and every email checked before outreach.

1. **Pin down** the trade, the cities and how many businesses in all. Trades and home services go to `contractor-lead-scraper`; for other business types use the routing in `../find-business-leads/references/niche-routing.md`. Google Maps gives no emails.
2. **Ask once.** Show both steps with their cost and the total, billed to the user's Apify account, and wait for a yes. The lead step is the large part: in the recorded run of 23 December 2026, 99 electricians cost USD 4.95 and 42 email checks USD 0.07.
3. **Find the businesses** with `contractor-lead-scraper` (input in `../find-business-leads/references/actor-contracts.md`), all cities in one run.
4. **Check every email** with `email-address-validator` (input in the same file). It sends no mail.
5. **Flag the odd ones.** Compare each address with the business's website: same domain, free mailbox (Gmail, Yahoo, Outlook), or another domain.
6. **Answer** with one table (business, city, phone, website, email, valid / risky / invalid, match), how many businesses have a valid address, how many have no email on their site, and the cost of both steps. "Risky" is not "wrong": free mailboxes are always marked risky. Remind the user once that cold email must follow the rules of the country they write to.
