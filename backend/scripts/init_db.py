"""Initialize database tables and seed Mysuru heritage data."""
import os
import sys

# Ensure backend root is importable
BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from config import Config  # noqa: E402
from extensions import Base, get_session, init_db_engine, remove_session  # noqa: E402
import models  # noqa: E402, F401
from seed_data import seed_database  # noqa: E402


def main():
    db_uri = Config.SQLALCHEMY_DATABASE_URI
    print(f"Initializing schema on configured database...")
    engine = init_db_engine(db_uri)
    Base.metadata.create_all(bind=engine)
    db = get_session()
    try:
        seed_database(db)
        print("Database tables verified and Mysuru seed data ready.")
    finally:
        remove_session()


if __name__ == "__main__":
    main()
