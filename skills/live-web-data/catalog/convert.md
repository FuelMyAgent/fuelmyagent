# Scrapers for convert

Covers read or turn a given web page, picture, video or file into text or a table; make or repair pictures.

Each line: name (use it as `muhammadafzal/<name>`), title, what it gives, websites, places, limits and its guide. Prices and whether it works today: read them with `fetch-actor-details`.

## General tools of this kind

- **ai-web-extractor**: AI Web Scraper — Extract Website Data to Structured JSON. Extract data from websites into structured JSON with AI: name the fields in plain English, no CSS selectors. For analysts and AI agents. General tool: any kind of web page. Places: world.
- **rag-web-browser**: RAG Chunking Crawler — Web Pages to Text Chunks. Crawl public web pages into RAG-ready text chunks with your chunk size and overlap, plus source URL, title and headings. General tool: any public web page. Places: world. Not: It does not generate embeddings.
- **image-ocr-scraper**: Extract Text from Image URLs — Image OCR Scraper. Extract text from image URLs in bulk: screenshots, receipts, menus and scans. Returns recognized text and a confidence score. General tool: any image with text. Places: any. Not: Text recognition is supported for English, German, French and Spanish.
- **youtube-transcript-extractor**: YouTube Transcript Extractor — Manual & Auto Captions. Extract YouTube transcripts from video links or IDs: timed segments and full text, manual or auto-generated captions, any language. General tool: any public YouTube video with captions. Websites: youtube.com, YouTube. Places: any. Not: It only reads captions that already exist on YouTube. Guide: `../competitor-ads-and-social-trends/social-content-research/guide.md`.

## The others

- **coloring-book-generator**: Coloring Page Generator — Printable SVG Coloring Book. Generate printable coloring book pages as black-and-white SVG line art: 33 distinct animals and objects, up to 50 different pages per book, page size, complexity and seed. Places: any. Not: It draws only from a fixed library of 33 subjects, and unrecognised themes produce animal pages.
- **html-to-json-smart-parser**: HTML to JSON Smart Parser — Pages, Tables & Links. Convert HTML to JSON from URLs, pasted HTML or files: headings, links, tables, JSON-LD and custom fields. No API key needed. General tool: any web page or HTML. Places: any.
- **loom-video-downloader**: Loom Video Downloader & Transcript Extractor. Extract Loom video transcripts with timestamps, SRT and WebVTT captions, title, creator and duration from public links; MP4 when the owner allows. Websites: loom.com, Loom. Places: any. Not: MP4 download works only when the video owner allows it.
- **manga-colorizer**: Manga Colorizer — AI Comic Page Coloring. Colorize black-and-white manga and comic pages with AI while preserving panels, line art, speech bubbles, text, and composition. Places: any.
- **smart-article-extractor**: Article Scraper — Extract Article Text & Metadata. Scrape article text and metadata from public URLs: title, author, dates, headings, images, word count and reading time. General tool: any public article URL. Places: world.
- **vintage-photo-restorer**: Old Photo Restoration — Restore Old Photos in Bulk. Restore old photos in bulk from image URLs: dust and scratch repair, denoising, contrast recovery, before/after previews. Places: any. Not: Faces are not regenerated, since it uses only classical image-processing filters.

## Also useful here (the whole line is in the file named)

- **youtube-thumbnail-downloader**: YouTube Thumbnail Downloader — HD Images. See `social-media.md`.
