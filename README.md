# Mobile-First Cross-Posting API

A high-performance backend designed to extract data from Walmart's mobile API endpoints and convert it into a standardized schema for cross-platform publishing.

## Getting Started

1. Ensure Docker is installed.
2. Run `docker-compose up --build`
3. Open `http://localhost:8000/docs` in your browser.

You can interact with and test the scraper directly through the Swagger UI provided by FastAPI.

To make `walmart_client.py` functional with real data, you will need to capture exactly what the Walmart mobile app is sending to their servers.