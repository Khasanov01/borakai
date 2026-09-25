from functools import wraps
from fastapi.responses import  HTMLResponse
from prisma.enums import MemberType
from libs.utils import LOGGER, DETAIL


# Authorization Middleware Decorator
def verify_authorization(method):
    @wraps(method)
    async def wrapper(self, request, **kwargs):
        LOGGER.info("===== VERIFY AUTHORIZATION=====")

        print("sessionAuth", request.session)
        member = request.session.get("sessionAuth")
        if member and member.get("member_type") == MemberType.RESTAURANT:
            print(f"[AUTH] Restaurant {member.get('member_nick')}")
            return await method(self, request, **kwargs)
        # not  authorized, return to login
        return HTMLResponse(
            f"""<script>alert("{DETAIL.FORBIDDEN}");
            window.location.replace('/admin/login'); </script>"""
        )
    
    return wrapper 