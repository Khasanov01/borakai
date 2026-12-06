import os
from typing import List
from fastapi import Depends, File, Form, Request, Response, UploadFile, status
from fastapi.encoders import jsonable_encoder
from prisma import Prisma
from app.prisma.client import get_prisma
from app.services.auth_service import AuthService
from app.services.member_service import MemberService
from libs.config import AUTH_TIMER
from libs.dto.member import LoginInputDto, MemberDto, SignupInputDto
from libs.middleware.authentication import verify_authentication
from libs.utils.custom_log import LOGGER


# MEMBER CONTROLLER
class MemberController:
    def __init__(self):
        self.auth_service = AuthService()
        pass

    async def get_restaurant(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
    )->MemberDto:
        LOGGER.info("get_restaurant", tag="GET")
        
        member_service=MemberService(db)
        restaurant= await member_service.get_restaurant() 
     
        response.status_code=status.HTTP_200_OK
        return restaurant

    async def signup(
            self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
            payload:SignupInputDto=SignupInputDto
        ) -> MemberDto:

        LOGGER.info("signup", tag="POST")

        input_data=payload.model_dump(exclude_unset=True, exclude_none=True)
        print("input data:", input_data)

        member_service = MemberService(db)
        member_data = await member_service.signup(input_data)

        #build token authentication
        encoded_data=jsonable_encoder(member_data)
        token = await self.auth_service.create_token(encoded_data)
        member_data["accessJWT"] = token
        print("token:", token)

       
        is_prod = os.getenv("ENVIRONMENT", "development").lower() == "production"
        response.set_cookie(
            key="accessJWT",
            value=token,
            httponly=False,
            secure=is_prod,
            samesite="None" if is_prod else "Lax",
            max_age=AUTH_TIMER * 3600,
            path="/"
        )
        response.status_code = status.HTTP_200_OK
        return member_data

    async def login(
            self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
            payload:LoginInputDto=LoginInputDto
        ) -> MemberDto:
        LOGGER.info("login", tag="POST")

        input_data=payload.model_dump(exclude_unset=True, exclude_none=True)
        print("input data:", input_data)

        member_service = MemberService(db)
        member_data = await member_service.login(input_data)

        #build token authentication
        encoded_data=jsonable_encoder(member_data)
        token = await self.auth_service.create_token(encoded_data)
        member_data["accessJWT"] = token
        print("token:", token)

       
        is_prod = os.getenv("ENVIRONMENT", "development").lower() == "production"
        response.set_cookie(
            key="accessJWT",
            value=token,
            httponly=False,
            secure=is_prod,
            samesite="None" if is_prod else "Lax",
            max_age=AUTH_TIMER * 3600,
            path="/"
        )
        response.status_code = status.HTTP_200_OK
        return member_data
    
    async def logout(self, request: Request, response:Response)-> bool:
        LOGGER.info("logout", tag="POST")

        # destroy token authentication
        is_prod = os.getenv("ENVIRONMENT", "development").lower() == "production"
        response.delete_cookie(
            key="accessJWT",
            path="/",
            secure=is_prod,
            samesite="None" if is_prod else "Lax",
        )
        return True
    
    @verify_authentication
    async def get_member_detail(
            self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
    )->MemberDto:
        LOGGER.info("get_member_detail", tag="GET")
        member=request.state.member
        member_id=member.get("id")

        member_service=MemberService(db)
        member_data=await member_service.get_member_detail(member_id)
        
        response.status_code=status.HTTP_200_OK
        return member_data
    
    @verify_authentication
    async def update_member(
            self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
            member_nick: str =Form(...), member_phone: str = Form(...),
            member_address: str = Form(...), member_desc: str = Form(...),
            image: UploadFile = File(None)
    )->MemberDto:
        LOGGER.info("update_member", tag="POST")

        member=request.state.member
        member_id=member.get("id")

        input_data={
           "member_nick": member_nick, "member_phone": member_phone,
           "member_address": member_address, "member_desc": member_desc
        }
        print(input_data)
        print(image)

        member_service=MemberService(db)
        member_data=await member_service.update_member(member_id, input_data, image)

        #build token authentication
        encoded_data=jsonable_encoder(member_data)
        token = await self.auth_service.create_token(encoded_data)
        member_data["accessJWT"] = token

        is_prod = os.getenv("ENVIRONMENT", "development").lower() == "production"
        response.set_cookie(
            key="accessJWT",
            value=token,
            httponly=False,
            secure=is_prod,
            samesite="None" if is_prod else "Lax",
            max_age=AUTH_TIMER * 3600,
            path="/"
        )
        response.status_code = status.HTTP_200_OK
        return member_data
    
    async def get_top_users(
        self, request: Request, response: Response, db: Prisma = Depends(get_prisma),
    )->List[MemberDto]:
        LOGGER.info("get_top_users", tag="GET")

        member_service=MemberService(db)
        users =await member_service.get_top_users()

        response.status_code=status.HTTP_200_OK

        return users