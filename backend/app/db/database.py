from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from app.core.config import get_settings

settings = get_settings()

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=settings.db_user,
    password=settings.db_password,
    host=settings.db_host,
    port=settings.db_port,
    database=settings.db_name
)

engine = create_engine(
    database_url,
    pool_pre_ping=True
)