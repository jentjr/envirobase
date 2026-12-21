import pytest
from sqlalchemy.orm import Session

from envirobase.db.base import Base
from envirobase.db.session import create_database_engine, create_session_factory


@pytest.fixture
def session() -> Session:
    engine = create_database_engine("sqlite+pysqlite:///:memory:")

    engine = engine.execution_options(schema_translate_map={"core": None})

    Base.metadata.create_all(engine)

    session_factory = create_session_factory(engine)

    with session_factory() as db_session:
        yield db_session

    Base.metadata.drop_all(engine)
    engine.dispose()
