from fastapi import APIRouter, Response
from app.controllers.restaurant_controller import RestaurantController

router_admin=APIRouter(prefix="/admin", tags= ["ADMIN PROJECT"])
restaurant_controller= RestaurantController()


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

"""
Response (Rest API): JSONResponse, PydanticDTO
Response (Traditional API): HTMLResponse, TemplateResponse, RedirectResponse
"""

#PRODUCT MVC