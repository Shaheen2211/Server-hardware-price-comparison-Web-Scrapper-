import os
import pandas as pd
import psycopg2
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Server Hardware Price Comparison",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Server Hardware Price Comparison")
st.write("Product price analysis using Python and PostgreSQL")


# Connect to PostgreSQL
@st.cache_data(ttl=300)
def load_data():

    connection = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        sslmode="require"
    )

    try:
        query = """
            SELECT product_name, price, currency, website
            FROM products
            ORDER BY price ASC
        """

        with connection.cursor() as cursor:
            cursor.execute(query)
            rows = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]

        return pd.DataFrame(rows, columns=columns)

    finally:
        connection.close()


try:
    # Load product data
    df = load_data()

    if df.empty:
        st.warning("No products found in the database.")
        st.stop()

    df["price"] = pd.to_numeric(df["price"])

    # Product overview
    st.subheader("📊 Product Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Products", len(df))
    col2.metric("Lowest Price", f"£{df['price'].min():.2f}")
    col3.metric("Highest Price", f"£{df['price'].max():.2f}")

    # Search products
    st.subheader("🔍 Search Products")

    search = st.text_input("Enter product name")

    filtered_df = df[
        df["product_name"].str.contains(
            search,
            case=False,
            na=False,
            regex=False
        )
    ]

    # Reset index to start from 1
    display_df = filtered_df.reset_index(drop=True)

    display_df.index = display_df.index + 1

    # Display filtered product count
    st.write(f"Showing {len(display_df)} products")

    # Display product table
    st.dataframe(
        display_df,
        use_container_width=True
    )

    # Price comparison chart
    st.subheader("📈 Top 10 Cheapest Products")

    cheapest = df.nsmallest(10, "price")

    st.bar_chart(
        cheapest.set_index("product_name")["price"]
    )

except Exception:
    st.error(
        "Unable to load product data. Check your database connection."
    )