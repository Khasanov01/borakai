from dotenv import load_dotenv
from fastapi import FastAPI
import os
import logging 

load_dotenv()
PROJECT_NAME=os.getenv("PROJECT_NAME")
print(f"***{PROJECT_NAME} BACKEND STARTS ***")
logger=logging.getLogger("uvicorn")
logger.warning(os.getcwd())


#=================================================#
#              DATABASE CONNECTION                #
#=================================================#



#=================================================#
#                BACKEND SERVER                   #
#=================================================#

app=FastAPI(title="Borakai FastAPI")

@app.get("/")
async def getHello():
    return "say hello"