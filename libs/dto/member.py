from pydantic import BaseModel, Field, NonNegativeInt
from typing import Annotated
from prisma.enums import MemberStatus, MemberType
from libs.config import ALLOWED_PHONE_FORMAT
from datetime import datetime

class SignupInputDto(BaseModel):
    member_nick: Annotated[str, Field(min_length=3, max_length=20)]
    member_phone: Annotated[str, Field(pattern=ALLOWED_PHONE_FORMAT)]
    member_password: Annotated[str, Field(min_length=5, max_length=20)]

class LoginInputDto(BaseModel):
    member_nick: Annotated[str, Field(min_length=3, max_length=20)]
    member_password: Annotated[str, Field(min_length=5, max_length=20)]


class UpdateChosenUserDto(BaseModel):
    id : str
    member_points: NonNegativeInt= None
    member_status : MemberStatus= None

# eliminate member_password

class MemberDto(BaseModel):
    id:str
    member_type: MemberType
    member_status: MemberStatus
    member_nick:str
    member_phone:str
    member_points:int
    member_image: str | None=None
    member_address: str | None=None
    member_desc: str | None=None
    created_at: datetime
    updated_at: datetime
    access_token: str | None=None