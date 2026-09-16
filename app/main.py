from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.router_admin import router_admin
from app.router import router
from prisma import Prisma
from contextlib import asynccontextmanager
import os
import logging


load_dotenv()
PROJECT_NAME = os.getenv("PROJECT_NAME")
print(f"***{PROJECT_NAME} BACKEND STARTS ***")
logger = logging.getLogger("uvicorn")
logger.info(os.getcwd())


# =================================================#
#              DATABASE CONNECTION                #
# =================================================#
db = Prisma()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    await db.connect()
    logger.info("Databse connected successfully!")

    yield

    # shutdown
    await db.disconnect()
    logger.warning("Database disconnected successfully!")

# =================================================#
#                BACKEND SERVER                   #
# =================================================#

# (1) ENTRANCE
app = FastAPI(title="Borakai FastAPI", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")
# (2) MIDDLEWARE
app.add_middleware(
     CORSMiddleware,
     allow_origins=["*"],
     allow_credentials=True,
     allow_methods=["*"],
     allow_headers=["*"],
)
# (3) ROUTERS
app.include_router(router_admin)    #BSSR(JTE)
app.include_router(router)       #SPA(REACT)
# (4) HEALTHCHECK


@app.get("/", tags=["HEALTH CHECK"], summary=("checking server running"))
async def health_check() ->dict:
    return {"message":f"FastAPI {PROJECT_NAME} Backend  is running!"}


