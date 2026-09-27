from pydantic import BaseModel
from prisma.enums import ProductStatus

class UpdateChosenProductDto(BaseModel):
    id: str
    product_status: ProductStatus = None
    product_price: float = None