"""
Basic Connection to DB

RUNS:
python ch5/01_basic_connection.py

RETURNS:
PostgreSQL 18.1 on x86_64-windows, compiled by msvc-19.44.35221, 64-bit
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgres://user:pass@localhost:5432/db_name"
)

engine = create_engine(DATABASE_URL)

with engine.connect() as conn:
    result = conn.execute(text("SELECT version()"))
    print(result.scalar())