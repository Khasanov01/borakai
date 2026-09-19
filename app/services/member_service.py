from libs.utils import DETAIL
from prisma import Prisma
#  MEMBER SERVICE MODULE

class MemberService:
     def __init__(self, db: Prisma):
          self.prisma=db
     
     async def process_signup(self)-> dict:
          pass

     async def get_users(self)-> list:
          users= await self.prisma.member.find_many(where={})
          return users