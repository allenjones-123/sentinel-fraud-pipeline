#  Sentinel: Serverless Cloud Fraud Analytics Pipeline

Sentinel is an end-to-end, event-driven data platform designed to ingest, process, transform, and analyze large-scale transactional streams for malicious financial fraud vectors. 

The system specifically targets advanced adversarial patterns—such as **Velocity Attacks** (rapid credential/card hammering) and **Geographic Impossibilities** (speed-of-light travel violations)—by migrating data through a strict cloud-native Medallion Architecture managed by **dbt Core** and backed by **AWS Serverless Infrastructure**.

---

## System Architecture & Data Flow

The platform decouples ingestion compute, warehouse storage, and business logic materialization to minimize operational footprint and enforce strict FinOps optimization rules:

[E-Commerce Log Emulation] ──(boto3 API SDK)──> AWS S3 Bucket [Bronze Landing Data Lake]
│
▼ (S3 Object Created Trigger Event)
AWS Lambda Function [Serverless Parse Engine]
│
▼ (Line-Delimited JSON Stream)
[Streamlit Reporting Dashboard] <── dbt Core ── AWS Athena Warehouse [OLAP Schema-on-Read]

1. **Data Emulation Layer:** A programmatic Python engine utilizing `Faker` to generate synthetic retail transaction logs while intentionally injecting complex, multi-layered anomalous attack vectors.
2. **Ingestion & Object Storage (Bronze):** Raw transactional payloads are shipped securely across cloud boundaries into an **AWS S3 Data Lake** landing directory via the `boto3` SDK.
3. **Serverless Compute Engine:** An **AWS Lambda** function is triggered automatically by S3 object creation events. It intercepts the stream, validates data contracts, executes edge-level threshold heuristics, and serializes records into **Line-Delimited JSON** to ensure compatibility with downstream big data parsers.
4. **Cloud Analytical Warehouse:** **Amazon Athena** functions as an elastic, serverless query layer. It maps explicit metadata schemas to S3 locations using specialized SerDe (Serializer/Deserializer) properties.
5. **Analytics Engineering (Silver & Gold):** **dbt Core** orchestrates version-controlled SQL transformations. It converts raw JSON logs into structurally sound, typed staging views, and subsequently compiles advanced analytical partitions to materialize the production risk mart.
6. **Data Presentation Layer:** A web-scale **Streamlit** application connects directly to the processed infrastructure to display high-level executive metrics, track risk exposure, and surface an active incident escalation queue.

---

##  Key Engineering & Dialect Implementations

A core highlight of this project is the migration from a local embedded prototype (**DuckDB**) to a highly distributed live cloud warehouse (**AWS Athena**). Resolving this transition required fixing critical cross-platform SQL dialect and architectural constraints:

* **Explicit ISO-8601 String Parsing:** While loose engines implicitly handle date-time text, the Trino/Presto engine inside Athena requires strict string boundaries. The staging layer utilizes explicit `from_iso8601_timestamp()` conversion rules to handle internet-standard log formatting cleanly.
* **Hive Metastore Schema Compatibility:** The AWS Athena metadata catalog cannot store views or tables utilizing explicit timezone offsets (`TIMESTAMP WITH TIME ZONE`). The pipeline enforces a nested `cast(... as timestamp)` wrapper to strip timezone data at the staging layer, satisfying Hive metadata structures.
* **Chronological Session Windowing:** Rather than basic static thresholding, the Gold Risk Mart uses analytical window functions (`LAG()` partitioned by `user_id` ordered by `transaction_at`) to calculate dynamic time deltas and identify sub-30-second velocity exploits.

---

##  Project Directory Structure

```text
sentinel-fraud-pipeline/
├── .github/
│   └── workflows/
│       └── ci_pipeline.yml       # GitHub Actions automated unit test workflow
├── dashboards/
│   └── app.py                  # Streamlit Executive Dashboard (with hybrid cloud/local fallback)
├── dbt_sentinel/
│   ├── models/
│   │   ├── staging/
│   │   │   ├── sources.yml     # Database environment & schema catalog mappings
│   │   │   └── stg_transactions.sql  # Silver Layer: Structural normalization & ISO parsing
│   │   └── mart/
│   │       ├── schema.yml      # Declarative data contract assertion checks
│   │       └── mart_fraud_analysis.sql # Gold Layer: Advanced Velocity & Geo Window Engines
│   ├── dbt_project.yml         # Global dbt configurations & materialization parameters
│   └── profiles.yml            # Environment target routers (DuckDB vs. AWS Athena)
├── scripts/
│   ├── generate_logs.py        # Transactional stream injector & fraud pattern engine
│   ├── lambda_function.py      # Production AWS Lambda serverless ingestion script
│   ├── process_all_logs.py     # Batch processing local executor tool
│   └── upload_to_s3.py         # Cryptographically signed cloud file shipper (boto3)
├── tests/
│   └── test_lambda.py          # PyTest automation suite validating core logic gates
├── .gitignore                  # Protection gate masking database binaries & cloud access keys
├── requirements.txt            # System environment pinned dependencies
└── README.md                   # Enterprise system documentation

```

## Execution & Deployment Guide
1. Initialize Local Dependencies & Virtual Workspace


# Clone the repository and establish your isolated virtual environment
```bash
python -m venv venv
./venv/Scripts/activate  # On Windows PowerShell
source venv/bin/activate # On macOS/Linux

# Install all pinned dependencies cleanly
pip install -r requirements.txt
```
2. Configure Cloud Terminal Authentication

Generate an IAM access key inside your AWS account console under Security Credentials. Set the session tokens directly inside your active terminal workspace to securely clear cloud boundaries without hardcoding secrets:
PowerShell

# Windows PowerShell Syntax
```bash
$env:AWS_ACCESS_KEY_ID="YOUR_IAM_ACCESS_KEY_ID"
$env:AWS_SECRET_ACCESS_KEY="YOUR_IAM_SECRET_ACCESS_KEY"
$env:AWS_DEFAULT_REGION="YOUR_AWS_BUCKET_REGION_ID" # e.g., eu-north-1
```
3. Trigger Ingestion & Serverless Execution Loop

```bash
# Generate the base transactional stream dataset locally
python scripts/generate_logs.py

# Ship the raw logs directly into your live AWS S3 Data Lake
python scripts/upload_to_s3.py

```
4. Execute dbt Analytics Engineering & Warehouse Compilation

```bash

cd dbt_sentinel

# Run data models directly against AWS Athena to materialize cloud tables
dbt run --target prod_cloud --profiles-dir ..

# Run declarative testing contracts to validate schema integrity
dbt test --target prod_cloud --profiles-dir ..

```

5. Launch the Executive Dashboard Terminal
```bash

cd ..
streamlit run dashboards/app.py

```

## Automated Testing & Production Quality Gates

The platform treats data quality as a first-class engineering requirement, enforcing two distinct validation layers before any insight reaches stakeholders:

    Code Logic Unit Testing (pytest): Runs automated test assertions against the core compute functions to guarantee that boundary values, extreme inputs, and safe baselines are handled accurately without regressions.

    Data Pipeline Contract Enforcement (dbt test): Executes automated query assertions directly against the materialized database marts, strictly validating that primary transaction IDs are entirely unique, non-null, and that status outputs match valid structural formats (accepted_values: [0, 1]).


### Key Metrics Captured Under Active Monitoring

    Total Supervised Throughput: 5,010 Records

    Total Financial Volume Monitored: ₹12,549,350.36

    Anomalous Threats Safely Intercepted: 19 Incidents

    Direct Revenue Mitigated from Loss: ₹123,218.21

