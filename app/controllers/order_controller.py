from typing import List
from fastapi import Depends, Request, Response, status
from prisma import Prisma
from app.prisma.client import get_prisma
from app.services.order_service import OrderService
from libs.dto.order import NewOrderInputDto, OrderDto
from libs.middleware.authentication import verify_authentication
from libs.utils.custom_log import LOGGER

#Order Controller
class OrderController:
    def __init__(self):
        pass
    
    @verify_authentication
    async def create_order(
        self, request: Request, response: Response,
        payload: List[NewOrderInputDto], db: Prisma = Depends(get_prisma),
    )->OrderDto:
        LOGGER.info("create_order", tag="POST")

        member=request.state.member
        input_data=[item.model_dump(
            exclude_unset=True, exclude_none=True) for item in payload]
        print("input_data", input_data)

        order_service=OrderService(db)
        order_detail= await order_service.create_order(member, input_data)

        response.status_code=status.HTTP_201_CREATED
        return order_detail