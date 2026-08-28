from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
# from config import settings  # commented out: was used to load from .env via pydantic-settings
import os

# SQLALCHEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}"
# ^ commented out: settings-based URL replaced by os.getenv below for Render compatibility

# MODIFY: On Render, set DATABASE_URL in the environment variables dashboard.
# Render provides a 'postgres://' URL (not 'postgresql://'), so we replace it below.
# The fallback 'postgresql://postgres:wonder123@localhost:5432/fastapi' is for local dev only.
raw_db_url = os.getenv('DATABASE_URL', 'postgresql://postgres:wonder123@localhost:5432/fastapi')
SQLALCHEMY_DATABASE_URL = raw_db_url.replace('postgres://', 'postgresql://', 1)

engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()




def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()