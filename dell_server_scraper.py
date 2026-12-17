import requests
from bs4 import BeautifulSoup
import csv
import re

URL = "https://www.dell.com/en-in/shop/data-center-servers/sf/poweredge-datacenter-servers"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(
    URL,
    headers=headers,
    timeout=30
)

print("Status Code:", response.status_code)

response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

servers = []
seen = set()

for link in soup.select("a[href]"):

    name = link.get_text(" ", strip=True)
    href = link.get("href", "")

    match = re.search(
        r"poweredge[-\s]+([rt]\d{3,4})",
        href,
        re.IGNORECASE
    )

    if not match:
        continue

    model = "PowerEdge " + match.group(1).upper()

    if model in seen:
        continue

    seen.add(model)

    from urllib.parse import urljoin

    servers.append({
        "product_name": model,
        "product_url": urljoin(URL, href),
        "source": "Dell India"
    })

with open(
    "dell_servers.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "product_name",
            "product_url",
            "source"
        ]
    )

    writer.writeheader()
    writer.writerows(servers)

print("Servers found:", len(servers))
print("Saved to dell_servers.csv")