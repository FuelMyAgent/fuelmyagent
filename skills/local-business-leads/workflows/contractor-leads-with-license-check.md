# Contractor leads with a license check

A ready workflow of two scrapers for one job: find contractors of any trade in a US place, then check each one in the state's public license records.

1. **State covered?** The state must be in the contractor table of `../license-and-company-checks/vendor-due-diligence/references/source-routing.md`. If it is not, say so and offer only the list.
2. **Ask once.** Show both steps with their cost and the total, billed to the user's Apify account, and wait for a yes. That yes covers both steps.
3. **Find the contractors** with `contractor-lead-scraper` (input in `find-business-leads/references/actor-contracts.md`), with `extractLicenseNumber: true`. Do not use Google Maps here: this scraper reads the license number from each website, and the number is what makes step 4 exact.
4. **Check the licenses** with the state's scraper (input in `../license-and-company-checks/contractor-license-check/references/contractor-contracts.md`): first one run with every license number found, then the contractors without a number by business name, at most 20 names a run.
5. **Join the two lists.** Found by number: "license active" or the status shown. Found only by name: "likely the same company, compare the city". Not found: "not found", never "unlicensed": the company may hold it under another name.
6. **Answer** with one table (business, city, license number, status, how it matched), the counts of each group, and the cost of both steps.
