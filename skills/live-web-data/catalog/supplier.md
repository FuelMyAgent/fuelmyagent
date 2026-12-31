# Scrapers for supplier

Covers manufacturers, wholesalers, trade catalogs, business equipment and materials.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **alibaba-products-suppliers-scraper**: Alibaba Scraper — Product Search, Price Tiers & Suppliers. Scrape Alibaba search results and product pages: price tiers, MOQ, specs, lead times and verified suppliers. product links add 2.00/1,000. General tool: suppliers and manufacturers of any product. Websites: alibaba.com, Alibaba. Places: world. Guide: `../product-prices-and-suppliers/marketplace-product-research/guide.md`.
- **google-maps-scraper**: Google Maps Scraper — Business Leads, Phones & Ratings. Scrape Google Maps for local business leads, such as plumbers or dentists across many cities in one run: name, phone, website, address, rating, review count, hours and coordinates. General tool: any kind of place or business. Websites: google.com/maps, Google Maps. Places: world. Not: It gives no emails. countryCode takes only us, gb, ca, au, de, fr, es, it, jp, br, in, mx; elsewhere leave it out and give locationCoords and the full place name (results can be thinner). Guide: `../local-business-leads/find-business-leads/guide.md`.
- **google-shopping-scraper**: Google Shopping Scraper — Prices & Products. Scrape Google Shopping products, prices, merchants, ratings, delivery details, and links for ecommerce monitoring and comparison research. General tool: any kind of product. Websites: shopping.google.com, Google Shopping. Places: USA, United Kingdom, Germany, France, Canada, Australia, Japan, India, Brazil, Mexico, Spain, Italy, Netherlands, Sweden, Norway, Denmark, Finland, Poland, Singapore, United Arab Emirates. Guide: `../product-prices-and-suppliers/marketplace-product-research/guide.md`.

## The others

- **asc-global-mro-scraper**: ASC Global MRO Scraper — Part Prices & Availability. Look up ASC Global MRO parts by part number, keyword or product URL: title, USD price, stock status, product link and, for most parts, a description. No manufacturer, technical specifications or product photos. For MRO procurement teams. Websites: mro.ascglobal.com, ASC Global. Places: any. Not: It gives no manufacturer field, technical specifications or product photos.
- **atico-export-laboratory-equipment-scraper**: Atico Export Laboratory Equipment Catalog Scraper. Export the Atico Export laboratory equipment catalog: product names, specifications, categories and images for tenders and supplier research. Websites: aticoexport.com, Atico Export. Places: any.
- **blooms-by-the-box-flower-scraper**: Blooms by the Box Scraper — Wholesale Flower Prices & Stock. Export Blooms by the Box wholesale flower prices: per-stem price, quantity tiers, pack price, stock, stems per bunch and vase life. Websites: bloomsbythebox.com, Blooms by the Box. Places: any.
- **chefstore-wholesale-food-price-scraper**: CHEF’STORE Price Scraper — Wholesale Food & Case Prices. Scrape CHEF’STORE wholesale food prices by store: unit and case prices, sale flags, pack size, brand and stock. Websites: chefstore.com, CHEF'STORE. Places: USA.
- **fisher-scientific-product-scraper**: Fisher Scientific Product Scraper. Look up Fisher Scientific products by catalog number or product URL for lab supply procurement and price checks. Returns name, brand, list price per unit with promotions, specifications, GSA/VA and Greener Choice claims, and discontinued status. No category crawling. Websites: fishersci.com, Fisher Scientific. Places: USA. Not: It does not crawl categories; you must supply catalog numbers or product URLs.
- **grainger-scraper**: Grainger Scraper: Catalog Prices & Part Number Lookup. Scrape Grainger catalog prices by item number or keyword: web price, brand, manufacturer part number, specifications and category for MRO price monitoring. Websites: grainger.com, Grainger. Places: USA.
- **importyeti-scraper**: ImportYeti Scraper — US Importers, Suppliers & Shipments. Scrape ImportYeti US import data: importers, overseas suppliers, company profiles and bill of lading shipments. No ImportYeti API key. General tool: any US importer or supplier. Websites: importyeti.com, ImportYeti. Places: USA.
- **industrial-hardware-components-catalog-scraper**: Industrial Hardware & Components Catalog Scraper. Extract product data from supplier product or category page URLs: name, SKU, MPN, price, availability, category, description and images. Tested on Uline, where manufacturer and specifications stay empty. For procurement teams. Places: world. Not: On Uline, where it was tested, manufacturer and specifications stay empty.
- **iti-nyc-scraper**: ITI NYC Scraper — Jewelry Findings, Chains & Prices. Scrape the ITI NYC jewelry supply catalog: findings, chains and mountings with SKU, USD price, stock, metal, size and images. Websites: itinyc.com, ITI NYC. Places: USA.
- **labx-laboratory-equipment-scraper**: LabX Laboratory Equipment Scraper — Used Lab Listings. Scrape LabX used lab equipment listings with price, condition, manufacturer, model, seller and location for lab buyers and resellers. Websites: labx.com, LabX. Places: world.
- **stuller-jewelry-product-scraper**: Stuller Jewelry Product Scraper — Catalog Specs & Images. Extract Stuller jewelry product data from product URLs: item number, metal, stone, weight, specifications, options and images. Websites: stuller.com, Stuller. Places: any.
- **sysco-food-service-scraper**: Sysco Products Scraper — Catalog, SUPC Codes & Brands. Export Sysco products from the public catalog: SUPC item codes, names, brands, pack sizes and images for sourcing research. Websites: sysco.com, Sysco, Sysco Foodie. Places: any.
- **the-restaurant-warehouse-equipment-scraper**: Restaurant Equipment Scraper — The Restaurant Warehouse. Scrape restaurant equipment from The Restaurant Warehouse: prices, list prices, SKUs, brands, stock and images by category, URL or keyword. Websites: therestaurantwarehouse.com, The Restaurant Warehouse. Places: USA.
- **us-foods-catalog-scraper**: US Foods Catalog Scraper — Product List & Product IDs. Export the public US Foods catalog by category: product names, US Foods Product IDs and page URLs for foodservice sourcing lists. Websites: usfoods.com, US Foods. Places: USA.
- **usa-scientific-lab-equipment-scraper**: USA Scientific Lab Equipment Scraper — Prices & Specs. Scrape USA Scientific lab supplies and equipment: item numbers, USD web prices, list prices, specs, brands and images for procurement. Websites: usascientific.com, USA Scientific. Places: USA.
- **webstaurantstore-scraper**: WebstaurantStore Product Scraper. Scrape public WebstaurantStore product pages, search results, and catalog listings for product names, SKUs, brands, prices, availability, ratings, images, and descriptions. Websites: webstaurantstore.com, WebstaurantStore. Places: any.

## Also useful here (the whole line is in the file named)

- **auctiontime-scraper**: AuctionTime Equipment Auction Scraper. See `vehicle.md`.
- **caterpillar-catalog-scraper**: Caterpillar Equipment Specs Scraper — Cat.com Product Data. See `vehicle.md`.
- **machinery-trader-scraper**: Machinery Trader Scraper — Equipment Listings & Prices. See `vehicle.md`.
- **machineryzone-scraper**: MachineryZone Scraper — Used Heavy Equipment Listings. See `vehicle.md`.
- **machineseeker-scraper**: Machineseeker Scraper — Used Machinery Listings & Prices. See `vehicle.md`.
- **sheffield-pottery-scraper**: Sheffield Pottery Scraper — Catalog & Prices. See `product.md`.
