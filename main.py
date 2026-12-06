import os
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from motor.motor_asyncio import AsyncIOMotorClient

# init app
PORT = int(os.getenv("PORT", 4000))

# connect db
DB_USER = "root"
DB_PASSWORD = "example"
DB_PORT = 27017
DB_HOST = "mongo"  # اسم الخدمة في docker compose

URI = f"mongodb://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}"


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.client = AsyncIOMotorClient(URI)
    await app.state.client.admin.command("ping")
    print("connected to mongo")
    yield
    app.state.client.close()


app = FastAPI(lifespan=lifespan)


@app.get("/", response_class=HTMLResponse)
def home():
    return "<h1> Hello Tresmerge!</h1>"
