# src/feature_engineering.py
import pandas as pd
import numpy as np
from src.config import DATA_PROCESSED_PATH
from src.data_loader import load_data

def engineer_features(df):
    """
    Create new features for deeper analysis:
    1. Delivery_Delay = Actual Delivery - Scheduled Delivery (in days)
    2. Is_On_Time = 1 if Delay <= 0 else 0
    3. Cost_Per_KG = Freight Cost / Weight
    4. Cost_Per_Unit = Freight Cost / Line Item Quantity
    5. Delivery_Year_Month = Year-Month from delivered date for trend analysis
    """
    df_feat = df.copy()
    
    # Ensure date columns are datetime type
    date_columns = ['delivered_to_client_date', 'scheduled_delivery_date']
    for col in date_columns:
        if col in df_feat.columns:
            df_feat[col] = pd.to_datetime(df_feat[col], errors='coerce')
    
    # 1. Calculate Delivery Delay (in days)
    if 'delivered_to_client_date' in df_feat.columns and 'scheduled_delivery_date' in df_feat.columns:
        df_feat['delivery_delay'] = (df_feat['delivered_to_client_date'] - df_feat['scheduled_delivery_date']).dt.days
        # Fill any NaN (if dates were invalid) with 0
        df_feat['delivery_delay'].fillna(0, inplace=True)
        print("    Created 'delivery_delay' feature.")
    
    # 2. Is On Time (1 = on time or early, 0 = delayed)
    if 'delivery_delay' in df_feat.columns:
        df_feat['is_on_time'] = np.where(df_feat['delivery_delay'] <= 0, 1, 0)
        print("    Created 'is_on_time' feature.")
    
    # 3. Cost Per KG (avoid division by zero)
    if 'freight_cost_usd' in df_feat.columns and 'weight_kilograms' in df_feat.columns:
        df_feat['cost_per_kg'] = df_feat['freight_cost_usd'] / df_feat['weight_kilograms'].replace(0, np.nan)
        df_feat['cost_per_kg'].fillna(0, inplace=True)
        print("    Created 'cost_per_kg' feature.")
    
    # 4. Cost Per Unit (freight cost divided by line item quantity)
    if 'freight_cost_usd' in df_feat.columns and 'line_item_quantity' in df_feat.columns:
        df_feat['cost_per_unit'] = df_feat['freight_cost_usd'] / df_feat['line_item_quantity'].replace(0, np.nan)
        df_feat['cost_per_unit'].fillna(0, inplace=True)
        print("    Created 'cost_per_unit' feature.")
    
    # 5. Delivery Year-Month for trend analysis
    if 'delivered_to_client_date' in df_feat.columns:
        df_feat['delivery_year_month'] = df_feat['delivered_to_client_date'].dt.to_period('M').astype(str)
        print("    Created 'delivery_year_month' feature.")
    
    # Save the feature-engineered data (overwrite the clean file)
    df_feat.to_csv(DATA_PROCESSED_PATH, index=False)
    print(f" Feature-engineered data saved to: {DATA_PROCESSED_PATH}")
    
    return df_feat

if __name__ == "__main__":
    # Load the cleaned data
    df = pd.read_csv(DATA_PROCESSED_PATH)
    print(f" Loaded cleaned data with {len(df)} records.")
    df_feat = engineer_features(df)
    print("\n Feature-engineered data info:")
    print(df_feat.info())
    print("\n First 5 rows with new features:")
    print(df_feat[['id', 'delivery_delay', 'is_on_time', 'cost_per_kg', 'cost_per_unit', 'delivery_year_month']].head())