# Dell PowerEdge Server Hardware Catalog & Comparison

A Python-based project that collects publicly available Dell PowerEdge server specifications from Dell India's website, stores the results in Supabase PostgreSQL, and presents them in an interactive Streamlit dashboard.

## Project overview

The project started as a server hardware price-comparison concept. Its current working implementation focuses on **real server specifications and catalog filtering**. Prices are left blank when Dell does not publish them; no prices are invented.

**Current dataset:** 30 Dell PowerEdge server records collected from public product pages.

## Features

- Discover Dell PowerEdge server model names and product URLs.
- Extract processor, memory, storage, and form-factor specifications from product pages.
- Export collected information to CSV.
- Insert or update server records in Supabase PostgreSQL.
- Explore the catalog in Streamlit with AMD/Intel processor and form-factor filters.
- Open links to original Dell product pages.

## Tech stack

- **Python** for scripting and data processing
- **Requests + BeautifulSoup** for HTML retrieval and parsing
- **Pandas** for CSV handling
- **Supabase PostgreSQL + psycopg2** for persistent storage
- **Streamlit** for the interactive dashboard
- **python-dotenv** for local environment configuration

## Workflow

1. `dell_server_scraper.py` discovers server models and URLs and writes `dell_servers.csv`.
2. `dell_specs_scraper.py` visits the discovered product pages and writes `dell_server_specs.csv`.
3. `insert_dell_servers.py` upserts the extracted data into the `dell_servers` PostgreSQL table.
4. `dashboard.py` queries the database and displays the catalog with filters.

## Getting started

### Prerequisites

- Python 3.10+ (or a compatible version for your installed dependencies)
- A Supabase project with a PostgreSQL connection string
- Network access to the public Dell pages used by the scraper

### Installation

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Create a local `.env` file (do not commit it):

```env
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/postgres
```

Use the actual connection details from your Supabase project's **Connect** dialog. If necessary, use its session pooler connection string.

### Database setup

Run this SQL in the Supabase SQL Editor:

```sql
CREATE TABLE IF NOT EXISTS dell_servers (
    id BIGSERIAL PRIMARY KEY,
    product_name TEXT UNIQUE NOT NULL,
    processor TEXT,
    memory TEXT,
    storage TEXT,
    form_factor TEXT,
    price NUMERIC(12,2),
    product_url TEXT,
    scraped_at TIMESTAMP
);
```

### Run the pipeline

```powershell
python dell_server_scraper.py
python dell_specs_scraper.py
python insert_dell_servers.py
python -m streamlit run dashboard.py
```

The Streamlit application opens locally in your browser. The dashboard requires a working database connection.

## Example fields

| Field | Description |
| --- | --- |
| `product_name` | Dell PowerEdge model name |
| `processor` | Processor specification text |
| `memory` | Supported memory specification text |
| `storage` | Supported storage/bay specification text |
| `form_factor` | Server chassis form factor |
| `price` | Publicly listed price, if available; otherwise null |
| `product_url` | Original Dell product page |
| `scraped_at` | Collection timestamp |

## Limitations

- Product specifications describe supported configurations and maximum capacities, not necessarily a single purchasable configuration.
- Some Dell pages require a sales quote rather than publishing a price.
- HTML structures can change, requiring scraper updates.
- Scraped values should be checked against their source pages before using them for purchasing decisions.
- Scrape responsibly, respect applicable site terms and robots guidance, and avoid excessive request rates.

## Future enhancements

- Side-by-side comparison of selected server models
- Structured filters for RAM and storage capacities
- Scheduled refreshes with validation and change tracking
- Price comparison where verifiable public prices exist
- Deployment of the Streamlit dashboard

## Data source

- [Dell India PowerEdge Data Center Servers](https://www.dell.com/en-in/shop/data-center-servers/sf/poweredge-datacenter-servers)

This is an independent learning and portfolio project, not an official Dell application. Product names and specifications belong to their respective owners.

## Security

Never commit `.env`, database credentials, API keys, virtual environments, or company-confidential information. Review all scripts and data files before publishing to a public repository.
