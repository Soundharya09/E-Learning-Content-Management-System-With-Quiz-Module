import sys
import sqlalchemy
from dotenv import load_dotenv
import os

load_dotenv()
db_url = os.environ.get('DATABASE_URL')

# Parse db url without the database name to connect and create the database
engine_url = db_url.rsplit('/', 1)[0]
db_name = db_url.rsplit('/', 1)[1].split('?')[0]

try:
    engine = sqlalchemy.create_engine(engine_url)
    with engine.connect() as conn:
        conn.execute(sqlalchemy.text(f"CREATE DATABASE IF NOT EXISTS {db_name} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"))
    print(f"Database {db_name} created successfully.")
except Exception as e:
    print(f"Failed to create database: {e}")
    sys.exit(1)
