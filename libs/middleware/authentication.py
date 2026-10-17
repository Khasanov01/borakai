from functools import wraps
from fastapi import Request, Response, status, HTTPException
from fastapi.responses import  HTMLResponse
from prisma.enums import MemberType
from app.services.auth_service import AuthService
from libs.utils import LOGGER, DETAIL


auth_service= AuthService()

# AUTHENTICATION
def verify_authentication(method):
    @wraps(method)
    async def wrapper(self, request: Request, response: Response= None, **kwargs):
        try:
            LOGGER.info("===== VERIFY AUTHENTICATION=====")
            access_token=None
            if request and hasattr(request, 'cookies'):
               access_token=request.cookies.get("accessJWT")
            print("verify authentication request: ", access_token)

            member = await auth_service.check_auth(access_token)
            request.state.member=member if member else None
        
            return await method(self, request=request, response=response, **kwargs)
        except Exception as err:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail=DETAIL.NOT_AUTHENTICATED
            )
    return wrapper 