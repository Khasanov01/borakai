
from datetime import datetime
from typing import List
from prisma.enums import OrderStatus
from pydantic import BaseModel, PositiveInt

from libs.dto.member import MemberDto
from libs.dto.product import ProductDto


class NewOrderInputDto(BaseModel):
    product_id: str
    item_price: float
    item_quantity: int

class UpdateOrderInputDto(BaseModel):
    order_id: str
    order_status: OrderStatus=None
    

# OrderItemDto
class OrderItemDto(BaseModel):
    id: str
    item_quantity: PositiveInt
    item_price: float
    product: ProductDto

# OrderDto
class OrderDto(BaseModel):
    id: str
    order_total: float
    order_delivery: float
    order_status: OrderStatus
    member: MemberDto
    orderitems: List[OrderItemDto]
    created_at: datetime
    updated_at: datetime