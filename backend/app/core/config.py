from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application configuration loaded from environment variables or a .env file.

    Each attribute here corresponds to a config value we care about.
    """

    # Backend server config
    backend_host: str = "127.0.0.1"
    backend_port: int = 8001

    # LLM / Gemini config
    gemini_api_key: str | None = None
    llm_provider: str = "gemini"

    # Storage paths
    vector_store_dir: str = "./data/vector_store"
    graph_store_dir: str = "./data/graph"

    # General app settings
    environment: str = "development"
    log_level: str = "info"

    class Config:
        # Tell Pydantic Settings to read from this .env file
        env_file = ".env"
        env_file_encoding = "utf-8"


# Create a single Settings instance that we can import elsewhere
settings = Settings()