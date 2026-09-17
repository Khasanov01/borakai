from fastapi import HTTPException, status
from libs.utils import DETAIL
#  MEMBER SERVICE MODULE

class MemberService:
     def __init__(self):
          pass
     
     async def get_users(self)-> list:
          
          #imagine database fails
          users=None
          if not users:
               raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND, detail=DETAIL.NO_DATA_FOUND)
          return users