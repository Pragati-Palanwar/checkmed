import os
from pathlib import Path

# Optional: if you later install python-dotenv, you can uncomment these lines
from dotenv import load_dotenv
load_dotenv(Path(".") / ".env")

class Settings:
    API_TOKEN: str = os.getenv("API_TOKEN", "super-secret-token")
    EMBEDDING_DIM: int = int(os.getenv("EMBEDDING_DIM", "512"))

settings = Settings()
