from typing import List
from fastapi import HTTPException, status
from libs.config import ADMIN_ALLOWED_MEMBER_UPDATE_FIELDS
from libs.dto.member import MemberDto
from libs.utils import DETAIL, UPLOADER
from prisma.enums import MemberType, MemberStatus
from prisma import Prisma
import bcrypt
#  MEMBER SERVICE MODULE

class MemberService:
     def __init__(self, db: Prisma):
          self.prisma=db
     """SPA"""

     async def get_restaurant(self)->MemberDto:
          response= await self.prisma.member.find_first(
               where={
                    "member_type":MemberType.RESTAURANT
               }
          )
          if not response:
               raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=DETAIL.NO_DATA_FOUND              
               )
          restaurant=dict(response)
          
          return restaurant

     async def signup(self, input_data)-> MemberDto:
         #(1) Hash Password
         password=input_data.get("member_password")
         salt=bcrypt.gensalt()
         hashed_password=bcrypt.hashpw(password.encode(), salt).decode()
         print(hashed_password)

         #(2) Create New Member
         response=await self.prisma.member.create(
              data={
                "member_nick": input_data["member_nick"],
                "member_phone": input_data["member_phone"],
                "member_password": hashed_password
              }
         )
         member_data=dict(response)
         return member_data

     async def login(self, input_data)-> MemberDto:
         #(1) Check Member Existence
         response= await self.prisma.member.find_first(
              where={
                   "member_nick": input_data["member_nick"],
                   "member_status": {"not":MemberStatus.DELETE}
              }
         )
         if not response:
              raise HTTPException(
                   status_code=status.HTTP_404_NOT_FOUND,
                   detail=DETAIL.NO_MEMBER_NICK
              )
         member=dict(response)
         #(2) Check Member Permission
         if member.get("member_status")==MemberStatus.BLOCK:
              raise HTTPException(
                   statuse_code=status.HTTP_403_FORBIDDEN, detail=DETAIL.BLOCKED_USER
              )
              
         #(3) Password Validation
         password=input_data.get("member_password")
         hashed_password=member.get("member_password")
         is_match=bcrypt.checkpw(password.encode(), hashed_password.encode())
         if not is_match:
              raise HTTPException(
                   status_code=status.HTTP_401_UNAUTHORIZED, detail=DETAIL.WRONG_PASSWORD
              )

         return member

     async def get_member_detail(self, member_id)-> MemberDto:
          response= await self.prisma.member.find_first(
               where={
                    "id": member_id,
                    "member_status": MemberStatus.ACTIVE
               }
          )
          if not response:
               raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail=DETAIL.NO_DATA_FOUND
               )
          member_data= dict(response)

          return member_data
     
     async def update_member(self, member_id, input_data, image)-> MemberDto:
          # (1) Upload image if exist
          if image is not None:
               image_path=await UPLOADER(image, "members")
               input_data["member_image"]=image_path

          # (2) Update member data
          response =await self.prisma.member.update(
               where={"id": member_id},
               data=input_data
          )
          if not response:
               raise HTTPException(
                    status_code=status.HTTP_304_NOT_MODIFIED, detail=DETAIL.UPDATE_FAILED
               )
          
          member_data=dict(response)
          return member_data

     async def get_top_users(self)->List[MemberDto]:
          users = await self.prisma.member.find_many(
               where={
                    "member_status":MemberStatus.ACTIVE,
                    "member_points": {
                         "gte":1
                    }
               },
               order=[
                    {"member_points": "desc"}
               ],
               take=4
          )

          return users
     async def add_user_point(self, member_id, point)->bool:
          await self.prisma.member.update(
               where={
                  "id": member_id,
                  "member_type": MemberType.USER,
                  "member_status": MemberStatus.ACTIVE
               },
               data={
                    "member_points": {
                         "increment": point
                    }
               }
          )
          return True
    
     """SSR"""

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
     
     async def process_login(self, input_data)-> dict:
          
          (member_nick, member_password)=input_data

          #1 Check restaurant existence
          response = await self.prisma.member.find_first(
               where={"member_nick": member_nick}
          )
          if not response:
               raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail= DETAIL.NO_DATA_FOUND
               )
          member_data=dict(response)
          
          #2 Password validation

          hashed_password= member_data.get("member_password")
          print("hashed_password:", hashed_password)
          is_match=bcrypt.checkpw(
               member_password.encode(), hashed_password.encode())
          if not is_match:
               raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, detail = DETAIL.WRONG_PASSWORD
               )
          member_data.pop("member_password")
          return member_data
          
     async def get_users(self)-> list:
          users= await self.prisma.member.find_many(
               where={"member_type": MemberType.USER},
               order={"created_at":"asc"}
          )
          return users
     
     async def update_chosen_user(self, input_data)->dict:
          user_id=input_data.get("id")

          # 1. Check admin update permission
          input_data={
               key: value for key, value in input_data.items()
               if key in ADMIN_ALLOWED_MEMBER_UPDATE_FIELDS
               and value is not None
          }

          # 2. Update member info
          response = await self.prisma.member.update(
               where={"id":user_id},
               data=input_data
          )
          if not response:
               raise HTTPException(
                    status_code=status.HTTP_304_NOT_MODIFIED,
                    detail=DETAIL.UPDATE_FAILED
               )
          updated_user=dict(response)

          print("result:", updated_user)
          return updated_user
