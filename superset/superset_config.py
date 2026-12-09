import os
from urllib.parse import quote

SECRET_KEY = os.environ["SUPERSET_SECRET_KEY"]

postgres_password = quote(os.environ["POSTGRES_PASSWORD"], safe="")
SQLALCHEMY_DATABASE_URI = (
    f"postgresql+psycopg2://superset:{postgres_password}"
    "@postgres:5432/superset"
)

DATA_CACHE_CONFIG = {
    "CACHE_TYPE": "RedisCache",
    "CACHE_REDIS_URL": "redis://redis:6379/0",
    "CACHE_DEFAULT_TIMEOUT": 10,
    "CACHE_KEY_PREFIX": "taxi_chart_",
}
