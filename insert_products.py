import os
import pandas as pd
import psycopg2
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Read CSV file
df = pd.read_csv("products.csv")

# Connect to PostgreSQL
connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    sslmode="require",
    connect_timeout=10
)

try:
    cursor = connection.cursor()

    # Insert products into database
    for _, row in df.iterrows():

        cursor.execute(
    """
    INSERT INTO products
    (product_name, price, currency, website)
    VALUES (%s, %s, %s, %s)
    ON CONFLICT (product_name, website)
    DO UPDATE SET
        price = EXCLUDED.price,
        currency = EXCLUDED.currency
    """,
    (
        row["Product Name"],
        float(row["Price"]),
        row["Currency"],
        row["Website"]
    )
)

    # Save changes
    connection.commit()

    print(f"Successfully inserted {len(df)} products!")

except Exception:
    connection.rollback()
    raise

finally:
    cursor.close()
    connection.close()