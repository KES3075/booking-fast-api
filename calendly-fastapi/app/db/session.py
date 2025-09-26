from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Initialize engines to None
async_engine = None
sync_engine = None

try:
    # Async engine for async operations
    async_engine = create_async_engine(
        settings.database_url,
        echo=settings.debug,
        pool_pre_ping=True,
        pool_recycle=300
    )

    # Sync engine for migrations and synchronous operations
    sync_engine = create_engine(
        settings.database_url_sync,
        echo=settings.debug,
        pool_pre_ping=True,
        pool_recycle=300
    )
except Exception as e:
    logger.warning(f"Database connection not available: {e}")
    # Create mock engines for development without database
    logger.info("Running without database connection")

# Async session maker
AsyncSessionLocal = None
if async_engine:
    AsyncSessionLocal = async_sessionmaker(
        bind=async_engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

# Sync session maker for migrations
SessionLocal = None
if sync_engine:
    SessionLocal = sessionmaker(
        autocommit=False,
        autoflush=False,
        bind=sync_engine
    )


async def get_async_db() -> AsyncSession:
    """Dependency for getting async database session"""
    if not AsyncSessionLocal:
        logger.warning("Database not available, returning None")
        yield None
        return
        
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception as e:
            logger.error(f"Database session error: {e}")
            await session.rollback()
            raise
        finally:
            await session.close()


def get_sync_db():
    """Dependency for getting sync database session"""
    if not SessionLocal:
        logger.warning("Database not available, returning None")
        yield None
        return
        
    db = SessionLocal()
    try:
        yield db
    except Exception as e:
        logger.error(f"Database session error: {e}")
        db.rollback()
        raise
    finally:
        db.close()
