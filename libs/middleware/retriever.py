from functools import wraps
from fastapi import Request, Response
from app.services.auth_service import AuthService
from libs.utils import LOGGER


auth_service= AuthService()

# RETRIEVER
def retriever(method):
    @wraps(method)
    async def wrapper(self, request: Request, response: Response= None, **kwargs):
        try:
            LOGGER.info("===== VERIFY RETRIEVER =====")
            access_token=None
            if request and hasattr(request, 'cookies'):
               access_token=request.cookies.get("accessJWT")
               print("access_token:", access_token)
            request.state.member=None
            if access_token:
                member = await auth_service.check_auth(access_token)
                request.state.member=member 
         
        except Exception as err:
            request.state.member=None

        return await method(self, request=request, response=response, **kwargs)
    return wrapper 