from enum import StrEnum
from prisma import errors as prisma_errors
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

class DETAIL(StrEnum):
    SOMETHING_WENT_WRONG = "Something went wrong!"
    BAD_REQUEST = "Bad Request!"
    NO_DATA_FOUND = "No data is found!"
    CREATE_FAILED = "Create is failed!"
    UPDATE_FAILED = "Update is failed!"
    FILE_NOT_PROVIDED = "Image(s) not provided!"

    RESTAURANT_EXIST = "Restaurant is already created!"
    TOKEN_CREATION_FAILED = "Token creation error!"
    NO_MEMBER_NICK = "No member with that member nick!"
    BLOCKED_USER = "You have been blocked, contact the restaurant!"
    WRONG_PASSWORD = "Wrong password, please try again!"
    NOT_AUTHENTICATED = "You are not authenticated, Please login first!"
    FORBIDDEN = "Unauthorized: You do not have permission!"


""" General Prisma Error Handling """

async def prisma_error_handler(request:Request, exc: prisma_errors.PrismaError)->JSONResponse:
    print("prisma error", exc)
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT, 
        content={"detail": f"Prisma error:{str(exc)}"}
    )


def register_exception_handlers(app: FastAPI)->None:
    """ REGISTER PRISMA HANDLERS """
    app.add_exception_handler(prisma_errors.PrismaError, prisma_error_handler)