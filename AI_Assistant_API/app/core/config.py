import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    ENVIRONMENT : str = os.getenv("ENVIRONMENT", "development")

settings = Settings()