from fastapi import APIRouter, Response
from app.controllers.restaurant_controller import RestaurantController
from app.controllers.product_controller import ProductController

router_admin=APIRouter(prefix="/admin", tags= ["ADMIN PROJECT"])
restaurant_controller= RestaurantController()
product_controller= ProductController()

@router_admin.get("/test")
async def test() -> dict:
    return {"message" : "decorator based admin API"}

#MEMBER MVC

router_admin.add_api_route(
    "/", restaurant_controller.go_home, methods=["GET"], response_class=Response)
router_admin.add_api_route(
    "/signup", restaurant_controller.get_signup, methods=["GET"], response_class=Response
)
router_admin.add_api_route(
    "/signup", restaurant_controller.process_signup, methods=["POST"], response_class=Response
)
router_admin.add_api_route(
    "/login", restaurant_controller.process_login, methods=["POST"], response_class=Response
)
router_admin.add_api_route(
    "/logout", restaurant_controller.logout, methods=["GET"], response_class=Response
)
router_admin.add_api_route(
    "/login", restaurant_controller.get_login, methods=["GET"], response_class=Response
)
router_admin.add_api_route(
    "/check-me", restaurant_controller.check_auth_session, methods=["GET"], response_class=Response
)



router_admin.add_api_route(
    "/user/all", restaurant_controller.get_users, methods=["GET"], response_class=Response)
router_admin.add_api_route(
    "/user/edit", restaurant_controller.update_chosen_user, methods=["POST"], response_model=dict
)
#PRODUCT MVC
router_admin.add_api_route(
    "/product/all", product_controller.get_all_products, methods=["GET"], response_class= Response
)
router_admin.add_api_route(
    "/product/create", product_controller.create_new_product, methods=["POST"], response_class= Response
)
router_admin.add_api_route(
    "/product/edit", product_controller.update_chosen_product, methods=["POST"], response_model=dict
)

"""
Response (Rest API): JSONResponse, PydanticDTO
Response (Traditional API): HTMLResponse, TemplateResponse, RedirectResponse
"""

