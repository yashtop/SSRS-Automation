from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import settings
import logging

# It's good practice to check for essential configuration at startup.
if not settings.DATABASE_URL:
    logging.error("DATABASE_URL is not set. The application cannot connect to the audit database.")
    # In a real application, you might want to exit or handle this more gracefully.
    # For now, we'll let it proceed and fail later if a DB connection is attempted.

# The engine is the starting point for any SQLAlchemy application.
# The pool_pre_ping argument helps with connection stability.
engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True)

# SessionLocal is a factory for creating new Session objects.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is a class that our ORM models will inherit from.
Base = declarative_base()

def get_db_session():
    """
    A generator function that provides a transactional scope around a series of operations.
    This is a dependency that can be used by agents to get a DB session.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
