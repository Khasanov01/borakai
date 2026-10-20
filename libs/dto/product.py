from datetime import datetime
from pydantic import BaseModel, JsonValue
from prisma.enums import ProductStatus, ProductVolume, ProductSize, ProductCollection

class UpdateChosenProductDto(BaseModel):
    id: str
    product_status: ProductStatus = None
    product_price: float = None

class ProductDto(BaseModel):
    id: str
    product_status: ProductStatus
    product_collection: ProductCollection
    product_name: str
    product_desc: str = None
    product_price: float
    product_left_count: int
    product_size: ProductSize
    product_volume: ProductVolume
    product_images: JsonValue
    product_views: int
    created_at: datetime
    updated_at: datetime