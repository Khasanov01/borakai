from fastapi import Request, Response
from fastapi.templating import Jinja2Templates
from app.services.member_service import MemberService
from libs.utils.custom_log import LOGGER
# RESTAURANT CONTROLLER

class RestaurantController:
     def __init__(self):
          self.templates = Jinja2Templates("app/views")
          pass
     
     def go_home(self, request:Request, response : Response):
          LOGGER.info("go_home", tag="GET")
          return self.templates.TemplateResponse(request=request, name="home.html")
     
     async def get_users(self, request : Request, response : Response)-> Response:
          LOGGER.info("get_users", tag="GET")

          member_service=MemberService()
          users = await member_service.get_users()
          print("users", users)

          return self.templates.TemplateResponse(
               request=request, name="users.html", context={"users": users} )
