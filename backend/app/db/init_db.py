"""
Database migration and initialization scripts.
"""

from sqlalchemy import text
from ..db.database import engine, SessionLocal


def init_db():
    """Initialize the database - create all tables."""
    from ..models.models import Base
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


def reset_db():
    """Reset the database - drop all tables and recreate them."""
    from ..models.models import Base
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    print("Database reset successfully!")


if __name__ == "__main__":
    init_db()
