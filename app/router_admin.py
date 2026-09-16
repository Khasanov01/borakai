from fastapi import APIRouter, Response

router_admin=APIRouter(prefix="/admin", tags= ["ADMIN PROJECT"])

@router_admin.get("/test")
async def test() -> dict:
    return {"message" : "decorator based admin API"}