from sqlalchemy import text

from app.db.engine import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))
        print(result.scalar())

    print("\n✅ Database connection successful!")

except Exception as e:
    print(f"\n❌ Database connection failed:\n{e}")