from fastapi import HTTPException, status
from libs.utils import DETAIL, UPLOADER
from prisma.enums import MemberType
from prisma import Prisma
import bcrypt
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
          image_path = await UPLOADER(image, "members")
          print("image_path:", image_path)
          input_data["member_image"]=image_path

          #3 Hash password
          password=input_data.get("member_password")
          print("password:", password)
          
          salt=bcrypt.gensalt()
          print("salt", salt)
          encoded_password=password.encode()
          hashed_password=bcrypt.hashpw(encoded_password, salt).decode()
          input_data["member_password"]=hashed_password
          print("hashed_password:", hashed_password)
          
          #4 Create restaurant
          response_restaurant = await self.prisma.member.create(data=input_data)
          restaurant= dict(response_restaurant)
          restaurant.pop("member_password")

          return restaurant

     async def get_users(self)-> list:
          users= await self.prisma.member.find_many(where={})
          return users