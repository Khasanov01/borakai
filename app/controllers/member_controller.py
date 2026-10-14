from fastapi import Depends, Request, Response, status
from prisma import Prisma
from app.prisma.client import get_prisma
from app.services.member_service import MemberService
from libs.dto.member import LoginInputDto, MemberDto, SignupInputDto
from libs.utils.custom_log import LOGGER


# MEMBER CONTROLLER
class MemberController:
    def __init__(self):
        pass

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
        response.status_code = status.HTTP_200_OK
        return member_data
    
    async def logout(self, request: Request, response:Response)-> bool:
        LOGGER.info("logout", tag="POST")

        # destroy token authentication
        return True