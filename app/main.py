from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.checkpoints import router as checkpoints_router
from app.api.routes.health import router as health_router
from app.api.routes.hitl import router as hitl_router
from app.api.routes.results import router as results_router
from app.api.routes.subagents import router as subagents_router
from app.api.routes.tasks import router as tasks_router

app = FastAPI(title="Local AI Personal Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health_router, tags=["health"])
app.include_router(tasks_router, prefix="/tasks", tags=["tasks"])
app.include_router(subagents_router, prefix="/subagents", tags=["subagents"])
app.include_router(hitl_router, prefix="/hitl", tags=["hitl"])
app.include_router(results_router, prefix="/results", tags=["results"])
app.include_router(checkpoints_router, prefix="/checkpoints", tags=["checkpoints"])
