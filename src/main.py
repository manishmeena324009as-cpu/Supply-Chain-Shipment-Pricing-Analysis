# This script runs the entire data pipeline from loading to EDA.

from src.data_loader import load_data
from src.data_cleaning import clean_data
from src.feature_engineering import engineer_features
from src.eda import run_eda

def main():
    print("="*50)
    print(" SUPPLY CHAIN SHIPMENT PRICING - PIPELINE")
    print("="*50)
    
    # Step 1: Load Data
    print("\n[1/4] Loading Data...")
    raw_df = load_data()
    
    # Step 2: Clean Data
    print("\n[2/4] Cleaning Data...")
    clean_df = clean_data(raw_df)
    
    # Step 3: Feature Engineering
    print("\n[3/4] Engineering Features...")
    featured_df = engineer_features(clean_df)
    
    # Step 4: Run EDA & Save Plots
    print("\n[4/4] Running EDA and Saving Charts...")
    run_eda(featured_df)
    
    print("\n" + "="*50)
    print(" PROJECT PIPELINE EXECUTED SUCCESSFULLY!")
    print("    Clean data saved in: data/clean_data.csv")
    print("    Charts saved in: reports/")
    print("="*50)

if __name__ == "__main__":
    main()