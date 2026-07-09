# 🛠️ Production Data Wrangling & Feature Engineering Pipeline

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.2-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-2.0-013243?style=for-the-badge&logo=numpy&logoColor=white)
![VS_Code](https://img.shields.io/badge/VS_Code-1.9-007ACC?style=for-the-badge&logo=visualstudiocode&logoColor=white)

## 📌 Project Overview
This module contains the programmatic data cleaning, domain normalization, and feature engineering engine for an enterprise healthcare insurance analytics pipeline. 

Raw insurance transaction logs frequently contain whitespace anomalies, unstructured missing values, and industry-specific metrics that are not immediately optimized for analytical platforms. This module addresses those gaps by converting raw data (`Premium_Amount`, `Approved_Amount`, `Policy_Start_Date`) into structured, high-value financial KPIs ready for downstream business intelligence and predictive modeling.

---

## 🏗️ Core Operational Pipeline

### 1. Robust Path Optimization
*   The system uses advanced, path-agnostic resolution (`os.path.abspath`) anchored to the script's physical location. 
*   This prevents common terminal context execution crashes (`FileNotFoundError`) whether executed interactively within a notebook or via an external orchestration engine.

### 2. Schema Cleaning & Missing Value Strategy
*   **Whitespace Scrubbing:** Column headers are programmatically stripped of accidental trailing spaces using vector string operators.
*   **Categorical Imputation:** Empty string rows and unpopulated categories are explicitly cast to `'Unknown'` to maintain categorical structure without discarding records.
*   **Numeric Imputation:** Missing numerical values are dynamically replaced with the feature's localized **median** value to eliminate skewing risks introduced by outliers.

### 3. Financial Domain Normalization
To integrate with uniform corporate analytics structures, healthcare insurance concepts are mapped directly to standard accounting matrices:
*   **Net Sales:** Derived directly from client `Premium_Amount`.
*   **Net Profit:** Programmatically evaluated as `Premium_Amount - Approved_Amount` (Premium Revenue minus Claim Payouts).
*   **Ratio Protection:** `Profit_Margin` is safely calculated using NumPy-vectorized conditions (`np.where`) to guarantee the pipeline never throws a `ZeroDivisionError` when encountering zero-dollar sales values.

### 4. Categorical Feature Engineering
*   **Profit Status:** Categorizes records immediately into `Profitable` or `Loss-Making` cohorts based on financial margins.
*   **Adaptive Premium Bands:** Uses rolling numerical quantiles ($33\%$ and $66\%$) to dynamically map incoming records into `Low`, `Medium`, or `High` cost groups based on premium distributions.
*   **Temporal Dimensions:** Extracts `Order_Month` and `Order_Year` fields to facilitate time-series trend analysis.

---

## 📁 Module Directory Architecture

```text
📦 Practical_08_Data_Wrangling
 ┣ 📂 scripts
 ┃ ┗ 📜 clean_dataset.py        <- Reusable automated production pipeline script
 ┣ 📜 08_Wrangling.ipynb         <- Interactive development workspace and testing
 ┣ 📜 report_p8.md               <- Executive engineering and design report
 ┗ 📜 README.md                  <- Project documentation (This file)