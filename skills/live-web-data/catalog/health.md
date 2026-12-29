# Scrapers for health

Covers doctors, clinics, hospitals, medicines, health insurance.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **google-maps-scraper**: Google Maps Scraper — Business Leads, Phones & Ratings. Scrape Google Maps for local business leads, such as plumbers or dentists across many cities in one run: name, phone, website, address, rating, review count, hours and coordinates. General tool: any kind of place or business. Websites: google.com/maps, Google Maps. Places: world. Not: It gives no emails. countryCode takes only us, gb, ca, au, de, fr, es, it, jp, br, in, mx; elsewhere leave it out and give locationCoords and the full place name (results can be thinner). Guide: `../local-business-leads/find-business-leads/guide.md`.
- **whatclinic-clinic-scraper**: WhatClinic Scraper — Clinic Lists, Reviews and Prices. Export WhatClinic clinics for any city: address, ServiceScore, rating, reviews and treatment prices for dental tourism research. General tool: any kind of clinic or treatment. Websites: whatclinic.com, WhatClinic. Places: world.

## The others

- **cms-nursing-home-ratings-scraper**: CMS Nursing Home Ratings Scraper. Search CMS Care Compare nursing-home records by location, ratings, ownership, beds, staffing, quality measures, and special-focus status. Returns one current Medicare-certified facility per result. For US nursing-home research, not patient data. /result + start. Websites: CMS Care Compare. Places: USA. Not: It is for nursing-home research and does not provide patient data.
- **fda-drug-approvals-scraper**: FDA Drug Approvals Scraper — Drugs@FDA Approval History. Export FDA drug approvals from Drugs@FDA by drug, sponsor, NDA/ANDA/BLA number or date, with review priority and label links. Websites: accessdata.fda.gov, Drugs@FDA, open.fda.gov, openFDA. Places: USA.
- **healthcare-gov-plan-scraper**: Healthcare.gov Plans Scraper — ACA Premiums & Subsidies. Export Healthcare.gov plans by ZIP: ACA marketplace premiums, subsidized prices, deductibles, out-of-pocket max, benefits. Websites: healthcare.gov, HealthCare.gov. Places: USA.
- **healthcare-gov-scraper**: Healthcare.gov Scraper — Glossary, Articles & State Pages. Export Healthcare.gov glossary terms, help articles, English and Spanish state pages and the site index as JSON from the official content API. Websites: healthcare.gov, Healthcare.gov. Places: USA.
- **healthline-medical-providers-directory-scraper**: Healthline Medical Provider Directory Scraper. Export Healthline doctors by specialty and city: NPI, phone, address, insurance accepted, telehealth and ratings. A doctor database. General tool: any kind of doctor. Websites: healthline.com, Healthline. Places: USA.
- **medicare-hospital-compare-scraper**: Medicare Hospital Compare Scraper — CMS Hospital Ratings. Export CMS Hospital Compare data for 5,400+ US hospitals: overall star rating, type, ownership, emergency services and address. Websites: data.cms.gov, CMS Provider Data Catalog. Places: USA.
- **pharmacychecker-scraper**: PharmacyChecker Scraper — Drug Price Comparison. Compare drug prices on PharmacyChecker: international pharmacy offers with unit and package prices, shipping and ships-from country. General tool: any medicine. Websites: pharmacychecker.com, PharmacyChecker. Places: world.
- **practo-doctors-scraper**: Practo Doctors Scraper — India Doctor List & Fees. Export Practo doctors for any Indian city and specialty: clinic, address, consultation fee, experience and recommendation %. General tool: any kind of doctor. Websites: practo.com, Practo. Places: India.
- **prescription-drug-prices-scraper**: Prescription Drug Prices Scraper — Cost Plus Drugs & NADAC. Look up US prescription drug prices by drug name, strength, form, NDC or treatment category: Cost Plus Drugs per-unit and per-fill prices with fees and stock, plus optional Medicaid NADAC pharmacy acquisition cost per NDC. General tool: any prescription medicine. Websites: costplusdrugs.com, Cost Plus Drugs, medicaid.gov, Medicaid NADAC. Places: USA.
- **rxlist-drug-information-scraper**: RxList Drug Information Scraper — Monographs & Side Effects. Extract RxList drug monographs as JSON: generic name, drug class, uses, dosage, side effects, interactions and warnings. General tool: facts on any medicine. Websites: rxlist.com, RxList. Places: any.

## Also useful here (the whole line is in the file named)

- **chemist-warehouse-scraper**: Chemist Warehouse Scraper — Product Data. See `product.md`.
- **mental-health-professionals-email-scraper**: Therapist Email List Scraper — Mental Health Professionals. See `contact.md`.
- **open-targets-platform-scraper**: Open Targets Platform Scraper. See `education-research.md`.
- **worldwide-dentist-scraper**: Dentist Leads Scraper — Email List, Phones & Ratings. See `local-business.md`.
