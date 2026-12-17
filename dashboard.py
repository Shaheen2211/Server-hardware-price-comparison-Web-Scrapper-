import streamlit as st
import pandas as pd
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv(override=True)

st.header("Dell PowerEdge Server Catalog")

@st.cache_data(ttl=300)
def load_dell_servers():
    conn = psycopg2.connect(os.getenv("DATABASE_URL"))

    try:
        query = """
        SELECT
            product_name,
            processor,
            memory,
            storage,
            form_factor,
            price,
            product_url
        FROM dell_servers
        ORDER BY product_name
        """

        return pd.read_sql_query(query, conn)

    finally:
        conn.close()

df = load_dell_servers()

st.metric("Total Dell Servers", len(df))

# Processor filter
processor_filter = st.selectbox(
    "Filter by Processor",
    ["All", "AMD", "Intel"]
)

if processor_filter != "All":
    df = df[
        df["processor"].str.contains(
            processor_filter,
            case=False,
            na=False
        )
    ]

# Form factor filter
form_factors = sorted(
    df["form_factor"].dropna().unique()
)

selected_form = st.selectbox(
    "Filter by Form Factor",
    ["All"] + form_factors
)

if selected_form != "All":
    df = df[df["form_factor"] == selected_form]

st.subheader("Dell Server Specifications")

st.dataframe(
    df,
    hide_index=True,
    width="stretch",
    column_config={
        "product_url": st.column_config.LinkColumn(
            "Dell Product Page"
        ),
        "price": st.column_config.NumberColumn(
            "Price",
            format="%.2f"
        )
    }
)
