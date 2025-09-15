import os
import asyncpg

_db = None

async def get_connection():
  global _db
  if not _db:
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
      raise ValueError("DATABASE_URL is not set")

    _db = await asyncpg.connect(database_url)
  return _db
