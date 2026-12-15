from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

Database_URL = "postgresql+psycopg2://pinkserver:2001@localhost:5432/student_manager"
engine = create_engine(Database_URL)
session = sessionmaker(bind=engine, autocommit=False, autoflush=False)
def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

class Base(DeclarativeBase):
    pass


