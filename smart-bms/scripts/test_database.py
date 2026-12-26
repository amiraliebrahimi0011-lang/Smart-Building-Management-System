from sqlalchemy import text

from database.connection import engine
try:

    with engine.connect() as connection:

        result = connection.execute(text("SELECT version();"))

        print(result.fetchone()[0])

        print("\nDatabase Connected Successfully.")

except Exception as e:

    print(e)