import os
import asyncpg
from pgvector.asyncpg import register_vector

_db = None

async def get_connection():
  global _db
  if not _db:
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
      raise ValueError("DATABASE_URL is not set")

    _db = await asyncpg.connect(database_url)
    await register_vector(_db)
  return _db
