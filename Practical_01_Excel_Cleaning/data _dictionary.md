# 🏥 Healthcare Insurance Analytics - Data Dictionary

## 📌 Dataset Overview

| Property | Value |
|----------|-------|
| **Project Name** | Healthcare Insurance Analytics |
| **Dataset Name** | Healthcare Insurance Dataset |
| **File Name** | dataset_raw.csv |
| **Total Records** | 15,000 |
| **Total Columns** | 40 |
| **Domain** | Healthcare & Insurance |
| **Prepared By** |Sakshi Malwadkar |
| **Version** | 1.0 |

---

# 🎯 Dataset Description

This dataset contains healthcare insurance policy information, customer demographics, medical details, claim history, hospital visits, premium details, and policy renewal information. The dataset is designed for data cleaning, statistical analysis, Power BI dashboard development, and predictive analytics.

---

# 📚 Column Dictionary

| No. | Column Name | Data Type | Description | Example | Cleaning Applied |
|----|-------------|-----------|-------------|---------|------------------|
| 1 | Policy_ID | Text | Unique insurance policy identifier | POL100001 | Checked for duplicates |
| 2 | Customer_ID | Text | Unique customer identifier | CUST200001 | Checked for duplicates |
| 3 | Claim_ID | Text | Unique claim identifier | CLM300001 | Checked for duplicates |
| 4 | Customer_Name | Text | Full name of the customer | Rahul Sharma | Trimmed spaces |
| 5 | Age | Integer | Customer age in years | 35 | Missing values filled using Median |
| 6 | Gender | Text | Customer gender | Male | Standardized values |
| 7 | Marital_Status | Text | Customer marital status | Married | Standardized text |
| 8 | Occupation | Text | Occupation of the customer | Business | Corrected formatting |
| 9 | Annual_Income | Currency | Annual income of customer | ₹7,00,000 | Numeric validation |
| 10 | City | Text | Customer city | Mumbai | Standardized names |
| 11 | State | Text | State of residence | Maharashtra | Standardized names |
| 12 | Insurance_Plan | Text | Insurance plan category | Gold | Standardized values |
| 13 | Policy_Type | Text | Policy type | Family | Standardized values |
| 14 | Coverage_Amount | Currency | Maximum insurance coverage | ₹15,00,000 | Currency formatting |
| 15 | Premium_Amount | Currency | Annual premium amount | ₹32,500 | Currency formatting |
| 16 | Policy_Start_Date | Date | Policy activation date | 2024-01-01 | Date validation |
| 17 | Policy_End_Date | Date | Policy expiry date | 2025-01-01 | Date validation |
| 18 | Renewal_Date | Date | Policy renewal date | 2024-12-15 | Date validation |
| 19 | Policy_Tenure_Years | Integer | Policy duration in years | 5 | Numeric validation |
| 20 | Renewal_Status | Text | Current renewal status | Renewed | Standardized values |
| 21 | BMI | Decimal | Body Mass Index | 24.6 | Numeric validation |
| 22 | Blood_Group | Text | Blood group of customer | O+ | Standardized values |
| 23 | Smoker | Text | Smoking habit | Yes | Standardized values |
| 24 | Alcohol | Text | Alcohol consumption | No | Standardized values |
| 25 | Chronic_Disease | Text | Existing chronic disease | Diabetes | Standardized values |
| 26 | Dependents | Integer | Number of dependents | 2 | Numeric validation |
| 27 | Hospital_Name | Text | Hospital visited | Apollo Hospital | Trimmed spaces |
| 28 | Hospital_Visits | Integer | Total hospital visits | 4 | Numeric validation |
| 29 | Claim_Date | Date | Date of claim | 2025-04-15 | Date validation |
| 30 | Claim_Type | Text | Type of insurance claim | Cashless | Standardized values |
| 31 | Claim_Amount | Currency | Amount claimed | ₹1,50,000 | Currency formatting |
| 32 | Approved_Amount | Currency | Approved claim amount | ₹1,20,000 | Currency formatting |
| 33 | Claim_Status | Text | Claim approval status | Approved | Standardized values |
| 34 | Processing_Days | Integer | Claim processing duration | 12 | Numeric validation |
| 35 | Fraud_Risk | Text | Fraud risk level | Low | Standardized values |
| 36 | Payment_Method | Text | Premium payment method | UPI | Standardized values |
| 37 | Agent_Name | Text | Insurance agent | Agent 15 | Trimmed spaces |
| 38 | Branch | Text | Branch handling the policy | Branch 08 | Standardized values |
| 39 | Customer_Satisfaction | Integer | Customer satisfaction rating (1–5) | 4 | Numeric validation |
| 40 | Policy_Channel | Text | Policy purchase channel | Online | Standardized values |

---

# 🧹 Data Cleaning Operations Performed

The following preprocessing activities were completed on the dataset:

- ✅ Removed duplicate records
- ✅ Filled missing Age values using Median
- ✅ Removed blank rows
- ✅ Standardized categorical values
- ✅ Trimmed extra spaces
- ✅ Verified data types
- ✅ Formatted currency columns
- ✅ Formatted date columns
- ✅ Validated numerical columns
- ✅ Checked unique identifiers
- ✅ Prepared dataset for statistical analysis

---

# 📊 Data Type Summary

| Data Type | Number of Columns |
|------------|------------------:|
| Text | 20 |
| Integer | 6 |
| Decimal | 1 |
| Currency | 5 |
| Date | 4 |
| Categorical | 4 |

---

# 📈 Data Quality Summary

| Metric | Status |
|---------|--------|
| Duplicate Records | Removed |
| Missing Values | Handled |
| Blank Rows | Removed |
| Invalid Dates | Corrected |
| Inconsistent Text | Standardized |
| Currency Formatting | Applied |
| Data Validation | Completed |

---

# 🎯 Intended Use

This dataset is prepared for the following analytics tasks:

- Microsoft Excel Data Cleaning
- Descriptive Statistics
- Outlier Detection
- Pivot Tables & Dashboards
- Power Query ETL
- Power BI Data Modeling
- DAX Calculations
- Executive Dashboard
- Python Data Wrangling
- Exploratory Data Analysis (EDA)
- Statistical Analysis
- Data Visualization
- Capstone Auto EDA Application

---

# 📁 Output Files

| File | Description |
|------|-------------|
| dataset_raw.csv | Original dataset |
| dataset_cleaned.xlsx | Cleaned Excel dataset |
| dataset_cleaned.csv | Processed dataset |
| report_p1.md | Practical 1 Report |
| data_dictionary.md | Dataset metadata and documentation |

---

# ✅ Dataset Status

| Property | Status |
|----------|--------|
| Dataset Cleaned | ✅ Yes |
| Ready for Analysis | ✅ Yes |
| Ready for Power BI | ✅ Yes |
| Ready for Python | ✅ Yes |
| Ready for Dashboard | ✅ Yes |

---

**Project:** Healthcare Insurance Analytics  
**Prepared for:** DataForge Capstone Project  
**Version:** 1.0