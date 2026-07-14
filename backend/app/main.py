from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.ingest import router as ingest_router
from app.core.config import settings

app = FastAPI(
    title="Repo RAG Chat Backend",
    description="Backend API for chatting with local GitHub repos using RAG + Graphify",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup():
    print(f"Environment: {settings.environment}")
    print(f"LLM provider: {settings.llm_provider}")
    print(f"Vector store dir: {settings.vector_store_dir}")
    print(f"Graph store dir: {settings.graph_store_dir}")


# Include routers
app.include_router(health_router)
app.include_router(ingest_router)


@app.get("/", summary="Root")
def read_root():
    return {
        "message": "Backend is running",
        "environment": settings.environment,
        "llm_provider": settings.llm_provider,
    }