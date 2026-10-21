from prisma import Prisma

# view Service Model
class ViewService:
    def __init__(self, db: Prisma):
        self.prisma= db

    async def check_view_existence(self, input_data)-> bool:
        response= await self.prisma.view.find_first(
            where={
                "member_id": input_data["member_id"],
                "view_ref_id": input_data["view_ref_id"]
            }
        )
        exist=bool(response)
        print("check_view_existence:", exist)

        return exist
    
    async def insert_member_view(self, input_data)->dict:
        response= await self.prisma.view.create(
            data=input_data
        )
        new_view=dict(response)
        print("new_view:", new_view)
        
        return new_view