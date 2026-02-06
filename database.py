# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "postgresql+psycopg2://samc@localhost:5432/postgres"

engine = create_engine(
    DATABASE_URL,
    echo=True,  # 會把 SQL 印出來，學習階段很有用
)

SessionLocal = sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
)

Base = declarative_base()
