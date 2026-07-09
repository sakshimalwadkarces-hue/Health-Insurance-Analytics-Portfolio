# 📋 EDA Automation App - Requirements & System Design

## 1. Target User Profile
The primary user is a Data Analyst or Risk Underwriter at Chatake Innoworks Pvt. Ltd. who regularly handles disparate raw insurance, financial, or operational transaction sheets and needs to verify data cleanliness instantly before executing downstream modeling pipelines.

## 2. Core Problem Statement
Manually writing repeatable profiling scripts (checking shapes, missingness metrics, data types, and generating distribution plots) for every fresh dataset is labor-intensive, error-prone, and inefficient. This application automates structural EDA checks into a zero-code web interface.

## 3. Input CSV Specifications
The application accepts any generic rectangular CSV text matrix. For optimized default telemetry, it expects columns representing:
*   Unique Identifiers (`Policy_ID`, `Order_ID`)
*   Temporal Ranges (`Policy_Start_Date`, `Order_Date`)
*   Continuous Financial Fields (`Premium_Amount`, `Net_Sales`, `Profit`)

## 4. Expected System Outputs
*   **High-Level Metadata:** Dynamic shape vector readouts and full column data type inventories.
*   **Data Integrity Diagnostics:** Sorted missing-value percentage tables.
*   **Statistical Matrices:** Complete descriptive overview (`.describe()`) for continuous numerical elements.
*   **Visual Exploratory Traces:** Dynamic interactive distributions, anomaly boxplots, and relationship scatter plots.

## 5. Success & Evaluation Criteria
The application is deemed successful if it executes on an un-profiled user-uploaded CSV file, runs entirely decoupled from hardcoded paths, runs locally via a Streamlit engine, and displays at least three distinct automated data charts without crashing.