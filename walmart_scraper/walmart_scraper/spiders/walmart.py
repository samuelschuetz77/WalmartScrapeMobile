import json

import scrapy


class WalmartMobileSpider(scrapy.Spider):
    name = "walmart"

    def __init__(self, query="", *args, **kwargs):
        super(WalmartMobileSpider, self).__init__(*args, **kwargs)
        self.query = query
        self.headers = {
            "User-Agent": "WalmartMobileApp/23.15.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X)",
            "Accept": "application/json",
            "Content-Type": "application/json",
            "WM_SVC.NAME": "walmart.mobile.client",
        }

    def start_requests(self):
        url = "https://www.walmart.com/orchestra/s1/graphql"
        payload = {
            "query": """
            query Search($query: String!) {
                search(query: $query) {
                    items {
                        id
                        name
                        price { value }
                        image { url }
                        sellerName
                    }
                }
            }
            """,
            "variables": {"query": self.query},
        }

        yield scrapy.Request(
            url=url,
            method="POST",
            headers=self.headers,
            body=json.dumps(payload),
            callback=self.parse,
        )

    def parse(self, response):
        try:
            data = json.loads(response.text)
        except json.JSONDecodeError:
            self.logger.error("Failed to decode JSON from mobile API. Possibly blocked.")
            return

        items = data.get("data", {}).get("search", {}).get("items", [])

        for item in items:
            yield {
                "title": item.get("name"),
                "price": item.get("price", {}).get("value"),
                "url": f"https://www.walmart.com/ip/{item.get('id')}",
                "image": item.get("image", {}).get("url"),
                "seller": item.get("sellerName", "Walmart"),
            }