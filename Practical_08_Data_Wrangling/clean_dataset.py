import os
import numpy as np
import pandas as pd


def run_cleaning_pipeline(input_path, output_path):
    print("🚀 Initializing Production Data Wrangling Pipeline...")

    # 1. Ingestion
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Raw data file not found at: {input_path}")
    df = pd.read_csv(input_path)
    print(f"📥 Data ingested successfully. Shape: {df.shape}")

    # 2. De-duplication
    df = df.drop_duplicates().reset_index(drop=True)

    # 3. Column Normalization
    df.columns = df.columns.str.strip()

    # 4. Map Insurance Attributes to Core Pipeline Variables
    df["Order_ID"] = df["Policy_ID"]
    df["Order_Date"] = pd.to_datetime(df["Policy_Start_Date"], errors="coerce")
    df["Net_Sales"] = df["Premium_Amount"]
    df["Profit"] = df["Premium_Amount"] - df["Approved_Amount"]

    # 5. Handle Categorical Missing Values
    categorical_cols = df.select_dtypes(include=["object", "category"]).columns
    for col in categorical_cols:
        df[col] = df[col].fillna("Unknown")

    # 6. Handle Numeric Missing Values
    numeric_cols = df.select_dtypes(include=["int64", "float64"]).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # 7. Feature Engineering
    df["Order_Month"] = df["Order_Date"].dt.strftime("%B")
    df["Order_Year"] = df["Order_Date"].dt.year
    df["Profit_Margin"] = np.where(
        df["Net_Sales"] != 0, df["Profit"] / df["Net_Sales"], 0
    )
    df["Profit_Status"] = np.where(df["Profit"] > 0, "Profitable", "Loss-Making")

    premium_quantiles = df["Premium_Amount"].quantile([0.33, 0.66])

    def assign_premium_band(premium):
        if premium <= premium_quantiles.iloc[0]:
            return "Low"
        elif premium <= premium_quantiles.iloc[1]:
            return "Medium"
        else:
            return "High"

    df["Discount_Band"] = df["Premium_Amount"].apply(assign_premium_band)

    # 8. Export Processed Artifact
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✨ Production pipeline complete. Cleaned file saved to: {output_path}")


if __name__ == "__main__":
    # 1. Get the absolute directory where THIS script file is living
    SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Programmatically calculate paths relative to the script file location
    # This goes up to your main project folder, then down into the Excel folder
    RAW_DATA = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "Practical_01_Excel_Cleaning", "dataset_raw.csv"))
    PROCESSED_DATA = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "01_data", "processed", "dataforge_cleaned.csv"))
    
    # Diagnostic printouts to help you see exactly where Python is looking
    print(f"🔍 Script directory: {SCRIPT_DIR}")
    print(f"🔍 Looking for raw data at: {RAW_DATA}")
    print(f"🔍 Will export processed data to: {PROCESSED_DATA}\n")

    # Run the pipeline with the calculated absolute paths
    run_cleaning_pipeline(RAW_DATA, PROCESSED_DATA)