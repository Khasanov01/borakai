from fastapi import HTTPException, status, Request, Response, Depends, Form, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.encoders import jsonable_encoder
from prisma import Prisma
from prisma.enums import MemberType
from app.prisma.client import get_prisma
from app.services.member_service import MemberService
from libs.dto.member import UpdateChosenUserDto
from libs.middleware.authorization import verify_authorization
from libs.utils import LOGGER
from libs.utils.error_handler import DETAIL
# RESTAURANT CONTROLLER

class RestaurantController:
     def __init__(self):
          self.templates = Jinja2Templates("app/views")
          pass
     
     def go_home(self, request:Request, response : Response):
          LOGGER.info("go_home", tag="GET")
          restaurant=request.session.get("restaurant")
          return self.templates.TemplateResponse(
               request=request, 
               name="home.html",
               context={"restaurant" : restaurant},
               status_code=status.HTTP_200_OK
          )
     
     def get_signup(self, request:Request, response : Response):
          LOGGER.info("get_signup", tag="GET")
          return self.templates.TemplateResponse(
               request=request, 
               name="signup.html", 
               status_code=status.HTTP_200_OK)
     
     async def process_signup(self, request:Request, response : Response, db: Prisma = Depends(get_prisma),
                        member_nick: str=Form(...), member_phone: str=Form(...),
                        member_password: str=Form(...),
                        image: UploadFile = File(...)
                        )-> Response:
          try:
               LOGGER.info("process_signup", tag="POST")
          
               input_data={
                     "member_nick": member_nick, "member_phone":member_phone,
                    "member_password": member_password, "member_type":MemberType.RESTAURANT
                     }
               print("input_data", input_data)
               print("image", image)
          
               member_service=MemberService(db)
               result = await member_service.process_signup(input_data, image) #CALL
               
               #build session authorization
               encoded_result = jsonable_encoder(result)
               request.session["restaurant"]=encoded_result
               response.status_code=status.HTTP_303_SEE_OTHER
               response.headers["Location"]= "/admin"

          except Exception as err:
               message=str(err)
               return HTMLResponse(
                    content=f"""<script>alert("{message}");
                    window.location.replace('/admin/signup');</script>"""
               )



          

     def get_login(self, request:Request, response : Response):
          LOGGER.info("get_login", tag="GET")
          return self.templates.TemplateResponse(
               request=request, 
               name="login.html", 
               status_code=status.HTTP_200_OK)

     async def process_login(
          self, request:Request, response : Response, db: Prisma = Depends(get_prisma),
          member_nick : str=Form(...), member_password : str=Form(...),
                     )-> Response:
                    
                    try:
                         LOGGER.info("process_login", tag="POST")
                         
                         input_data=(member_nick, member_password)
                         print("input-data", input_data)
                         
                         member_service=MemberService(db)
                         result = await member_service.process_login(input_data)
                         
                         
                         encoded_result = jsonable_encoder(result)
                         request.session["restaurant"]=encoded_result
                         response.status_code=status.HTTP_303_SEE_OTHER
                         response.headers["Location"]= "/admin"

                    except Exception as err:
                         
                         message=str(err)
                         return HTMLResponse(
                    content=f"""<script>alert("{message}");
                    window.location.replace('/admin/login');</script>"""
               )
          
     async def logout(self, request: Request, response : Response)-> Response:
           LOGGER.info("logout", tag="GET")

           request.session.clear()

           response.status_code=status.HTTP_303_SEE_OTHER
           response.headers["Location"]="/admin"
           return response

     async def check_auth_session(
               self, request: Request, response : Response
      ) -> Response:
           LOGGER.info("check_auth_session", tag="GET")

           restaurant=request.session.get("restaurant")
           return HTMLResponse(f"""<script>alert('{restaurant["member_nick"]}')</script>""")

     @verify_authorization            
     async def get_users(
               self, request : Request, response : Response, db: Prisma = Depends(get_prisma)
                         )-> Response:
          LOGGER.info("get_users", tag="GET")
          
          restaurant = request.session.get("restaurant")
          member_service=MemberService(db)
          users = await member_service.get_users()
          print("users", users)

          return self.templates.TemplateResponse(
               request=request, 
               name="users.html",
                 context={"users": users, "restaurant": restaurant}, 
                 status_code=status.HTTP_200_OK 
               )
     
     @verify_authorization
     async def update_chosen_user(
               self, request : Request, response : Response,
               payload: UpdateChosenUserDto,
               db: Prisma = Depends(get_prisma),
                )-> dict:
                   LOGGER.info("update_chosen_user", tag="POST")
                   input_data=payload.model_dump(exclude_unset=True, exclude_none=True)
                   print("input_data", input_data)

                   member_service=MemberService(db)
                   result= await member_service.update_chosen_user(input_data)
                   
                   response.status_code=status.HTTP_200_OK
                   return {"status": "success", "result": result}