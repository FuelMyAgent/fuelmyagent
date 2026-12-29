# Scrapers for government

Covers laws, permits, courts, public contracts and tenders, open data, official statistics, crime, inspections.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

- **bidnet-direct-government-bids-scraper**: BidNet Direct Scraper — Government Bids & RFPs. Scrape public BidNet Direct government bids and RFPs by keyword and state: title, notice ID, publication and closing dates, summary and URL. General tool: any government bid. Websites: bidnetdirect.com, BidNet Direct. Places: USA.
- **building-permit-lead-scraper**: Building Permits Scraper — Construction Leads & Permit Data. Export recent building permits from Chicago, Austin, Seattle, NYC and San Francisco as construction leads with value, address and contractor. Websites: socrata.com, Socrata. Places: USA, Illinois, USA, Texas, USA, Washington, USA, New York, USA, California. Not: Contractor names, phone numbers and other contact details appear only where the city publishes them. Guide: `../homes-and-property-data/property-records/guide.md`.
- **canada-open-data-catalog-scraper**: Canada Open Data Scraper — Open Government Datasets. Search Canada's Open Government portal and export dataset titles, publishers, licences, formats and download URLs in English or French. General tool: any open dataset topic. Websites: open.canada.ca, Open Government Portal. Places: Canada.
- **chicago-311-complaints-scraper**: Chicago 311 Complaints & Service Requests Scraper. Export Chicago 311 complaints and service requests by date, type, status, ward or ZIP, with addresses and coordinates. Websites: data.cityofchicago.org, Chicago Data Portal. Places: USA, Illinois.
- **chicago-building-violations-scraper**: Chicago Building Violations Scraper — Search by Address. Export City of Chicago building code violations by address, status, code or date from the official data portal, 2006 to today. Websites: data.cityofchicago.org, Chicago Data Portal. Places: USA, Illinois.
- **congress-gov-bills-scraper**: Congress Bills Scraper — Bill Status, Sponsors & Actions. Scrape U.S. Congress bills by keyword or Congress.gov URL: bill status, sponsor, cosponsors, committees and text links for legislative tracking and policy work. Websites: congress.gov, Congress.gov, govinfo.gov, GovInfo, Library of Congress. Places: USA.
- **courtlistener-rss-scraper**: CourtListener RSS & Atom Feed Scraper. Scrape public CourtListener RSS and Atom feeds for legal research, docket monitoring, citation alerts, and case-law discovery. Returns unique IDs, titles, URLs, timestamps, authors, summaries, content, categories, and feed metadata. Websites: courtlistener.com, CourtListener. Places: USA. Guide: `../license-and-company-checks/company-records-check/guide.md`.
- **fbi-crime-data-scraper**: FBI Crime Data Scraper — Crime Statistics & NIBRS. Export FBI crime data from the Crime Data Explorer: yearly crime statistics by state, nation or agency, plus NIBRS offense counts. Websites: cde.ucr.cjis.gov, FBI Crime Data Explorer. Places: USA. Not: It gives yearly figures, and some have coverage warnings for partial reporting. Guide: `../homes-and-property-data/neighborhood-report/guide.md`.
- **lapd-crime-data-scraper**: LAPD Crime Data Scraper — Los Angeles Crime Records. Export LAPD crime data from the Los Angeles open-data portal: NIBRS offenses, dates, areas, hundred-block coordinates and status. Websites: data.lacity.org, Los Angeles Open Data. Places: USA, California.
- **municode-records-scraper**: Municode Records Scraper. Search a city or county's Municode Library for code sections and ordinances, such as zoning or short-term rental rules. Returns source URLs, titles, sections, excerpts and optional code-section full text for legal research and compliance. No minutes or agendas. Websites: library.municode.com, Municode Library. Places: USA. Not: It does not give meeting minutes or agendas.
- **planning-permission-uk-scraper**: Planning Permission UK Scraper — Applications & Constraints. Search UK planning applications and constraints: England's national planning datasets by postcode, UPRN, coordinates or date, plus Cardiff and Northern Ireland council portals by keyword. Websites: planning.data.gov.uk, Planning Data, cardiff.gov.uk, Cardiff Council, planningni.gov.uk, Northern Ireland public planning register. Places: United Kingdom.
- **psa-population-report-lookup**: PSA OpenSTAT Population Tables — Philippines Census. Find official Philippine Statistics Authority census tables in PSA OpenSTAT: title, table ID, dimensions, update date and link. Websites: openstat.psa.gov.ph, PSA OpenSTAT. Places: Philippines.
- **seattle-restaurant-inspections-scraper**: Seattle & King County Restaurant Inspections Scraper. Export King County restaurant inspections for Seattle: scores, results, food safety ratings and RED/BLUE violations from public health data. Places: USA, Washington.
- **uk-food-hygiene-ratings-scraper**: UK Food Hygiene Ratings Scraper — FSA Open Data. Check UK food hygiene ratings in bulk from official FSA data: rating, inspection date, address, postcode and council. Websites: food.gov.uk, Food Standards Agency. Places: United Kingdom. Not: Scottish businesses get Pass or Improvement Required instead of a 0 to 5 rating.
- **uk-hm-treasury-sanctions-scraper**: UK Sanctions List Scraper — Names, Aliases, Regimes & Ships. Export the official UK Sanctions List (successor to the OFSI list) as JSON: names, aliases, regimes, measures, IDs and ships. Websites: gov.uk, UK Sanctions List. Places: United Kingdom. Guide: `../license-and-company-checks/sanctions-screening/guide.md`.
- **us-census-bureau-scraper**: US Census Bureau Data API Scraper. Query official US Census Bureau Data API datasets such as ACS and the Decennial Census by year, variables and geography. Returns structured rows with variable values, geography identifiers, the query URL and retrieval time. Websites: census.gov, US Census Bureau. Places: USA. Guide: `../homes-and-property-data/neighborhood-report/guide.md`.
- **usa-data-gov-datasets-scraper**: US Government Datasets Scraper — Data.gov Catalog & Links. Search Data.gov for US government datasets and export titles, publishers, tags, formats and download or API links for analysts. General tool: any US government dataset. Websites: data.gov, Data.gov. Places: USA.
- **usaspending-awards-scraper**: USAspending Awards Scraper — Federal Contracts & Grants API. Search USAspending federal awards by recipient, agency, state, keyword or amount and export contracts and grants as JSON. General tool: any federal award. Websites: usaspending.gov, USAspending. Places: USA.
- **waqi-air-quality-scraper**: Extract WAQI Air Quality Data with Forecasts. Extract real-time WAQI AQI, pollutant readings, weather, station coordinates, attribution, and forecasts for cities, stations, searches, and map bounds. Websites: waqi.info, World Air Quality Index. Places: world. Guide: `../homes-and-property-data/neighborhood-report/guide.md`.

