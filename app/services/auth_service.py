from dotenv import load_dotenv
from fastapi import HTTPException, status
from libs.utils import DETAIL
from libs.config import AUTH_TIMER
from datetime import datetime, timedelta, timezone
import jwt
import os

load_dotenv()

# Auth Service Model

class AuthService:
    def __init__(self):
        self.secret_token=os.environ.get("TOKEN_SECRET")
        pass
    # MEMBER > TOKEN
    async def create_token(self, payload)->str:
        try:
            
            current_time=datetime.now(timezone.utc)
            expiration= current_time + timedelta(hours=AUTH_TIMER)

            jwt_payload=dict(payload)
            jwt_payload["exp"]= expiration
            token = jwt.encode(jwt_payload, self.secret_token, algorithm="HS256")
            
            if isinstance(token, bytes):
                token = token.decode("utf-8")
            
            return token
        except Exception as err:
            message= str(err)
            print(f"token creation error{message}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, detail=DETAIL.TOKEN_CREATION_FAILED
            )

    # TOKEN > MEMBER    
    async def check_auth(self, token:str)->dict:
        result=jwt.decode(token, self.secret_token, algorithms=['HS256'])
        print(f"AUTH member_nick: {result['member_nick']}")
        return result