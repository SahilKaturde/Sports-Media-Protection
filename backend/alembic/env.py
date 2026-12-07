
from logging.config import fileConfig

from alembic import context

from app.db.base import Base
from app.db.database import engine

# Import models so SQLAlchemy registers their tables.
import app.models


# Access Alembic configuration.
config = context.config


# Configure logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# Give Alembic access to our SQLAlchemy metadata.
target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """
    Generate SQL without opening a database connection.
    """

    context.configure(
        url=engine.url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        compare_type=True,
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """
    Run migrations using an actual database connection.
    """

    with engine.connect() as connection:

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,
        )

        with context.begin_transaction():
            context.run_migrations()


# Choose the appropriate migration mode.
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
