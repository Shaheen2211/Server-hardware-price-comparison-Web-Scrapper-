import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

try:
    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require",
        connect_timeout=10
    )

    cursor = connection.cursor()

    cursor.execute("SELECT current_database();")

    print("Connected to PostgreSQL successfully!")
    print("Database:", cursor.fetchone()[0])

    cursor.close()
    connection.close()

except psycopg2.Error as error:
    print("Database connection failed.")
    print("Error:", error)