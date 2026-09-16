from fastapi import APIRouter
from app.controllers.member_controller import MemberController

router = APIRouter(tags=["Rest API backend"])


@router.get("/test")
async def test() -> dict:
    return {"message": "decorator based test Rest API"}
