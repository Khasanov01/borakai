from fastapi import APIRouter, Response
from controllers.restaurant_controller import RestaurantController

router_admin=APIRouter(prefix="/admin", tags= ["ADMIN PROJECT"])
restaurant_controller= RestaurantController()


@router_admin.get("/test")
async def test() -> dict:
    return {"message" : "decorator based admin API"}

#MEMBER MVC

#PRODUCT MVC