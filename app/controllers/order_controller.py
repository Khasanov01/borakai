from typing import List
from fastapi import Depends, Request, Response, Query, status
from prisma import Prisma
from prisma.enums import OrderStatus
from app.prisma.client import get_prisma
from app.services.order_service import OrderService
from libs.dto.order import NewOrderInputDto, OrderDto, UpdateOrderInputDto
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
    
    @verify_authentication
    async def get_my_orders(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
        page: int=Query(default=1),
        limit: int=Query(default=5),
        order_status: OrderStatus=OrderStatus
    )->List[OrderDto]:
        LOGGER.info("get_my_orders", tag="GET")
        member = request.state.member
        
        inquiry=(page, limit, order_status)
        print("inquiry:", inquiry)

        order_service=OrderService(db)
        member_orders= await order_service.get_my_orders(member, inquiry)

        response.status_code=status.HTTP_200_OK
        return member_orders
    
    @verify_authentication
    async def update_order(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
        payload: UpdateOrderInputDto=UpdateOrderInputDto
    )->OrderDto:
        LOGGER.info("update_order", tag="POST")

        member= request.state.member
        input_data=payload.model_dump(exclude_unset=True, exclude_none=True)
        print("input_data", input_data)

        order_service=OrderService(db)
        updated_order =await order_service.update_order(member, input_data)

        response.status_code=status.HTTP_200_OK
        return updated_order
