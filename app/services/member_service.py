


#  MEMBER SERVICE MODULE

class MemberService:
     def __init__(self):
          pass
     
     async def get_users(self)-> list:
          print("Prisma ORM > getting users data from database")
          users=[
               {"name":"Justin", "age":26},
               {"name":"David", "age":31},
          ]
          return users