from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from models import PlatformProduct
from walmart_client import WalmartMobileClient

app = FastAPI(
    title="Cross-Post Platform API",
    description="Extracts e-commerce data via mobile APIs and formats for cross-posting.",
    version="0.1.0",
)

walmart_client = WalmartMobileClient()


class ProductRequest(BaseModel):
    url_or_id: str


@app.post("/api/v1/fetch/walmart", response_model=PlatformProduct)
async def fetch_walmart_product(request: ProductRequest) -> PlatformProduct:
    """
    Takes a URL or Item ID and extracts it via the mobile client.
    """
    item_id = request.url_or_id.split("/")[-1] if "walmart.com" in request.url_or_id else request.url_or_id

    try:
        product = await walmart_client.get_product(item_id)
        return product
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/v1/publish/ebay")
async def publish_to_ebay(product: PlatformProduct) -> dict:
    """
    Skeleton endpoint for the end goal.
    Accepts the standardized model and prepares it for eBay's Inventory API.
    """
    return {"status": "success", "message": f"'{product.title}' successfully formatted for eBay."}