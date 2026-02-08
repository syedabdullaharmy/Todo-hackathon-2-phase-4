from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
import traceback
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .api import tasks, auth
from .api.routes import chat

from contextlib import asynccontextmanager
from .db import create_db_and_tables, get_async_session
from .api.deps import SessionDep
from fastapi import Depends
from .models import user, task, conversation, message # Import models to register them with SQLModel

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Only try to create tables on startup if not in a serverless function that handles it differently
    # or wrap in try/except to avoid blocking startup
    try:
        await create_db_and_tables()
    except Exception as e:
        print(f"Startup DB Error: {e}")
    yield

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan, redirect_slashes=False)

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"https?://(localhost|127\.0\.0\.1|0\.0\.0\.0|full-stack-phase-2.*\.vercel\.app)(:\d+)?",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def log_requests(request: Request, call_next):
    origin = request.headers.get("origin")
    method = request.method
    path = request.url.path
    print(f"Incoming Request: {method} {path} | Origin: {origin}")
    response = await call_next(request)
    return response

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # Log full traceback to server stdout for debugging
    traceback.print_exception(type(exc), exc, exc.__traceback__)
    return JSONResponse(
        status_code=500,
        content={"detail": f"Internal error: {str(exc)}"},
    )

app.include_router(auth.router, prefix="/api")
app.include_router(tasks.router, prefix="/api/tasks")
app.include_router(chat.router, prefix="/api")  # Chat router now includes /api prefix

@app.get("/api/ping")
async def ping():
    return {"message": "pong"}

@app.get("/health")
async def health_check(session: SessionDep):
    try:
        from sqlmodel import text
        await session.execute(text("SELECT 1"))
        return {"status": "ok", "project": settings.PROJECT_NAME, "db": "connected"}
    except Exception as e:
        return JSONResponse(
            status_code=503,
            content={"status": "error", "db": "disconnected", "detail": str(e)}
        )

@app.get("/api/health")
async def api_health_check(session: SessionDep):
    return await health_check(session)
