# 🏥 Healthcare Analytics & Profitability Dashboard

## 📌 Project Overview
This project is an end-to-end data analytics pipeline built in **Power BI** for a healthcare insurance provider. It transforms raw, unstructured claims and premium data into an interactive executive dashboard. The project encompasses automated ETL (Extract, Transform, Load) processes, relational data modeling, and advanced DAX calculations to track business profitability, customer satisfaction, and operational efficiency.

## 🛠️ Tech Stack & Tools
* **BI Tool:** Power BI Desktop
* **Data Preparation:** Power Query (M Code)
* **Calculations & Modeling:** DAX (Data Analysis Expressions)
* **Raw Data Source:** Excel/CSV (Healthcare Dataset)

## 🚀 Key Features & Pipeline Phases

### 1. ETL Pipeline (Power Query)
* **Data Cleansing:** Automated removal of duplicates and handling of `null` values across millions of potential rows.
* **Type Casting:** Enforced strict data types for financial accuracy and timeline consistency.
* **Feature Engineering:** Built custom M Code conditional columns (e.g., `Age_Group` bucketing) to enable demographic risk analysis.

### 2. Data Modeling
* Established a robust relational data model.
* Integrated a custom `DateTable` using `CALENDARAUTO()` for precise time-intelligence reporting and month-over-month trend analysis.
* Connected Fact and Dimension tables in a standard Star Schema layout.

### 3. DAX Measures & KPIs
Created dynamic, filter-responsive measures to track core business health:
* **Financials:** `Total Revenue`, `Total Claims Paid`, `Total Profit`
* **Performance Ratios:** `Profit Margin` (using `DIVIDE` to prevent zero-errors)
* **Operational Metrics:** `Total Policies`, `Policy_Duration_Days`

## 📁 Repository Structure
```text
📦 Healthcare-Insurance-Analysis
 ┣ 📂 Practical_04_ETL
 ┃ ┣ 📜 04_powerbi_etl_pipeline.pbix
 ┃ ┣ 📜 power_query_m_code.txt
 ┃ ┗ 📜 report_p4.md
 ┣ 📂 Practical_05_DAX_Modeling
 ┃ ┣ 📜 p5_powerbi_model_dax.pbix
 ┃ ┣ 📜 dax_notes.txt
 ┃ ┣ 🖼️ measures_screenshot.png
 ┃ ┣ 🖼️ model_screenshot.png
 ┃ ┗ 📜 report_p5.md
 ┗ 📜 README.md