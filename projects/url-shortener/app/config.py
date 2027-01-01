import os

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@localhost:5432/url_shortener",
)
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000").rstrip("/")
