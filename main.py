import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=15)
response.raise_for_status()
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

products = soup.select("article.product_pod")

product_data = []

for product in products:

    name = product.select_one("h3 a")["title"]

    price = product.select_one(
        ".price_color"
    ).get_text(strip=True)

    price = float(price.replace("£", ""))

    product_data.append({
        "Product Name": name,
        "Price": price,
        "Currency": "GBP",
        "Website": "Books to Scrape"
    })

df = pd.DataFrame(product_data)

print(df)

df.to_csv("products.csv", index=False, encoding="utf-8-sig")

print("\nProduct data successfully saved to products.csv")