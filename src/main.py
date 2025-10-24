# src/main.py
import uvicorn
from fastapi import FastAPI
from .database import connect_to_mongo, close_mongo_connection
from .routes import router as api_router

app = FastAPI(title="Movie Streaming Backend")

app.include_router(api_router, prefix="")

@app.on_event("startup")
async def startup_event():
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_event():
    await close_mongo_connection()

if __name__ == "__main__":
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)
