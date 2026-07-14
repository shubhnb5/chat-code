import os
import uuid
from fastapi import APIRouter, HTTPException
from app.models.ingest_models import IngestRepoRequest, IngestRepoResponse

router = APIRouter(
    prefix="/repos",
    tags=["repos"],
)


# Simple in-memory store for now: repo_id -> repo_path
# In production, you'd replace this with a database.
REPO_REGISTRY: dict[str, str] = {}


@router.post("/ingest", response_model=IngestRepoResponse, summary="Register a local repo")
def ingest_repo(payload: IngestRepoRequest) -> IngestRepoResponse:
    """
    Register a local repository by its folder path.

    For now, this only:
    - Validates that the path exists and is a directory.
    - Generates a repo_id.
    - Stores the mapping in an in-memory registry.
    """
    # Resolve path to absolute form
    repo_path = os.path.abspath(payload.repo_path)

    # Validate that the directory exists
    if not os.path.isdir(repo_path):
        raise HTTPException(
            status_code=400,
            detail=f"Repository path does not exist or is not a directory: {repo_path}",
        )

    # Generate a unique ID for this repo
    repo_id = str(uuid.uuid4())

    # Store mapping in the registry
    REPO_REGISTRY[repo_id] = repo_path

    # Return response model
    return IngestRepoResponse(repo_id=repo_id, repo_path=repo_path)