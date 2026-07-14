from fastapi import APIRouter

# Create a router instance for health-related endpoints
router = APIRouter(
    prefix="/health",       # All routes here will start with /health
    tags=["health"],        # Tag for documentation (Swagger UI)
)

@router.get("/", summary="Health check")
def health_check():
    """
    Simple health check endpoint.
    Returns a status message so we can verify that the API is running.
    """
    return {"status": "ok"}