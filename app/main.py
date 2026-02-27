from fastapi import FastAPI
from sqlmodel import SQLModel
from app.db.session import engine

app = FastAPI(title="Realtime Collaborative Notebook - Starter")


@app.on_event("startup")
async def on_startup():
    # create tables (temporary; replace with migrations later)
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


@app.get("/health")
async def health():
    return {"status": "ok"}