# 🐍 Automated Data Ingestion & Schema Validation Engine

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter_Lab-7.6-F37626?style=for-the-badge&logo=jupyter&logoColor=white)
![VS_Code](https://img.shields.io/badge/VS_Code-1.9-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

## 📌 Project Overview
This module serves as the automated data validation and programmatic ingestion layer for an enterprise healthcare analytics pipeline. Moving data directly into dashboards or machine learning models without validation introduces severe operational risks. 

This script implements a repeatable schema auditing framework using **Pandas** to isolate data corruption, map physical data types, and enforce structural data integrity before downstream ETL processes take place.

---

## 🏗️ Technical Pipeline Architecture

### 1. Sandbox Isolation (Virtual Environments)
To guarantee system reproducibility and avoid dependency conflicts, the runtime environment is strictly isolated using a localized virtual engine:
*   Initialized via `python -m venv .venv` to containerize third-party binaries.
*   Decoupled execution paths from global system paths to bypass legacy Windows long-path OS errors (`260-character path limits`).

### 2. Metadata Profile Matrix
Rather than relying on manual visual data inspection, the pipeline runs an automated data profile sweep across the ingested DataFrame matrix to calculate structural health:
*   **Dimensional Volume:** Captures grid size via `.shape` processing.
*   **Data Type Integrity:** Maps low-level physical memory allocations using `.dtypes`.
*   **Boundary Assessment:** Evaluates layout consistency by sampling `.head()` and `.tail()` records programmatically.

### 3. Programmatic Schema Audit Table
The core engine dynamically constructs a metadata table that tracks five vital metrics for every incoming feature:
*   **Data Type (`dtype`):** Validates column representations (e.g., distinguishing continuous floats from nominal string objects).
*   **Completeness Tracking (`missing`):** Counts missing data fields dynamically to flags incomplete records.
*   **Cardinality Mapping (`unique`):** Scans distinct element values to track grouping categories and find duplicates.
*   **Dynamic Row Sampling (`sample`):** Extract real first-instance valid records by programmatically dropping null exceptions.

---

## 📊 Target Schema Output Specifications

The compiled profile matrix is generated and serialized directly into the repository structure as a reference sheet for future cleaning steps:

| Column | Description | Objective |
| :--- | :--- | :--- |
| **column** | Label name of the structural attribute | Explicit tracking of original fields |
| **dtype** | Native Python/Pandas storage class | Uncovers hidden type conversions (e.g., Dates loading as text string objects) |
| **missing** | Absolute count of missing records (`NaN`/`Null`) | Tracks dataset completeness gaps |
| **unique** | Distinct value counts | Maps feature category boundaries |
| **sample** | First encountered valid row value | Instant visual inspection of formatting |

---

## 📁 Module Directory Framework

```text
📦 Practical_07_Pandas_Ingestion
 ┣ 📂 outputs
 ┃ ┗ 📂 tables
 ┃   ┗ 📜 schema_audit.csv          <- Generated programmatic audit data
 ┣ 📜 07_inspection.ipynb           <- Executed analytical notebook workspace
 ┣ 📜 data_info.txt                 <- Console diagnostics copy
 ┗ 📜 report_p7.md                  <- Formal executive engineering report