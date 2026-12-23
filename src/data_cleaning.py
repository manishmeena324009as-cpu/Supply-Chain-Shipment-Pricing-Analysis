import pandas as pd
import numpy as np
from src.config import DATA_PROCESSED_PATH
from src.data_loader import load_data

def clean_data(df):
    """
    Clean the raw dataframe:
    1. Convert date columns to datetime.
    2. Convert numeric columns to proper numeric types (coerce errors to NaN).
    3. Handle missing values (numeric -> median, categorical -> mode).
    4. Remove outliers using IQR on 'freight_cost_usd'.
    """
    # Make a copy to avoid modifying the raw data directly
    df_clean = df.copy()
    
    # 1. Identify and convert date columns
    date_columns = [
        'pq_first_sent_to_client_date', 
        'po_sent_to_vendor_date', 
        'scheduled_delivery_date',
        'delivered_to_client_date', 
        'delivery_recorded_date'
    ]
    
    for col in date_columns:
        if col in df_clean.columns:
            df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce')
            print(f"    Converted '{col}' to datetime.")
    
    # 2. Convert numeric columns and handle non-numeric values
    numeric_cols = ['freight_cost_usd', 'weight_kilograms', 'line_item_insurance_usd']
    
    for col in numeric_cols:
        if col in df_clean.columns:
            df_clean[col] = pd.to_numeric(df_clean[col], errors='coerce')
            print(f"   Converted '{col}' to numeric (invalid values became NaN).")
    
    # 3. Handle missing values in numeric columns -> Median imputation
    for col in numeric_cols:
        if col in df_clean.columns:
            median_val = df_clean[col].median()
            # If median is NaN (all values missing), use 0 as fallback
            if pd.isna(median_val):
                median_val = 0
            df_clean[col].fillna(median_val, inplace=True)
            print(f"    Imputed missing values in '{col}' with median: {median_val:.2f}")
    
    # 4. Handle missing values in categorical columns -> Mode imputation
    categorical_cols = ['shipment_mode', 'vendor', 'country']
    for col in categorical_cols:
        if col in df_clean.columns:
            mode_val = df_clean[col].mode()[0]
            df_clean[col].fillna(mode_val, inplace=True)
            print(f"    Imputed missing values in '{col}' with mode: {mode_val}")
    
    # 5. Remove outliers using IQR for Freight Cost
    if 'freight_cost_usd' in df_clean.columns:
        Q1 = df_clean['freight_cost_usd'].quantile(0.25)
        Q3 = df_clean['freight_cost_usd'].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - 1.5 * IQR
        upper_bound = Q3 + 1.5 * IQR
        initial_len = len(df_clean)
        df_clean = df_clean[(df_clean['freight_cost_usd'] >= lower_bound) & 
                            (df_clean['freight_cost_usd'] <= upper_bound)]
        print(f"    Removed {initial_len - len(df_clean)} outliers from 'freight_cost_usd'.")
    
    # Save the cleaned data
    df_clean.to_csv(DATA_PROCESSED_PATH, index=False)
    print(f" Cleaned data saved to: {DATA_PROCESSED_PATH}")
    
    return df_clean

if __name__ == "__main__":
    raw_df = load_data()
    clean_df = clean_data(raw_df)
    print("\n Cleaned data info:")
    print(clean_df.info())
    print("\n First 5 rows of cleaned data:")
    print(clean_df.head())