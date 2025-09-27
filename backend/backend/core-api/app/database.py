# QRTracker Enhanced Railway System - Database Configuration
# Smart India Hackathon 2025

import asyncio
import logging
from typing import Optional, AsyncGenerator, Dict, Any
from contextlib import asynccontextmanager

import asyncpg
import motor.motor_asyncio
import redis.asyncio as redis
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from sqlalchemy import MetaData

from app.config import settings

logger = logging.getLogger(__name__)

# SQLAlchemy setup
Base = declarative_base()
metadata = MetaData()

# Database engines and connections
postgres_engine = None
mongodb_client = None
redis_client = None
async_session = None

class DatabaseManager:
    """Centralized database management for all database connections"""

    def __init__(self):
        self.postgres_engine = None
        self.mongodb_client = None
        self.redis_client = None
        self.async_session = None

    async def init_postgresql(self) -> None:
        """Initialize PostgreSQL connection"""
        try:
            self.postgres_engine = create_async_engine(
                settings.postgres_url.replace("postgresql://", "postgresql+asyncpg://"),
                echo=settings.DEBUG,
                pool_size=settings.DATABASE_POOL_SIZE,
                max_overflow=settings.DATABASE_POOL_SIZE * 2,
                pool_pre_ping=True,
                pool_recycle=3600,
            )

            self.async_session = async_sessionmaker(
                self.postgres_engine,
                class_=AsyncSession,
                expire_on_commit=False
            )

            # Test connection
            async with self.postgres_engine.begin() as conn:
                await conn.execute("SELECT 1")

            logger.info("✅ PostgreSQL connection initialized successfully")

        except Exception as e:
            logger.error(f"❌ Failed to initialize PostgreSQL: {e}")
            raise

    async def init_mongodb(self) -> None:
        """Initialize MongoDB connection"""
        try:
            self.mongodb_client = motor.motor_asyncio.AsyncIOMotorClient(
                settings.mongodb_url,
                maxPoolSize=settings.DATABASE_POOL_SIZE,
                minPoolSize=5,
                maxIdleTimeMS=30000,
                serverSelectionTimeoutMS=5000
            )

            # Test connection
            await self.mongodb_client.admin.command('ping')

            logger.info("✅ MongoDB connection initialized successfully")

        except Exception as e:
            logger.error(f"❌ Failed to initialize MongoDB: {e}")
            raise

    async def init_redis(self) -> None:
        """Initialize Redis connection"""
        try:
            self.redis_client = redis.from_url(
                settings.redis_url,
                max_connections=settings.DATABASE_POOL_SIZE,
                retry_on_timeout=True,
                health_check_interval=30
            )

            # Test connection
            await self.redis_client.ping()

            logger.info("✅ Redis connection initialized successfully")

        except Exception as e:
            logger.error(f"❌ Failed to initialize Redis: {e}")
            raise

    async def close_connections(self) -> None:
        """Close all database connections"""
        try:
            if self.postgres_engine:
                await self.postgres_engine.dispose()
                logger.info("PostgreSQL connection closed")

            if self.mongodb_client:
                self.mongodb_client.close()
                logger.info("MongoDB connection closed")

            if self.redis_client:
                await self.redis_client.close()
                logger.info("Redis connection closed")

        except Exception as e:
            logger.error(f"Error closing database connections: {e}")

# Global database manager instance
db_manager = DatabaseManager()

async def init_db() -> None:
    """Initialize all database connections"""
    logger.info("🔄 Initializing database connections...")

    # Initialize all databases
    await db_manager.init_postgresql()
    await db_manager.init_mongodb()
    await db_manager.init_redis()

    # Set global variables for backward compatibility
    global postgres_engine, mongodb_client, redis_client, async_session
    postgres_engine = db_manager.postgres_engine
    mongodb_client = db_manager.mongodb_client
    redis_client = db_manager.redis_client
    async_session = db_manager.async_session

    logger.info("✅ All database connections initialized successfully")

async def close_db() -> None:
    """Close all database connections"""
    await db_manager.close_connections()

@asynccontextmanager
async def get_postgres_session() -> AsyncGenerator[AsyncSession, None]:
    """Get PostgreSQL session context manager"""
    if not async_session:
        raise RuntimeError("PostgreSQL not initialized")

    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
        finally:
            await session.close()

