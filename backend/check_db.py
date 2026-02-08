import asyncio
from app.db import engine
from sqlmodel import select, text
import json

async def check_db():
    try:
        async with engine.connect() as conn:
            # Check tables
            result = await conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
            tables = [row[0] for row in result]
            print(f"Tables: {tables}")
            
            if 'tasks' in tables:
                # Check columns for tasks
                result = await conn.execute(text("SELECT column_name, data_type FROM information_schema.columns WHERE table_name = 'tasks'"))
                columns = {row[0]: row[1] for row in result}
                print(f"Tasks columns: {json.dumps(columns, indent=2)}")
            else:
                print("Table 'tasks' does not exist!")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(check_db())
