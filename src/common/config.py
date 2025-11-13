import os
from functools import lru_cache

class Settings:
    GEMINI_API_KEY: str
    MODEL_NAME: str = "gemini-pro"
    DATA_PATH: str = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "students.csv")
    USE_LLM: bool = True
    LLM_TIMEOUT_SECONDS: int = 6

    def __init__(self) -> None:
        self.GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "YOUR_GEMINI_KEY")
        self.USE_LLM = os.getenv("USE_LLM", "true").strip().lower() in {"1", "true", "yes", "y"}
        try:
            self.LLM_TIMEOUT_SECONDS = int(os.getenv("LLM_TIMEOUT_SECONDS", "6"))
        except Exception:
            self.LLM_TIMEOUT_SECONDS = 6

@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
