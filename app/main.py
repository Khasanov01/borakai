from dotenv import load_dotenv
from fastapi import FastAPI
from prisma import Prisma
from contextlib import asynccontextmanager
import os
import logging 


load_dotenv()
PROJECT_NAME=os.getenv("PROJECT_NAME")
print(f"***{PROJECT_NAME} BACKEND STARTS ***")
logger=logging.getLogger("uvicorn")
logger.info(os.getcwd())


#=================================================#
#              DATABASE CONNECTION                #
#=================================================#
db=Prisma()

@asynccontextmanager
async def lifespan(app : FastAPI):
    #startup
    await db.connect()
    logger.info("Databse connected successfully!")

    yield

    #shutdown
    await db.disconnect()
    logger.warning("Database disconnected successfully!")

#=================================================#
#                BACKEND SERVER                   #
#=================================================#


app=FastAPI(title="Borakai FastAPI", lifespan=lifespan)

@app.get("/")
async def getHello():
    return "say hello"


@app.get("/practice")
async def getPractice():
    response = await db.practice.find_many(
        where={}
    )
    return response