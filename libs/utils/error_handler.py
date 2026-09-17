from enum import StrEnum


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
