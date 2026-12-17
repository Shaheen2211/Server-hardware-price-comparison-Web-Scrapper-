import requests
import pandas as pd
from bs4 import BeautifulSoup
from datetime import datetime

df = pd.read_csv("dell_servers.csv")

results = []

headers = {
    "User-Agent": "Mozilla/5.0"
}

for _, row in df.iterrows():

    name = row["product_name"]
    url = row["product_url"]

    print(f"Scraping: {name}")

    try:
        response = requests.get(
            url,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        specs = {}

        headings = soup.find_all(
            ["h2", "h3", "h4"]
        )

        for heading in headings:

            title = heading.get_text(
                " ",
                strip=True
            ).lower()

            if title in [
                "processor",
                "memory",
                "storage",
                "form factor"
            ]:

                content = []

                for sibling in heading.next_siblings:

                    if getattr(sibling, "name", None) in [
                        "h2", "h3", "h4"
                    ]:
                        break

                    text = (
                        sibling.get_text(" ", strip=True)
                        if hasattr(sibling, "get_text")
                        else str(sibling).strip()
                    )

                    if text:
                        content.append(text)

                specs[title] = " ".join(content)

        results.append({
            "product_name": name,
            "processor": specs.get("processor", "N/A"),
            "memory": specs.get("memory", "N/A"),
            "storage": specs.get("storage", "N/A"),
            "form_factor": specs.get("form factor", "N/A"),
            "price": None,
            "product_url": url,
            "scraped_at": datetime.now().isoformat()
        })

    except Exception as e:
        print(f"Error scraping {name}: {e}")

pd.DataFrame(results).to_csv(
    "dell_server_specs.csv",
    index=False
)

print("Scraping completed!")
print("Saved to dell_server_specs.csv")