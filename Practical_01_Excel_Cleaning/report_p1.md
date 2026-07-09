# 🏥 Practical 01 - Excel Data Cleaning

## 📌 Project

**Healthcare Insurance Analytics**

---

# 📖 Objective

The objective of this practical is to clean and prepare the Healthcare Insurance dataset for further analysis. Data cleaning improves the quality, consistency, and reliability of the dataset before performing statistical analysis and visualization.

---

# 📂 Dataset Information

| Property | Value |
|----------|-------|
| Dataset Name | Healthcare Insurance Dataset |
| File Name | dataset_raw.csv |
| Tool Used | Microsoft Excel |
| Output File | dataset_cleaned.xlsx |

---

# 🎯 Tasks Performed

The following data cleaning operations were performed:

- Imported the raw CSV dataset into Microsoft Excel.
- Converted the CSV file into an Excel Workbook.
- Created a backup copy of the raw data.
- Converted the dataset into an Excel Table.
- Removed duplicate records.
- Identified and handled missing values.
- Filled missing Age values using the Median.
- Removed unnecessary blank rows.
- Standardized text values.
- Corrected inconsistent formatting.
- Verified data types.
- Applied proper formatting to numerical and date columns.
- Saved the cleaned dataset.

---

# 🧹 Data Cleaning Summary

| Cleaning Operation | Status |
|-------------------|--------|
| Removed Duplicates | ✅ Completed |
| Missing Values Handled | ✅ Completed |
| Blank Rows Removed | ✅ Completed |
| Extra Spaces Removed | ✅ Completed |
| Standardized Text | ✅ Completed |
| Verified Data Types | ✅ Completed |
| Formatting Applied | ✅ Completed |

---

# 📷 Screenshots

The following screenshots are included in the `screenshots` folder.

- Original Dataset
- Remove Duplicates
- Missing Value Handling
- Final Cleaned Dataset

---

# 📁 Output Files

```
dataset_cleaned.xlsx
```

---

# 📚 Learning Outcomes

Through this practical, the following concepts were learned:

- Data Cleaning
- Duplicate Removal
- Missing Value Treatment
- Data Validation
- Excel Tables
- Formatting Best Practices

---

# ✅ Conclusion

The Healthcare Insurance dataset was successfully cleaned and prepared for further analysis. The processed dataset is now consistent, reliable, and ready for statistical analysis, dashboard creation, Power Query transformation, Power BI modeling, and Python-based exploratory data analysis.

---
# 📋 Practical 01 – Report Questions

---

## 1. What is one row in this dataset representing?

Each row in the Healthcare Insurance dataset represents **one unique insurance policy record** associated with a customer. The record combines customer demographic information, policy details, health-related information, hospital visit history, claim details, and payment information.

A single row provides a complete overview of an insured customer, including:

- Customer personal details
- Insurance policy information
- Premium and coverage details
- Medical information (BMI, Blood Group, Chronic Disease)
- Hospital visit records
- Insurance claim details
- Claim approval status
- Fraud risk assessment
- Customer satisfaction rating

Therefore, every row represents one complete healthcare insurance policy and its associated claim information.

---

## 2. Which columns look numerical, categorical, and date/time?

### 🔢 Numerical Columns

These columns contain numeric values that can be used for calculations and statistical analysis.

| Column Name |
|--------------|
| Age |
| Annual_Income |
| Coverage_Amount |
| Premium_Amount |
| Policy_Tenure_Years |
| BMI |
| Dependents |
| Hospital_Visits |
| Claim_Amount |
| Approved_Amount |
| Processing_Days |
| Customer_Satisfaction |

---

### 🏷️ Categorical Columns

These columns contain labels or categories used for grouping, filtering, and comparison.

| Column Name |
|--------------|
| Policy_ID |
| Customer_ID |
| Claim_ID |
| Customer_Name |
| Gender |
| Marital_Status |
| Occupation |
| City |
| State |
| Insurance_Plan |
| Policy_Type |
| Renewal_Status |
| Blood_Group |
| Smoker |
| Alcohol |
| Chronic_Disease |
| Hospital_Name |
| Claim_Type |
| Claim_Status |
| Fraud_Risk |
| Payment_Method |
| Agent_Name |
| Branch |
| Policy_Channel |

---

### 📅 Date / Time Columns

These columns store dates related to policy and claim events.

| Column Name |
|--------------|
| Policy_Start_Date |
| Policy_End_Date |
| Renewal_Date |
| Claim_Date |

---

## 3. What can go wrong if a team starts analysis without a Data Dictionary?

A Data Dictionary is an essential document that explains the meaning, purpose, and data type of every column in a dataset. Beginning data analysis without a data dictionary can lead to several problems.

### Possible Issues

- ❌ Misinterpretation of column meanings.
- ❌ Incorrect selection of variables for analysis.
- ❌ Confusion between numerical, categorical, and date fields.
- ❌ Increased chances of data cleaning errors.
- ❌ Inconsistent understanding among team members.
- ❌ Incorrect calculations and misleading visualizations.
- ❌ Poor business decisions based on inaccurate analysis.
- ❌ Difficulty maintaining documentation for future projects.

### Importance of a Data Dictionary

A well-prepared data dictionary helps analysts understand the dataset quickly, improves collaboration, ensures consistent data usage, reduces errors during preprocessing, and supports accurate reporting and dashboard development.

---

## ✅ Conclusion

The Healthcare Insurance dataset contains customer, policy, hospital, and claim-related information. By classifying the variables into numerical, categorical, and date/time fields and maintaining a detailed data dictionary, the dataset becomes easier to understand, cleaner to process, and more reliable for statistical analysis, Power BI dashboards, and machine learning applications.

**Practical Status:** ✅ Completed