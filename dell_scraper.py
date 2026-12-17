from bs4 import BeautifulSoup

with open("dell_ssd.html", "r", encoding="utf-8") as file:
    soup = BeautifulSoup(file, "html.parser")

products = soup.select("div.product")

print("Products found:", len(products))

for product in products:
    name = product.select_one("h2")
    part = product.select_one("span.part-number")
    price = product.select_one("span.price")

    print("Name:", name.get_text(strip=True) if name else "N/A")
    print("Part Number:", part.get_text(strip=True) if part else "N/A")
    print("Price:", price.get_text(strip=True) if price else "N/A")
    print("----------------------")
