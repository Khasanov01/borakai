from fastapi import APIRouter

router = APIRouter(tags=["Rest API backend"])


@router.get("/test")
async def test() -> dict:
    return {"message": "decorator based test Rest API"}
