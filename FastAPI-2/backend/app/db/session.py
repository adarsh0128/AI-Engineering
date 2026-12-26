from sqlalchemy.ext.asyncio import create_async_engine ,async_sessionmaker
from app.core.config import settings

# Create the SQLAlchemy engine using the database URL from the settings. This engine will be used to manage connections to the database in an asynchronous manner.
engine = create_async_engine(settings.database_url)

# Create an asynchronous session maker that will be used to create new sessions for interacting with the database. The sessions will not expire on commit, allowing for continued use of the session after a transaction is committed.
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    """
    Dependency function that provides a database session for use in FastAPI routes.
    It creates a new session, yields it for use, and ensures that the session is closed after use.
    """
    async with SessionLocal() as session:
        yield session