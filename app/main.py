from dotenv import load_dotenv
from fastapi import FastAPI, Response, status
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.sessions import SessionMiddleware
from contextlib import asynccontextmanager
from app.prisma.client import db
from app.router_admin import router_admin
from app.router import router
import os
import logging

from libs.config import AUTH_TIMER
from libs.utils.error_handler import register_exception_handlers


load_dotenv()
PROJECT_NAME = os.getenv("PROJECT_NAME")
print(f"***{PROJECT_NAME} BACKEND STARTS ***")
logger = logging.getLogger("uvicorn")
logger.info(os.getcwd())


# =================================================#
#              DATABASE CONNECTION                #
# =================================================#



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
os.makedirs("media/products", exist_ok=True)
os.makedirs("media/members", exist_ok=True)
app = FastAPI(title="Borakai FastAPI", lifespan=lifespan)
app.mount("/static", StaticFiles(directory="static"), name="static")
app.mount("/media", StaticFiles(directory="media"), name="media")

# (2) MIDDLEWARE
IS_PRODUCTION = os.getenv("ENVIRONMENT", "development").lower() == "production"

allowed_origins = [
    "http://localhost:5173",
    "http://localhost:3000",
    "https://localhost:3000",
]
frontend_url = os.getenv("FRONTEND_URL", "").strip()
if frontend_url:
    for origin in frontend_url.split(","):
        cleaned = origin.strip().rstrip("/")
        if cleaned and cleaned not in allowed_origins:
            allowed_origins.append(cleaned)

app.add_middleware(
    SessionMiddleware,
    secret_key=os.environ.get("SESSION_SECRET", "fallback-secret-key"),
    max_age=AUTH_TIMER * 3600,
    session_cookie="sessionAuth",
    same_site="none" if IS_PRODUCTION else "lax",
    https_only=IS_PRODUCTION,
)
app.add_middleware(
     CORSMiddleware,
     allow_origins=allowed_origins,
     allow_credentials=True,
     allow_methods=["*"],
     allow_headers=["*"],
)
#PRISMA EXCEPTION HANDLER
register_exception_handlers(app)
# (3) ROUTER
app.include_router(router_admin)    #BSSR(JTE)
app.include_router(router)       #SPA(REACT)
# (4) HEALTHCHECK


@app.get("/", tags=["HEALTH CHECK"], summary=("checking server running"))
async def health_check() ->dict:
    return {"message":f"FastAPI {PROJECT_NAME} Backend  is running!"}