def get_mongodb_db(database_name: Optional[str] = None) -> motor.motor_asyncio.AsyncIOMotorDatabase:
    """Get MongoDB database instance"""
    if not mongodb_client:
        raise RuntimeError("MongoDB not initialized")

    db_name = database_name or settings.MONGODB_DB
    return mongodb_client[db_name]

def get_mongodb_collection(collection_name: str, database_name: Optional[str] = None):
    """Get MongoDB collection instance"""
    db = get_mongodb_db(database_name)
    return db[collection_name]

async def get_redis_client() -> redis.Redis:
    """Get Redis client instance"""
    if not redis_client:
        raise RuntimeError("Redis not initialized")
    return redis_client

# Dependency for FastAPI routes
async def get_db_connection() -> Dict[str, Any]:
    """Get all database connections for dependency injection"""
    return {
        "postgres_session": async_session,
        "mongodb": get_mongodb_db(),
        "redis": await get_redis_client()
    }

# Health check functions
async def check_postgres_health() -> Dict[str, Any]:
    """Check PostgreSQL health"""
    try:
        async with get_postgres_session() as session:
            result = await session.execute("SELECT 1 as health")
            await result.fetchone()
        return {"status": "healthy", "message": "PostgreSQL connection OK"}
    except Exception as e:
        return {"status": "unhealthy", "message": f"PostgreSQL error: {str(e)}"}

async def check_mongodb_health() -> Dict[str, Any]:
    """Check MongoDB health"""
    try:
        db = get_mongodb_db()
        await db.command("ping")
        return {"status": "healthy", "message": "MongoDB connection OK"}
    except Exception as e:
        return {"status": "unhealthy", "message": f"MongoDB error: {str(e)}"}

async def check_redis_health() -> Dict[str, Any]:
    """Check Redis health"""
    try:
        redis_conn = await get_redis_client()
        await redis_conn.ping()
        return {"status": "healthy", "message": "Redis connection OK"}
    except Exception as e:
        return {"status": "unhealthy", "message": f"Redis error: {str(e)}"}

async def check_all_databases_health() -> Dict[str, Any]:
    """Check health of all databases"""
    health_checks = await asyncio.gather(
        check_postgres_health(),
        check_mongodb_health(),
        check_redis_health(),
        return_exceptions=True
    )

    postgres_health, mongodb_health, redis_health = health_checks

    overall_status = "healthy"
    if any(check.get("status") == "unhealthy" for check in [postgres_health, mongodb_health, redis_health]):
        overall_status = "unhealthy"

    return {
        "status": overall_status,
        "databases": {
            "postgresql": postgres_health,
            "mongodb": mongodb_health,
            "redis": redis_health
        },
        "timestamp": asyncio.get_event_loop().time()
    }

# Cache utilities
class CacheManager:
    """Redis cache management utilities"""

    @staticmethod
    async def get(key: str) -> Optional[str]:
        """Get value from cache"""
        try:
            redis_conn = await get_redis_client()
            return await redis_conn.get(key)
        except Exception as e:
            logger.error(f"Cache get error: {e}")
            return None

    @staticmethod
    async def set(key: str, value: str, ttl: Optional[int] = None) -> bool:
        """Set value in cache"""
        try:
            redis_conn = await get_redis_client()
            ttl = ttl or settings.CACHE_TTL
            await redis_conn.setex(key, ttl, value)
            return True
        except Exception as e:
            logger.error(f"Cache set error: {e}")
            return False

    @staticmethod
    async def delete(key: str) -> bool:
        """Delete value from cache"""
        try:
            redis_conn = await get_redis_client()
            await redis_conn.delete(key)
            return True
        except Exception as e:
            logger.error(f"Cache delete error: {e}")
            return False

    @staticmethod
    async def exists(key: str) -> bool:
        """Check if key exists in cache"""
        try:
            redis_conn = await get_redis_client()
            return bool(await redis_conn.exists(key))
        except Exception as e:
            logger.error(f"Cache exists error: {e}")
            return False

# Create cache manager instance
cache = CacheManager()

# Database connection dependency for FastAPI
async def get_db() -> AsyncGenerator[Dict[str, Any], None]:
    """FastAPI dependency for database connections"""
    try:
        connections = await get_db_connection()
        yield connections
    except Exception as e:
        logger.error(f"Database dependency error: {e}")
        raise
