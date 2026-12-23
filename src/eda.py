# src/eda.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os
from src.config import REPORTS_DIR, DATA_PROCESSED_PATH

def save_plot(filename):
    """Helper function to save the current matplotlib figure."""
    filepath = os.path.join(REPORTS_DIR, filename)
    plt.savefig(filepath, dpi=300, bbox_inches='tight')
    print(f"    Chart saved to: {filepath}")

def run_eda(df):
    """
    Perform Exploratory Data Analysis and save key plots.
    """
    print("\n Running Exploratory Data Analysis (EDA)...")
    
    # Set style
    sns.set_theme(style="whitegrid")
    
    # 1. Distribution of Freight Cost
    plt.figure(figsize=(10, 6))
    sns.histplot(df['freight_cost_usd'], bins=50, kde=True)
    plt.title('Distribution of Freight Cost (USD)')
    plt.xlabel('Freight Cost (USD)')
    plt.ylabel('Frequency')
    save_plot('cost_distribution.png')
    plt.close()
    
    # 2. Average Freight Cost by Shipment Mode
    if 'shipment_mode' in df.columns:
        plt.figure(figsize=(10, 6))
        avg_cost_by_mode = df.groupby('shipment_mode')['freight_cost_usd'].mean().sort_values()
        sns.barplot(x=avg_cost_by_mode.index, y=avg_cost_by_mode.values)
        plt.title('Average Freight Cost by Shipment Mode')
        plt.xlabel('Shipment Mode')
        plt.ylabel('Average Freight Cost (USD)')
        save_plot('avg_cost_by_mode.png')
        plt.close()
    
    # 3. Delivery Delay Distribution
    if 'delivery_delay' in df.columns:
        plt.figure(figsize=(10, 6))
        # Filter out extreme values for better visualization
        max_delay = df['delivery_delay'].quantile(0.95)
        filtered_delay = df[df['delivery_delay'] <= max_delay]
        sns.histplot(filtered_delay['delivery_delay'], bins=30, kde=True)
        plt.title('Distribution of Delivery Delay (Days)')
        plt.xlabel('Delivery Delay (Days)')
        plt.ylabel('Frequency')
        plt.axvline(x=0, color='red', linestyle='--', label='On-Time (0 days)')
        plt.legend()
        save_plot('delivery_delay_distribution.png')
        plt.close()
    
    # 4. On-Time Performance Pie Chart
    if 'is_on_time' in df.columns:
        plt.figure(figsize=(8, 6))
        on_time_counts = df['is_on_time'].value_counts()
        labels = ['On Time (1)', 'Delayed (0)']
        plt.pie(on_time_counts, labels=labels, autopct='%1.1f%%', startangle=90, 
                colors=['#2ecc71', '#e74c3c'])
        plt.title('On-Time Delivery Performance')
        save_plot('on_time_pie.png')
        plt.close()
    
    # 5. Average Cost by Country
    if 'country' in df.columns:
        plt.figure(figsize=(12, 6))
        top_countries = df.groupby('country')['freight_cost_usd'].mean().sort_values(ascending=False).head(10)
        sns.barplot(x=top_countries.values, y=top_countries.index)
        plt.title('Top 10 Countries by Average Freight Cost')
        plt.xlabel('Average Freight Cost (USD)')
        plt.ylabel('Country')
        save_plot('avg_cost_by_country.png')
        plt.close()
    
    # 6. Cost per KG by Shipment Mode (Boxplot)
    if 'cost_per_kg' in df.columns and 'shipment_mode' in df.columns:
        plt.figure(figsize=(10, 6))
        # Filter out extreme outliers for better visualization
        max_cost_kg = df['cost_per_kg'].quantile(0.95)
        filtered_df = df[df['cost_per_kg'] <= max_cost_kg]
        sns.boxplot(x='shipment_mode', y='cost_per_kg', data=filtered_df)
        plt.title('Cost per KG by Shipment Mode')
        plt.xlabel('Shipment Mode')
        plt.ylabel('Cost per KG (USD)')
        save_plot('cost_per_kg_by_mode.png')
        plt.close()
    
    print(" EDA completed. All charts saved in the 'reports' folder.")

if __name__ == "__main__":
    # Load the processed data (which includes clean + features)
    df = pd.read_csv(DATA_PROCESSED_PATH)
    print(f" Loaded data with {len(df)} records for EDA.")
    run_eda(df)