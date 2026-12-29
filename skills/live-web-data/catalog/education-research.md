# Scrapers for education-research

Covers schools, courses, research papers.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **google-scholar-scraper**: Google Scholar Scraper. Scrape Google Scholar results with paper titles, authors, publication details, citation counts, related links, and research metadata. General tool: any research topic. Websites: scholar.google.com, Google Scholar. Places: any. Not: Returns search snippets rather than the full text of papers.
- **semantic-scholar-scraper**: Semantic Scholar Scraper — Papers, Authors & Citations. Search Semantic Scholar papers and authors, retrieve abstracts, TLDRs, citation counts, references, citing papers, external IDs, and open-access PDF metadata for literature reviews and AI-agent research workflows. Uses the public Academic Graph API. General tool: any research topic. Websites: semanticscholar.org, Semantic Scholar. Places: any.
- **openalex-scholarly-works-scraper**: OpenAlex Scholarly Works Scraper — Search & Filter. Search OpenAlex scholarly works by topic, date, type, citations, author, institution, source, and open-access status. Returns one traceable work record per item for literature reviews and bibliometric research. it does not download full text. General tool: any research topic. Websites: openalex.org, OpenAlex. Places: any. Not: It returns metadata only and does not download full text.

## The others

- **doab-open-access-books-scraper**: Open Access Books Scraper — DOAB Metadata, ISBN & DOI. Export open access books from the Directory of Open Access Books (DOAB): titles, authors, ISBNs, DOIs and PDF links for libraries. Websites: doabooks.org, Directory of Open Access Books. Places: any. Not: The full-text link may lead to a landing page instead of a PDF.
- **edx-course-scraper**: edX Courses Scraper — Course Titles, Links & Descriptions. Scrape edX courses by topic or course URL into title, link, course ID, description and image records for course research. Websites: edx.org, edX. Places: any. Not: It returns only live courses. Guide: `../jobs-and-salaries/skills-to-learn/guide.md`.
- **greatschools-nces-directory**: NCES School Lookup — US School Directory & Locations. Look up US public schools by NCES ID for name, address, coordinates, district, grade span and website from the NCES public directory. Websites: nces.ed.gov, NCES, greatschools.org, GreatSchools. Places: USA.
- **greatschools-scraper**: GreatSchools Scraper — School Ratings, Reviews & Demographics. Scrape GreatSchools ratings for every school in a US city: test scores, enrollment, address, phone, principal, demographics and reviews. Websites: greatschools.org, GreatSchools. Places: USA. Guide: `../homes-and-property-data/neighborhood-report/guide.md`.
- **hgnc-gene-symbols-scraper**: HGNC Gene Symbols Scraper. Search the public HGNC complete gene set by symbol, name, identifier, alias, status, locus group, or locus type and return structured gene records for bioinformatics and research pipelines. Websites: genenames.org, HGNC. Places: any. Not: It covers human genes only.
- **nasa-technical-reports-scraper**: NASA Technical Reports Scraper: NTRS Search & PDF Links. Search NASA NTRS technical reports and export titles, abstracts, authors, centers, report and funding numbers, and PDF links. Websites: ntrs.nasa.gov, NASA Technical Reports Server. Places: any.
- **open-citations-scraper**: Citation Count & DOI Citations Scraper — OpenCitations. Get citation counts, citing papers, references and metadata by DOI, PMID or OMID from the OpenCitations open index, for bibliometrics. General tool: any paper by ID. Websites: opencitations.net, OpenCitations. Places: any.
- **open-targets-platform-scraper**: Open Targets Platform Scraper. Search Open Targets for targets, diseases, drugs, variants, studies, credible sets, and API metadata through its public GraphQL API. Websites: platform.opentargets.org, Open Targets. Places: any.
- **uk-ofsted-inspections-scraper**: Ofsted Reports Scraper — Ratings, Inspection History & PDFs. Scrape Ofsted reports for schools, nurseries and childminders in England: URN, rating, inspection history and PDF links. Websites: reports.ofsted.gov.uk, Ofsted. Places: United Kingdom. Not: Current single-word ratings are returned only when the site shows them.
- **urban-dictionary-definitions-scraper**: Urban Dictionary API Scraper — Slang Definitions. Look up Urban Dictionary slang definitions in bulk: definition, usage example, author, date and source URL for up to 25 terms. Websites: urbandictionary.com, Urban Dictionary. Places: any.

## Also useful here (the whole line is in the file named)

- **daycare-license-lookup-scraper**: Daycare License Lookup — Licensed Daycare & Child Care Data. See `local-business.md`.
- **skool-content-scraper**: Skool Scraper — Community Posts, Comments & Classroom. See `social-media.md`.
