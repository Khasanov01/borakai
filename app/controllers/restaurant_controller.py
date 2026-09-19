from fastapi import status, Request, Response, Depends
from fastapi.templating import Jinja2Templates
from prisma import Prisma
from app.prisma.client import get_prisma
from app.services.member_service import MemberService
from libs.utils import LOGGER
# RESTAURANT CONTROLLER

class RestaurantController:
     def __init__(self):
          self.templates = Jinja2Templates("app/views")
          pass
     
     def go_home(self, request:Request, response : Response):
          LOGGER.info("go_home", tag="GET")
          return self.templates.TemplateResponse(
               request=request, 
               name="home.html",
                 status_code=status.HTTP_200_OK)
     
     def get_signup(self, request:Request, response : Response):
          LOGGER.info("get_signup", tag="GET")
          return self.templates.TemplateResponse(
               request=request, 
               name="signup.html", 
               status_code=status.HTTP_200_OK)
     
     def process_signup(self, request:Request, response : Response):
          LOGGER.info("process_signup", tag="POST")
          pass
     
     def get_login(self, request:Request, response : Response):
          LOGGER.info("get_login", tag="GET")
          return self.templates.TemplateResponse(
               request=request, 
               name="login.html", 
               status_code=status.HTTP_200_OK)

     async def get_users(
               self, request : Request, response : Response, db: Prisma = Depends(get_prisma)
                         )-> Response:
          LOGGER.info("get_users", tag="GET")

          member_service=MemberService(db)
          users = await member_service.get_users()
          print("users", users)

          return self.templates.TemplateResponse(
               request=request, 
               name="users.html",
                 context={"users": users}, 
                 status_code=status.HTTP_200_OK )
