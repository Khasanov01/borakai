from pydantic import BaseModel, NonNegativeInt
from prisma.enums import MemberStatus

class UpdateChosenUserDto(BaseModel):
    id : str
    member_points: NonNegativeInt= None
    member_status : MemberStatus= None
