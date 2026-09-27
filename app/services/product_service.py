from fastapi import HTTPException, status
from prisma import Prisma
import json
import asyncio
from libs.utils import DETAIL, UPLOADER
from prisma.enums import ProductCollection

#Product Service Model
class ProductService:
    def __init__(self, db : Prisma):
          self.prisma= db

    """SPA"""

    """SSR"""

    async def get_all_products(self)->list:
        
        products= await self.prisma.product.find_many(order={"created_at" : "asc"})
        print("products:", products)
        return products

    async def create_new_product(self, input_data, images)->dict:
         # 1. Eliminate empty images
         images = [img for img in images if img.filename and img.size > 0]
         if len(images)==0:
              raise HTTPException(
                   status_code=status.HTTP_400_BAD_REQUEST, 
                   detail = DETAIL.FILE_NOT_PROVIDED
              )
         
         # 2. Upload images
         paths = await asyncio.gather(*( UPLOADER(img, "products") for img in images))
         #paths=[await UPLOADER(img, "products") for img in images]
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
         new_product= dict(response)
         #print("new_product", new_product)

         return new_product