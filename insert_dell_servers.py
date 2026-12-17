import pandas as pd
import psycopg2
from dotenv import load_dotenv
import os

load_dotenv(override=True)

DATABASE_URL = os.getenv("DATABASE_URL")

df = pd.read_csv("dell_server_specs.csv")

conn = psycopg2.connect(DATABASE_URL)
cursor = conn.cursor()

query = """
INSERT INTO dell_servers (
    product_name,
    processor,
    memory,
    storage,
    form_factor,
    price,
    product_url,
    scraped_at
)
VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
ON CONFLICT (product_name)
DO UPDATE SET
    processor = EXCLUDED.processor,
    memory = EXCLUDED.memory,
    storage = EXCLUDED.storage,
    form_factor = EXCLUDED.form_factor,
    price = EXCLUDED.price,
    product_url = EXCLUDED.product_url,
    scraped_at = EXCLUDED.scraped_at;
"""

try:
    for _, row in df.iterrows():

        cursor.execute(query, (
            row["product_name"],
            row["processor"],
            row["memory"],
            row["storage"],
            row["form_factor"],
            None,
            row["product_url"],
            row["scraped_at"]
        ))

    conn.commit()

    print(f"Successfully processed {len(df)} Dell servers!")

except Exception as e:
    conn.rollback()
    print("Database error:", e)

finally:
    cursor.close()
    conn.close()