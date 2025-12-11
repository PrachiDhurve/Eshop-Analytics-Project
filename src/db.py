# src/db.py
from sqlalchemy import create_engine
import os
from dotenv import load_dotenv

load_dotenv()  # looks for .env in project root

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASS = os.getenv("DB_PASS", "")    # empty if no password
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "eshop")

# If password empty, build URI accordingly
if DB_PASS:
    DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
else:
    DATABASE_URL = f"postgresql+psycopg2://{DB_USER}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=False, future=True)

def read_sql(query):
    import pandas as pd
    with engine.connect() as conn:
        return pd.read_sql(query, conn)
