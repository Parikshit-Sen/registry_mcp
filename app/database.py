from databases import Database
import sqlalchemy
from dotenv import load_dotenv
import os

load_dotenv()

user = os.getenv("user")
password = os.getenv("password")
host = os.getenv("host")
port = os.getenv("port")
print(user)

# Async URL used by the `databases` package (asyncpg)
# DATABASE_URL = f"postgresql+asyncpg://{user}:{password}@{host}:{port}/postgres"

# # Create a Database object using the asyncpg driver (for async queries)
# database = Database(DATABASE_URL)

# # SQLAlchemy metadata (shared)
# metadata = sqlalchemy.MetaData()

# IMPORTANT: use a sync DBAPI driver for SQLAlchemy's synchronous engine.
# The asyncpg driver is for async use only and will raise the
# "greenlet_spawn has not been called" error if used with sync create_engine.
# Use psycopg2 (sync) URL for the sync engine.
SYNC_DATABASE_URL = f"postgresql+psycopg2://{user}:{password}@{host}:{port}/postgres"

# SQLAlchemy engine (For sync query generation / DDL)
engine = sqlalchemy.create_engine(SYNC_DATABASE_URL)
