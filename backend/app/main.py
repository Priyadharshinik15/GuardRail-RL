
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.database.database import Base, engine

# Import all models so SQLAlchemy registers them before create_all
from app.database import models  # noqa: F401

from app.api.routes import (
    health,
    agents,
    dashboard,
    guard,
    tools,
    rl,
    trajectory_rl,
)
from app.api.routes import trajectories
from app.api.routes import approvals
from app.api.routes import analytics


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables automatically on startup
    Base.metadata.create_all(bind=engine)
    print("GuardRail-RL database initialized")
    yield
    print("GuardRail-RL backend shutting down")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "Trajectory-Aware Constrained RL "
        "Security Framework for AI Agents"
    ),
    lifespan=lifespan,
)


# Allow React frontend to access backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL,
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:8080",
        "http://localhost:8081",
        "http://localhost:8082",
        "http://localhost:3000",
        "http://127.0.0.1:8080",
        "http://127.0.0.1:8081",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Register API routes
app.include_router(health.router, prefix="/api")
app.include_router(agents.router, prefix="/api")
app.include_router(dashboard.router, prefix="/api")
app.include_router(trajectories.router, prefix="/api")
app.include_router(approvals.router, prefix="/api")
app.include_router(analytics.router, prefix="/api")
app.include_router(guard.router, prefix="/api")
app.include_router(tools.router, prefix="/api")
app.include_router(rl.router, prefix="/api")
app.include_router(trajectory_rl.router, prefix="/api")


@app.get("/")
def root():
    return {
        "application": "GuardRail-RL",
        "version": settings.APP_VERSION,
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health")
def health_root():
    """Root-level health check (no /api prefix) for quick reachability tests."""
    return {"status": "ok", "service": "GuardRail-RL"}
