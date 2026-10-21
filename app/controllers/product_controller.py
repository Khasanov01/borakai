from fastapi import Path, Query, status, Request, Response, Depends, Form, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from prisma import Prisma
from prisma.enums import ProductSize, ProductVolume, ProductCollection
from app.services.product_service import ProductService
from app.prisma.client import get_prisma
from libs.dto.product import ProductDto, UpdateChosenProductDto
from libs.middleware.retriever import retriever
from libs.middleware.authorization import verify_authorization
from libs.utils.custom_log import LOGGER
from typing import List

from libs.utils.error_handler import DETAIL


# Product Controller
class ProductController:
    def __init__(self):
        self.templates = Jinja2Templates("app/views")

    """SPA"""

    async def get_products(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
        page: int = Query(default=1),
        limit: int = Query(default=4),
        order: int = Query(default="created_at"),
        product_collection: ProductCollection = None,
        search: str = None
    ) -> List[ProductDto]:
        LOGGER.info("get_products", tag="GET")

        inquiry = (page, limit, order, product_collection, search)
        print("inquiry:", inquiry)

        product_service=ProductService(db)
        products= await product_service.get_products(inquiry)

        response.status_code=status.HTTP_200_OK
        return products

    @retriever
    async def get_product(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
        product_id: str=Path(min_length=10)
    )->ProductDto:
        LOGGER.info("get_product", tag="GET")

        member=request.state.member
        member_id=member.get("id") if member else None
        print("member_id: ", member_id)

        print("product_id", product_id)
        product_service=ProductService(db)
        product= await product_service.get_product(product_id, member_id)

        response.status_code=status.HTTP_200_OK
        return product

    """SSR"""
    @verify_authorization
    async def get_all_products(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
    ) -> Response:
        LOGGER.info("get_all_products", tag="GET")

        product_service = ProductService(db)
        products = await product_service.get_all_products()
        return self.templates.TemplateResponse(
            request=request,
            context={"products": products},
            name="product.html",
            status_code=status.HTTP_200_OK
        )

    @verify_authorization
    async def create_new_product(
            self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
        product_name: str = Form(...), product_desc: str = Form(...),
        product_price: float = Form(...), product_left_count: int = Form(...),
        product_size: ProductSize = Form(None), product_volume: ProductVolume = Form(None),
        product_collection: ProductCollection = Form(...),
        images: List[UploadFile] = File(...)
    ) -> Response:
        try:
            LOGGER.info("create_new_product", tag="POST")

            input_data = {
                "product_name": product_name, "product_desc": product_desc,
                "product_price": product_price, "product_left_count": product_left_count,
                "product_size": product_size, "product_volume": product_volume,
                "product_collection": product_collection
            }
            print("input_data", input_data)

            product_service = ProductService(db)
            await product_service.create_new_product(input_data, images)

            return HTMLResponse(
                content="""<script>alert("Successful Creation");
            window.location.replace('/admin/product/all');</script>"""
            )
        except Exception as err:
            print("create_new_product, error:", err)
            return HTMLResponse(
                content=f"""<script>alert("{DETAIL.CREATE_FAILED}")</script>"""
            )

    @verify_authorization
    async def update_chosen_product(
        self, request: Request, response: Response,
        payload: UpdateChosenProductDto,
        db: Prisma = Depends(get_prisma),
    ) -> dict:
        LOGGER.info("update_chosen_product", tag="POST")

        input_data = payload.model_dump(exclude_unset=True, exclude_none=True)

        product_service = ProductService(db)
        result = await product_service.update_chosen_product(input_data)
        return {"status": "success", "result": result}
