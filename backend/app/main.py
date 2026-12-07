"""FastAPI Entrypoint for NEXUS AD MANAGER."""

from __future__ import annotations

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import CORS_ORIGINS
from app.db.database import Base, SessionLocal, engine
from app.routers import (
    auth,
    computers,
    dashboard,
    departments,
    groups,
    logs,
    network,
    security,
    settings,
    users,
)
from app.services.directory_service import get_or_create_ad_config


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        get_or_create_ad_config(db)
    finally:
        db.close()
    yield


app = FastAPI(
    title="NEXUS AD MANAGER API",
    description="Enterprise Active Directory & Centralized Network Management Backend",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(dashboard.router)
app.include_router(users.router)
app.include_router(departments.router)
app.include_router(groups.router)
app.include_router(computers.router)
app.include_router(security.router)
app.include_router(network.router)
app.include_router(logs.router)
app.include_router(settings.router)


@app.get("/api/health")
def api_health():
    return {"status": "ok", "service": "NEXUS AD MANAGER"}
