# 🏥 Healthcare Insurance Analytics & Profitability Pipeline

![Power BI](https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)
![Power Query](https://img.shields.io/badge/Power_Query-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)
![DAX](https://img.shields.io/badge/DAX-Data_Analysis-blue?style=for-the-badge)

## 📌 Executive Summary
This project is an end-to-end Business Intelligence solution built for a healthcare insurance provider. The primary objective was to investigate declining profit margins by transforming raw, unstructured claims data into an interactive, executive-facing dashboard. 

The pipeline encompasses automated data extraction, feature engineering, relational data modeling, and advanced DAX calculations, culminating in a dynamic decision-making surface.

---

## 🏗️ Architecture & Technical Methodology

### Phase 1: Data ETL Pipeline (Power Query)
* **Data Ingestion & Profiling:** Handled millions of potential rows of raw Excel/CSV data without breaking origin files.
* **Cleansing:** Automated the removal of duplicates and implemented systemic replacement for `null` values to ensure mathematical accuracy in downstream DAX.
* **Feature Engineering (M-Code):** Built custom conditional columns (e.g., bucketing continuous `Age` data into discrete demographic groups) to enable demographic risk analysis.

### Phase 2: Relational Data Modeling
* **Dimensional Modeling:** Transitioned flat files into a standard analytical schema.
* **Time Intelligence:** Generated a dynamic `DateTable` using `CALENDARAUTO()` and established one-to-many relationships to enable precise chronological filtering (Year-over-Year, Month-over-Month).

### Phase 3: DAX Engine & KPI Development
Engineered a robust suite of dynamic measures that adapt instantly to user filter context:
* **Financial Health:** `Total Revenue`, `Total Claims Paid`, `Total Profit`
* **Ratio Analysis:** Safely calculated `Profit Margin` utilizing the `DIVIDE` function to prevent divide-by-zero errors.
* **Operational Metrics:** Calculated `Total Policies` and utilized row-level `DATEDIFF` calculations for policy duration analysis.

### Phase 4: Executive Dashboard (Visualization)
Designed a 1-page analytical application adhering to UI/UX best practices for executives:
* **KPI Hierarchy:** Top-level cards for instant bottom-line visibility.
* **Trend Analysis:** Time-series views to track the onset of negative profit margins.
* **Risk Outliers:** Horizontal ranking charts isolating the specific medical diagnoses driving catastrophic claim costs.
* **Geographic Mapping:** Spatial analysis to identify localized healthcare cost spikes by State.

---

## 📊 Key Business Insights Discovered
1. **The Profitability Deficit:** The dashboard successfully identified that the company is currently operating at a net loss (negative profit margin), meaning claims paid are outpacing premium revenue.
2. **Product Liability:** By filtering through the Category views, specific policy types were isolated as the primary drivers of the revenue bleed.
3. **Geographic Bleed:** Spatial mapping revealed that certain states carry disproportionately high claim volumes, suggesting a need for localized premium adjustments.

---

## 📁 Repository Navigation

```text
📦 Healthcare-Analytics-PowerBI
 ┣ 📂 01_Data_ETL
 ┃ ┣ 📜 04_powerbi_etl_pipeline.pbix
 ┃ ┣ 📜 power_query_m_code.txt
 ┃ ┗ 📜 report_p4.md
 ┣ 📂 02_Data_Modeling_and_DAX
 ┃ ┣ 📜 p5_powerbi_model_dax.pbix
 ┃ ┣ 📜 dax_notes.txt
 ┃ ┗ 📜 report_p5.md
 ┣ 📂 03_Executive_Dashboard
 ┃ ┣ 📜 p6_executive_dashboard.pbix
 ┃ ┣ 📜 dashboard_screenshot.pdf
 ┃ ┗ 📜 report_p6.md
 ┗ 📜 README.md