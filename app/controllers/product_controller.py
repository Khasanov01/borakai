from fastapi import status, Request, Response, Depends, Form, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from prisma import Prisma
from app.services.product_service import ProductService
from app.prisma.client import get_prisma
from libs.utils.custom_log import LOGGER


# Product Controller
class ProductController:
    def __init__(self):
        self.templates = Jinja2Templates("app/views")

    """SPA"""

    """SSR"""

    async def create_new_product(
            self, request : Request, response : Response, db: Prisma= Depends(get_prisma)
    )-> Response:
        LOGGER.info("create_new_product", tag="POST")

        product_service=ProductService(db)
        await product_service.create_new_product()

        return HTMLResponse(
            content="""<script>alert("Successful Creation")</script>"""
        )   
              