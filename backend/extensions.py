from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, scoped_session, sessionmaker

Base = declarative_base()

_engine = None
_SessionFactory = None


def init_db_engine(database_url: str):
    """Initialize SQLAlchemy engine and scoped session factory."""
    global _engine, _SessionFactory
    connect_args = {}
    engine_kwargs = {"pool_pre_ping": True}

    if database_url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
        engine_kwargs = {}

    _engine = create_engine(database_url, connect_args=connect_args, **engine_kwargs)
    _SessionFactory = scoped_session(
        sessionmaker(autocommit=False, autoflush=False, bind=_engine)
    )
    return _engine


def get_engine():
    return _engine


def get_session():
    if _SessionFactory is None:
        raise RuntimeError("Database engine is not initialized.")
    return _SessionFactory()


def remove_session():
    if _SessionFactory is not None:
        _SessionFactory.remove()
