from typing import List
from fastapi import HTTPException, status
from prisma import Prisma
import json
import asyncio
from app.services.view_service import ViewService
from libs.config import ADMIN_ALLOWED_PRODUCT_UPTADE_FIELDS
from libs.dto.product import ProductDto
from libs.utils import DETAIL, UPLOADER
from prisma.enums import ProductCollection, ViewGroup, ProductStatus

# Product Service Model


class ProductService:
    def __init__(self, db: Prisma):
        self.prisma = db
        self.view_service= ViewService(db)

    """SPA"""

    async def get_products(self, inquiry) -> List[ProductDto]:
        (page, limit, order, product_collection, search) = inquiry
        match = {"product_status": ProductStatus.PROCESS}
        if product_collection:
            match["product_collection"] = product_collection
        if search:
            match["product_name"] = {"contains": search}

        sort = [{order: "desc"}] if order != "product_price" else [
          {"product_price": "asc"}]
        skip = (page - 1) * limit

        products =await self.prisma.product.find_many(
          where=match,
          order=sort,
          skip=skip,
          take=limit
        )

        return products
    
    async def get_product(self, product_id, member_id)->ProductDto:
        #(1) Check product
        response =await self.prisma.product.find_unique(
            where={
                "id":product_id,
                "product_status": ProductStatus.PROCESS
            }
        )
        if not response:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=DETAIL.NO_DATA_FOUND
            )
        product=dict(response)

        #(2) Organize product views process
        if member_id:
            print("case1 authenticated member")
            view_input={
                "member_id": member_id, "view_ref_id":product_id,
                "view_group": ViewGroup.PRODUCT
            }
            view_exist= await self.view_service.check_view_existence(view_input)
            if not view_exist:
                print("case2: record new view")
                await self.view_service.insert_member_view(view_input)
                response= await self.prisma.product.update(
                    where={"id":product_id},
                    data={"product_views":{"increment":1}}
                )
                product=dict(response)

        return product

    """SSR"""

    async def get_all_products(self) -> list:

        products = await self.prisma.product.find_many(order={"created_at": "asc"})
        print("products:", products)
        return products

    async def create_new_product(self, input_data, images) -> dict:

        # 1. Eliminate empty images
        images = [img for img in images if img.filename and img.size > 0]
        if len(images) == 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=DETAIL.FILE_NOT_PROVIDED
            )

        # 2. Upload images
        paths = await asyncio.gather(*(UPLOADER(img, "products") for img in images))
        # paths=[await UPLOADER(img, "products") for img in images]
        input_data["product_images"] = json.dumps(paths)
        print("paths", paths)

        # 3. Share product input
        if input_data.get("product_collection") != ProductCollection.DRINK:
            input_data.pop("product_volume")
        else:
            input_data.pop("product_size")

        # 4. Create new product
        response = await self.prisma.product.create(data=input_data)
        if not response:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=DETAIL.CREATE_FAILED
            )
        new_product = dict(response)
        # print("new_product", new_product)

        return new_product

    async def update_chosen_product(self, input_data) -> dict:
        product_id = input_data.get("id")

        # 1. Validate allowed product fields
        update_data = {
            key: value for key, value in input_data.items()
            if key in ADMIN_ALLOWED_PRODUCT_UPTADE_FIELDS
            and value is not None
        }
        # 2. Update products
        response = await self.prisma.product.update(
            where={"id": product_id},
            data=update_data
        )

        if not response:
            raise HTTPException(
                status_code=status.HTTP_304_NOT_MODIFIED,
                detail=DETAIL.UPDATE_FAILED
            )
        updated_product = dict(response)

        return updated_product