## Also useful here (the whole line is in the file named)

- **az-roc-contractor-license-scraper**: AZ ROC Contractor License Scraper — Arizona Lookup. See `company-check.md`.
- **california-cannabis-license-scraper**: DCC License Search — California Cannabis License Lookup. See `company-check.md`.
- **california-dca-professional-license-scraper**: California DCA License Search — Bulk License Lookup. See `company-check.md`.
- **cms-nursing-home-ratings-scraper**: CMS Nursing Home Ratings Scraper. See `health.md`.
- **colorado-contractor-leads**: Colorado Contractor License Lookup — Electrical & Plumbing. See `company-check.md`.
- **connecticut-contractor-directory-leads-scraper**: CT Contractor License Lookup — Connecticut Contractor Leads. See `company-check.md`.
- **county-property-records-api**: County Property Records API — Owner, Assessor & Tax Data. See `property.md`.
- **daycare-license-lookup-scraper**: Daycare License Lookup — Licensed Daycare & Child Care Data. See `local-business.md`.
- **fda-drug-approvals-scraper**: FDA Drug Approvals Scraper — Drugs@FDA Approval History. See `health.md`.
- **fmcsa-carrier-safety-scraper**: DOT Number Lookup — FMCSA Carrier Safety Scraper. See `company-check.md`.
- **hdl-municipal-business-license-lookup**: HdL Business License Lookup — City License Records. See `company-check.md`.
- **healthcare-gov-scraper**: Healthcare.gov Scraper — Glossary, Articles & State Pages. See `health.md`.
- **illinois-license-scraper**: IDFPR License Lookup — Illinois Professional Licenses. See `company-check.md`.
- **illinois-roofing-contractor-directory-leads-scraper**: Illinois Roofing Contractors — IDFPR License Lookup & List. See `company-check.md`.
- **imf-world-economic-outlook-scraper**: IMF World Economic Outlook Scraper — GDP & Inflation Data. See `finance.md`.
- **la-business-licenses-scraper**: LA Business License Lookup — Los Angeles Active Businesses. See `company-check.md`.
- **louisiana-contractor-license-lookup**: Louisiana Contractor License Lookup: LSLBC Status & Contacts. See `company-check.md`.
- **massachusetts-construction-license-lookup**: Massachusetts Construction Supervisor License Lookup (CSL). See `company-check.md`.
- **michigan-contractor-license-lookup**: Michigan Contractor License Lookup: LARA Status Check. See `company-check.md`.
- **nc-licensing-board-general-contractors-scraper**: NC Contractor License Lookup & Verify — North Carolina. See `company-check.md`.
- **nj-property-tax-assessment-lookup**: NJ Property Tax Records — MOD-IV Block & Lot Lookup. See `property.md`.
- **nyc-property-sales-scraper**: NYC Property Sales Scraper — Rolling Sales Records. See `property.md`.
- **pest-control-license-scraper**: Pest Control License Lookup Scraper — Texas Licenses. See `company-check.md`.
- **sunbiz-florida-business-scraper**: Sunbiz Scraper — Florida Business Search & Officers. See `company-check.md`.
- **tdlr-texas-scraper**: TDLR License Scraper — Texas Contractor License Lookup. See `company-check.md`.
- **tennessee-contractor-license-lookup**: Tennessee Contractor License Lookup: TDCI Status & Limits. See `company-check.md`.
- **uk-land-registry-prices-scraper**: Land Registry Sold Prices Scraper — UK Price Paid Data. See `property.md`.
- **uk-ofsted-inspections-scraper**: Ofsted Reports Scraper — Ratings, Inspection History & PDFs. See `education-research.md`.
- **us-power-outages-by-county-scraper**: US Power Outage Tracker — Current Outages by County. See `news-events.md`.
- **virginia-dpor-professional-license-scraper**: DPOR License Lookup — Virginia Professional Licenses. See `company-check.md`.
- **washington-state-ev-population-scraper**: Electric Vehicle Population Data — Washington Registrations. See `vehicle.md`.
