from typing import List
from fastapi import APIRouter, Response
from app.controllers.member_controller import MemberController
from app.controllers.order_controller import OrderController
from app.controllers.product_controller import ProductController
from libs.dto.member import MemberDto
from libs.dto.order import OrderDto
from libs.dto.product import ProductDto

router = APIRouter(tags=["Rest API backend"])
member_controller=MemberController()
product_controller = ProductController()
order_controller=OrderController()

@router.get("/test")
async def test() -> dict:
    return {"message": "decorator based test Rest API"}

# Member MVC
router.add_api_route(
    "/member/signup", member_controller.signup, methods=["POST"], response_model=MemberDto
)

router.add_api_route(
    "/member/login", member_controller.login, methods=["POST"], response_model=MemberDto
)

router.add_api_route(
    "/member/logout", member_controller.logout, methods=["POST"], response_model=bool
)

router.add_api_route(
    "/member/detail", member_controller.get_member_detail, methods=["GET"], response_model=MemberDto
)

router.add_api_route(
    "/member/update", member_controller.update_member, methods=["POST"], response_model=MemberDto
)

router.add_api_route(
    "/member/top-users", member_controller.get_top_users, methods=["GET"], response_model=List[MemberDto]
)

router.add_api_route(
    "/member/restaurant", member_controller.get_restaurant, methods=["GET"], response_model=MemberDto
)

# Product MVC
router.add_api_route(
    "/product/all", product_controller.get_products, methods=["GET"], response_model=List[ProductDto]
)

router.add_api_route(
    "/product/{product_id}", product_controller.get_product, methods=["GET"], response_model=ProductDto
)

# Order MVC
router.add_api_route(
    "/order/create", order_controller.create_order, methods=["POST"], response_model=OrderDto
)

router.add_api_route(
    "/order/all", order_controller.get_my_orders, methods=["GET"], response_model=List[OrderDto]
)

router.add_api_route(
    "/order/update", order_controller.update_order, methods=["POST"], response_model=OrderDto
)