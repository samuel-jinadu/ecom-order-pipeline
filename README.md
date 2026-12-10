# E-Commerce Fulfillment Pipeline

A Databricks Lakehouse pipeline that ingests three synthetic sales channels — **Shopify**, **Amazon**, and **Wholesale** — built from the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce). The project demonstrates a realistic multi-source, multi-format ingestion and validation workflow using the **medallion architecture** (Bronze → Silver → Gold) deployed as a **Databricks Asset Bundle**.

---

## 📌 Overview

The pipeline ingests order data shaped into three distinct, deliberately heterogeneous "sales channels" that mimic real-world integration complexity:

| Channel | Format | Schema Style | Date Format | Share |
|----------|-----------|------------------|-------------|-------|
| **Shopify** | JSON | Nested (`line_items` array) | ISO 8601 | 50% |
| **Amazon** | JSON | Nested (`OrderTotal` struct) | ISO 8601 | 30% |
| **Wholesale** | CSV | Flat `ALL_CAPS` columns | `MM/dd/yyyy` | 20% |

Orders are deterministically partitioned across channels using `abs(hash(order_id)) % 100`, and split chronologically into two incremental batches at **`2018-01-01`**, exercising incremental ingestion behavior.

---

## 🗂 Project Structure

```
.
├── ATTRIBUTION.md              # Third-party dataset license & modifications
├── LICENSE                     # MIT License
├── PROFILE.md                  # Auto-generated data profile of raw Olist CSVs
├── data/
│   ├── init.py                 # Downloads Olist dataset to UC Volume via kagglehub
│   ├── batch-1.ipynb           # Generates & lands batch 1 (pre-2018) per channel
│   └── batch-2.ipynb           # Generates & lands batch 2 (2018+) per channel
├── src/
│   ├── pipeline/
│   │   ├── bronze.ipynb        # Autoloader ingestion of raw landed files
│   │   ├── silver.ipynb        # Cleaned / typed streaming tables
│   │   └── gold.ipynb          # Business aggregates (daily order counts)
│   └── validate.ipynb          # Validates gold output against independent answer key
├── databricks.yml              # DAB bundle definition (pipeline + job)
├── pyproject.toml              # Python dependencies (uv)
├── pack.sh                     # Helper script to package/upload
└── profile.sh                  # Regenerates PROFILE.md
```

---

## 🏗 Architecture

```
Olist Raw CSVs (UC Volume: ecom_raw_files)
        │
        ▼
data/batch-1.ipynb  &  data/batch-2.ipynb
   (shape, partition, synthesize channels)
        │
        ▼
Landing Volume: ecom_pipe_landing/
   ├── shopify/batch_{1,2}/        (nested JSON)
   ├── amazon/batch_{1,2}/         (nested JSON)
   ├── wholesale/batch_{1,2}/      (flat CSV)
   ├── amazon_items/batch_{1,2}/   (separate JSON line items)
   └── wholesale_items/batch_{1,2}/(separate CSV line items)
        │
        ▼
  ┌──────────────────────────────────────────────┐
  │  Lakeflow / Delta Live Tables Pipeline       │
  │                                              │
  │  BRONZE   raw_shopify_orders                 │
  │           raw_amazon_orders                  │
  │           raw_wholesale_orders               │
  │              │                               │
  │  SILVER   silver_shopify_orders              │
  │              │                               │
  │  GOLD     daily_order_count                  │
  └──────────────────────────────────────────────┘
        │
        ▼
  Job: ecom_fulfillment_validate
    ├── run_pipeline  (pipeline_task)
    └── validate_gold (depends on run_pipeline)
```

---

## ⚙️ Prerequisites

- **Databricks workspace** with Unity Catalog enabled
- **Databricks CLI** v0.2xx+ (`databricks --version`)
- **Python ≥ 3.12** and [**uv**](https://github.com/astral-sh/uv) (for local profiling scripts)
- A Databricks secret scope named `kaggle_creds` containing a key `api_token` with a valid Kaggle API token

```bash
# One-time secret setup
databricks secrets create-scope kaggle_creds
databricks secrets put-secret kaggle_creds api_token
```

---

## 🚀 Getting Started

### 1. Install dependencies

```bash
uv sync
```

### 2. Seed the raw data

Run `data/init.py` as a notebook on your Databricks cluster (or locally with an authenticated workspace). It downloads the Olist dataset via `kagglehub` into:

```
/Volumes/workspace/default/ecom_raw_files/
```

### 3. Generate and land batch 1

Execute **`data/batch-1.ipynb`**. This:

- Creates the landing volume `workspace.default.ecom_pipe_landing`
- Shapes orders into the three channel schemas
- Writes `batch_1` files under `shopify/`, `amazon/`, `wholesale/`, `amazon_items/`, `wholesale_items/`
- Saves the **batch 1 answer key** to `workspace.default.ecom_pipe_exp_daily_order_count`

### 4. Deploy and run the bundle

```bash
# Validate the bundle
databricks bundle validate

# Deploy to dev
databricks bundle deploy -t dev

# Run the full pipeline + validation job
databricks bundle run -t dev fulfillment_validate
```

Expected output: `✅ Validation PASSED for Batch 1!`

### 5. Exercise incremental ingestion

Execute **`data/batch-2.ipynb`** to land the second chronological batch and append its answer key (with `batch = 2`). Then re-run:

```bash
databricks bundle run -t dev fulfillment_validate
```

The validator auto-detects whether it is testing **Batch 1 or Batch 2** based on Bronze row counts and performs a full-outer row-for-row comparison against the answer key.

---

## 🔍 Validation Strategy

The job runs the pipeline first, then executes `src/validate.ipynb`, which:

1. Reads the pipeline's Bronze (`raw_shopify_orders`) and Gold (`daily_order_count`) tables
2. Reads the independent answer key (`ecom_pipe_exp_daily_order_count`) computed directly from landed JSON **before** the pipeline touched it
3. Auto-detects the current batch state (Batch 1 vs Batch 2) from Bronze row counts
4. Performs a **full-outer join** on `order_day` and fails loudly on any mismatch in `order_count` or `distinct_customers`

This ensures the pipeline's transformation logic is independently verified rather than self-referential.

---

## 🧪 Regenerating the Data Profile

```bash
./profile.sh
```

Requires `dataset-profiler` (declared in `pyproject.toml`). Writes to `PROFILE.md`.

---

## 📚 Dataset Attribution

The underlying data is the **Brazilian E-Commerce Public Dataset by Olist** (Olist & André Sionek, 2018), licensed under **CC BY-NC-SA 4.0**.

Modifications include deterministic channel partitioning, schema reshaping, chronological splitting, and synthesis of placeholder emails and aggregated payments. See [`ATTRIBUTION.md`](./ATTRIBUTION.md) for the full list of changes and citation.

> ⚠️ **Non-Commercial:** This project and any derivatives may not be used for commercial purposes. All modifications are shared under the same license.

---

## 📄 License

- **Project code:** [MIT](./LICENSE) © 2026 samuel-jinadu
- **Dataset & derivatives:** [CC BY-NC-SA 4.0](./ATTRIBUTION.md)
