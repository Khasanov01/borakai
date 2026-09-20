from fastapi import HTTPException, status
from libs.utils import DETAIL, UPLOADER
from prisma.enums import MemberType
from prisma import Prisma
#  MEMBER SERVICE MODULE

class MemberService:
     def __init__(self, db: Prisma):
          self.prisma=db
     
     async def process_signup(self, input_data, image)-> dict:
          #1 Check restaurant existence
          response= await self.prisma.member.find_first(
               where={"member_type": MemberType.RESTAURANT}
          )
          if response:
               raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                   detail=DETAIL.RESTAURANT_EXIST )

          #2 Upload image
          print("image:", image)
          await UPLOADER(image, "members")
          #3 Hash password
          #4 Create restaurant
          pass

     async def get_users(self)-> list:
          users= await self.prisma.member.find_many(where={})
          return users