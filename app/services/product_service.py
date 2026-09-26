from fastapi import HTTPException, status
from prisma import Prisma

#Product Service Model
class ProductService:
    def __init__(self, db : Prisma):
          self.prisma= db

    """SPA"""

    """SSR"""
    async def create_new_product(self)->dict:
         print("create_new_product method")
         pass