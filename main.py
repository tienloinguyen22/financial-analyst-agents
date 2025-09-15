from dotenv import load_dotenv
from src.database.init_db import get_connection

async def main():
  load_dotenv()
  db = await get_connection()
  row = await db.fetchrow('SELECT 1')
  print(f"DB: {row}")
  print("Hello from financial-analyst-agents!")

if __name__ == "__main__":
  import asyncio
  asyncio.run(main())
