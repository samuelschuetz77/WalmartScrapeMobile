from typing import List, Optional

from pydantic import BaseModel, Field


class PlatformProduct(BaseModel):
    """
    Universal product model.
    Pipeline: Walmart API -> PlatformProduct -> eBay/Shopify/Etsy API
    """

    source_id: str
    source_url: str
    title: str
    description: Optional[str] = None
    price: float
    currency: str = "USD"
    images: List[str] = Field(default_factory=list)
    upc: Optional[str] = None
    brand: Optional[str] = None
    in_stock: bool
