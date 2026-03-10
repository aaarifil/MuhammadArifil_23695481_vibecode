from sqlmodel import create_engine, SQLModel, Session

DATABASE_URL = "sqlite:///part2_backend.db"
engine = create_engine(DATABASE_URL, echo=False)


def init_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    return Session(engine)
