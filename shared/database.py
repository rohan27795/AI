"""Shared database utilities."""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


def get_engine():
    # Use environment variable
    db_url = "postgresql://admin:adminpassword@localhost:5432/ai_platform"
    return create_engine(db_url)


def get_session():
    engine = get_engine()
    Session = sessionmaker(bind=engine)
    return Session()