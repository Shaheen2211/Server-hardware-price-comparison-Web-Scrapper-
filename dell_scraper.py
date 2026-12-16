from bs4 import BeautifulSoup
from pathlib import Path

# Locate HTML file
file_path = Path(__file__).parent / "dell_ssd.html"

print("Starting Dell SSD Scraper...")

# Check file existence
if not file_path.exists():
    print("ERROR: dell_ssd.html not found!")
    raise SystemExit(1)

# Read HTML
with open(file_path, "r", encoding="utf-8") as file:
    html = file.read()

# Parse HTML
soup = BeautifulSoup(html, "html.parser")

# Find products
products = soup.select(".product")

print("Products found:", len(products))

if not products:
    print("No products found. Check the HTML class names.")

# Extract product information
for product in products:

    name = product.select_one("h2")
    part_number = product.select_one(".part-number")
    price = product.select_one(".price")

    if not all([name, part_number, price]):
        print("Skipping product with missing information.")
        continue

    print("Product:", name.get_text(strip=True))
    print("Dell Part Number:", part_number.get_text(strip=True))
    print("Price:", price.get_text(strip=True))
    print("----------------------------")