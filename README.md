# Walmart Mobile Scraper (Flask + Scrapy)

Lightweight backend that triggers a Scrapy spider which posts directly to Walmart's mobile GraphQL endpoint and returns parsed JSON results.

## Getting Started

1. Ensure Docker is installed.
2. Run `docker compose up --build`.
3. Open `http://localhost:5000`.
4. Call `POST /api/scrape` with JSON:
   `{"query":"wireless earbuds"}`

## Notes

- The spider uses mobile-style headers and a baseline GraphQL payload.
- Live schema/fields can change; update `walmart_scraper/walmart_scraper/spiders/walmart.py` as needed.
