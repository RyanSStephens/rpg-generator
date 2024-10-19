from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI

from rpg_generator.api.routes.campaigns import router as campaigns_router
from rpg_generator.api.routes.generate import router as generate_router
from rpg_generator.db.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    await init_db()
    yield


app = FastAPI(
    title="RPG Generator",
    description="LLM-powered tabletop RPG content generator",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(campaigns_router, prefix="/api/v1")
app.include_router(generate_router, prefix="/api/v1")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok"}
