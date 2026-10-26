
from typing import List
from fastapi import HTTPException, status
from prisma import Prisma
from prisma.enums import OrderStatus
from app.services.member_service import MemberService
from libs.dto.order import OrderDto
from libs.utils import DETAIL

class OrderService:
    def __init__(self, db:Prisma):
        self.prisma=db
        self.member_service=MemberService(db)
        
    async def create_order(self, member, input_data)->OrderDto:
        # (1) calculate delivery and order total amount
        amount=sum(
            item["item_price"]*item["item_quantity"] for item in input_data)
        delivery= 5.0 if amount<100 else 0.0
        total_amount=amount+delivery
        

        # (2) crate new order
        response= await self.prisma.order.create(
            data={
                "order_total":total_amount,
                "order_delivery": delivery,
                "member_id": member.get("id"),

            }
        )
        if not response:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail=DETAIL.SOMETHING_WENT_WRONG
            )
        new_order=dict(response)
        new_order_id=new_order.get("id")
        print(new_order_id)

        # (3) create order related items
        item_counts=await self.record_order_items(new_order_id, input_data)
        print("order_item count :", item_counts)

        # (4) fetch order detail
        response= await self.prisma.order.find_unique(
            where={"id":new_order_id},
            include={
                "member": True,
                "orderitems": {
                    "include":{
                       "product": True
                    }
                }
            }
        )
        order_detail=dict(response)
        return order_detail

    async def record_order_items(self, new_order_id, input_data)->int:
        order_items=[
            {
                "order_id": new_order_id,
                "product_id": i.get("product_id"),
                "item_price": i.get("item_price"),
                "item_quantity": i.get("item_quantity"),
            }
            for i in input_data
        ]
        return await self.prisma.orderitem.create_many(data=order_items)
    
    async def get_my_orders(self, member, inquiry)->List[OrderDto]:
        member_id=member.get("id")
        (page, limit, order_status)=inquiry
        match={"member_id": member_id, "order_status": order_status}

        member_orders=await self.prisma.order.find_many(
            where=match,
            skip=(page-1) * limit,
            take=limit,
            order={"updated_at": "desc"},
            include={
                "member": True,
                "orderitems": {
                    "include":{
                       "product": True
                    }
                }
            }
        )
        return member_orders
    
    async def update_order(self, member, input_data)->OrderDto:
        #(1) Update Order and retrieve detailed order
        member_id=member.get("id")
        response = await self.prisma.order.update(
            where={
                "id":input_data["order_id"],
                "member_id":member_id
            },
            data={
                "order_status": input_data["order_status"]
            },
            include={
                "member": True,
                "orderitems": {
                    "include": {
                        "product": True
                    }
                }
            }
        )
        if not response:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=DETAIL.NO_DATA_FOUND
            )
        updated_order=dict(response)

        #(2) Increament member points via processing
        if input_data["order_status"]==OrderStatus.PROCESS:
            point_increment= await self.member_service.add_user_point(member_id, 1)
            print("point_increment", point_increment)

        return updated_order