from fastapi import APIRouter, Response
from app.controllers.restaurant_controller import RestaurantController

router_admin=APIRouter(prefix="/admin", tags= ["ADMIN PROJECT"])
restaurant_controller= RestaurantController()


@router_admin.get("/test")
async def test() -> dict:
    return {"message" : "decorator based admin API"}

#MEMBER MVC

router_admin.add_api_route(
    path="/", endpoint=restaurant_controller.go_home, methods=["GET"], response_class=Response)

router_admin.add_api_route(
    path="/user/all", endpoint=restaurant_controller.get_users, methods=["GET"], response_class=Response)

"""
Response (Rest API): JSONResponse, PydanticDTO
Response (Traditional API): HTMLResponse, TemplateResponse, RedirectResponse
"""

#PRODUCT MVC