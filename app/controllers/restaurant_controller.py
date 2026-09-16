from fastapi import Request, Response
from fastapi.templating import Jinja2Templates
from app.services.member_service import MemberService
# RESTAURANT CONTROLLER

class RestaurantController:
     def __init__(self):
          self.templates = Jinja2Templates("app/views")
          pass
     
     def go_home(self, request:Request, response : Response):
          print("go_home")
          return self.templates.TemplateResponse(request=request, name="home.html")