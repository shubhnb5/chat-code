from pydantic import BaseModel, Field


class IngestRepoRequest(BaseModel):
    """
    Request body for ingesting a local repository.
    """
    repo_path: str = Field(
        ...,
        description="Absolute or relative path to the local repository folder",
        example="/home/smartiam/projects/my-repo",
    )


class IngestRepoResponse(BaseModel):
    """
    Response body after ingesting a repository.
    """
    repo_id: str = Field(
        ...,
        description="Unique identifier for the ingested repository",
        example="c1cbb5a7-4d1b-4b93-9f46-9b13b9f584c2",
    )
    repo_path: str = Field(
        ...,
        description="Resolved path to the repository folder",
        example="/home/smartiam/projects/my-repo",
    )