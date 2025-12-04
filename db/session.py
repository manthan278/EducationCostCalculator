from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

from core import app_settings

# Load environment variables
load_dotenv()

# Create database engine
engine = create_engine(app_settings.DATABASE_URL, pool_size=20, max_overflow=30, pool_timeout=30)

# Session maker
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



