# 📈 FX Global Currency Lakehouse Pipeline

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Architecture](https://img.shields.io/badge/Architecture-Medallion-orange?style=for-the-badge)](#architecture)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](LICENSE)

An end-to-end automated **Data Lakehouse Pipeline** built in Python (Pandas) and PostgreSQL on Linux (Ubuntu). 

The pipeline ingests daily foreign exchange (FX) rates from the European Central Bank (via Frankfurter API), enforces data quality, models data through a multi-hop **Medallion Architecture (Bronze ➔ Silver ➔ Gold)**, calculates rolling financial risk metrics, and persists the analytical data into a local relational Data Warehouse.

---

## Architecture Overview

The system implements a decoupled **Medallion Architecture** to guarantee data lineage, auditability, and analytical performance:

```mermaid
flowchart LR
    subgraph Ingestion ["Ingestion & External Source"]
        API[Frankfurter API<br/>ECB FX Data] -->|HTTP GET / Requests| BRONZE
    end

    subgraph Lakehouse ["Local Lakehouse Storage"]
        BRONZE[(🥉 Bronze Layer<br/>Raw JSON Dump)] -->|Parse & Cleanse| SILVER[(🥈 Silver Layer<br/>Clean Parquet)]
        SILVER -->|Rolling Metrics & Aggregations| GOLD[(🥇 Gold Layer<br/>Fct Analytics Parquet)]
    end

    subgraph Serving ["Serving & Analytics"]
        GOLD -->|SQLAlchemy / psycopg2| PG[(🐘 PostgreSQL<br/>fct_fx_daily_analysis)]
        PG --> BI[Power BI / Metabase / SQL]
    end
```


---

## Project Structure

FX-Global-Currency-Lakehouse-Pipeline/
├── config/
│   ├── settings.py          # Database and environment configurations
|   ├──   logger.py           # Centralized logging configuration
├── data/                    # Ignored by Git (Data Lake directory)
│   ├── bronze/              # Raw JSON responses
│   ├── silver/              # Curated Parquet files
│   └── gold/                # Final analytical Parquet datasets
├── src/
│   ├── extract.py           # API ingestion with error handling and timeouts
│   ├── transform.py         # Data cleansing, unnesting, and validation
│   ├── metrics_and_load.py  # Financial KPIs calculation and PostgreSQL loading
├── .env.example             # Template for environment variables
├── .gitignore               # Strict exclusion of .venv, .env, and data/
├── requirements.txt         # Pinned project dependencies
└── README.md                # Project documentation

---

## Tech Stack & Key Design Decisions
- **Language & Processing:** Python 3.12, Pandas (vectorized calculations for rolling statistics).