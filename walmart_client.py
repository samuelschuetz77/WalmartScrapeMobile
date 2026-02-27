import httpx

from models import PlatformProduct


class WalmartMobileClient:
    def __init__(self) -> None:
        self.headers = {
            "User-Agent": "WalmartMobileApp/23.15.0 (iPhone; CPU iPhone OS 17_1 like Mac OS X)",
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
        self.base_url = "https://www.walmart.com/orchestra/s1/graphql"

    async def get_product(self, item_id: str) -> PlatformProduct:
        payload = {
            "query": "query ProductById($itemId: String!) { product(itemId: $itemId) { id name price { value } ... } }",
            "variables": {"itemId": item_id},
        }

        async with httpx.AsyncClient() as client:
            await client.post(
                self.base_url,
                json=payload,
                headers=self.headers,
                timeout=15.0,
            )

            return PlatformProduct(
                source_id=item_id,
                source_url=f"https://www.walmart.com/ip/{item_id}",
                title=f"Mock Parsed Mobile Product {item_id}",
                price=24.99,
                in_stock=True,
                images=["https://i5.walmartimages.com/mock.jpg"],
            )