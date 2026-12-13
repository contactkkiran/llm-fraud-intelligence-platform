
import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# --------------------------------------------------
# STEP 1: Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# STEP 2: Read PostgreSQL configuration
# --------------------------------------------------

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "grade_fraud_db")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


# --------------------------------------------------
# STEP 3: Validate database credentials
# --------------------------------------------------

if not DB_USER or not DB_PASSWORD:
    raise RuntimeError(
        "Database credentials are missing in .env"
    )


# --------------------------------------------------
# STEP 4: Create database connection URL
# --------------------------------------------------

  DATABASE_URL = (
      f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}"
      f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
  )


# --------------------------------------------------
# STEP 5: Create SQLAlchemy Engine
# --------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10
)


# --------------------------------------------------
# STEP 6: Create database session factory
# --------------------------------------------------

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False
)


# --------------------------------------------------
# STEP 7: Create declarative base
# --------------------------------------------------

Base = declarative_base()


# --------------------------------------------------
# STEP 8: Database dependency for FastAPI
# --------------------------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()
