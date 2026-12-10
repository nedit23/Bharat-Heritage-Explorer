import os
import sys
import pytest

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app import create_app  # noqa: E402
from extensions import get_session, remove_session  # noqa: E402
from seed_data import seed_database  # noqa: E402


@pytest.fixture()
def client(tmp_path):
    db_file = tmp_path / "test_heritage.db"
    app = create_app(database_url=f"sqlite:///{db_file}")
    app.config["TESTING"] = True

    db = get_session()
    try:
        seed_database(db)
    finally:
        remove_session()

    with app.test_client() as test_client:
        yield test_client
