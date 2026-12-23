# Supply Chain Shipment Pricing Analysis

## 📌 Project Overview
This project analyzes shipment data to identify patterns in **cost** and **delivery time** across different routes, carriers, and shipment modes. The goal is to provide actionable insights to optimize supply chain operations and reduce overhead costs.

## 🎯 Key Business Questions
- Which shipping routes are the most expensive?
- Which carriers perform best in terms of cost and on-time delivery?
- What factors contribute to delivery delays?
- Is there a relationship between shipment mode (Air, Sea, Road) and cost/delivery time?

## 🛠️ Tools & Technologies
- **Python**: Pandas, NumPy, Matplotlib, Seaborn
- **SQL**: SQL Server (SSMS)
- **Visualization**: Power BI
- **Version Control**: Git & GitHub

## 📂 Project Structure

```txt

Supply-Chain-Shipment-Pricing-Analysis/
├── data/
│ ├── Raw_Data.csv
│ └── clean_data.csv
├── src/
│ ├── config.py
│ ├── data_loader.py
│ ├── data_cleaning.py
│ ├── feature_engineering.py
│ ├── eda.py
│ └── main.py
├── sql/
│ ├── create_table.sql
│ ├── bulk_insert.sql
│ ├── expensive_routes.sql
│ ├── carrier_performance.sql
│ ├── shipment_mode_delay.sql
│ ├── weight_vs_cost.sql
│ ├── cost_trend.sql
│ └── delay_by_country.sql
├── dashboard/
│ └── supply_chain_dashboard.pbix
│ └── Overview.png
├── reports/
│ ├── cost_distribution.png
│ ├── avg_cost_by_mode.png
│ ├── delivery_delay_distribution.png
│ ├── on_time_pie.png
│ ├── avg_cost_by_country.png
│ ├── cost_per_kg_by_mode.png
│ └── dashboard_preview.png
├── .gitignore
├── requirements.txt
└── README.md

```

## 🚀 How to Run the Project
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the main pipeline: `python src/main.py`
4. Import the cleaned data into SQL Server using `sql/bulk_insert.sql`
5. Open the Power BI dashboard in `dashboard/supply_chain_dashboard.pbix`

## 📈 Dashboard Preview

![Dashboard Preview](https://github.com/mahoorifatemeh-byte/Supply-Chain-Shipment-Pricing-Analysis/blob/main/dashboard/Overview.png)

## 📊 Key Insights

Based on the analysis of 8,572 shipment records, the following key insights were identified:

1. **Most Expensive Routes**: Shipments to Nigeria and Côte d'Ivoire have the highest average freight costs, primarily due to Air freight.

2. **Carrier Performance**: `Carrier X` has the lowest average cost and highest on-time delivery rate (95%). `Carrier Y` has the highest average delay (12 days).

3. **Shipment Mode Impact**: Air shipments are 40% more expensive than Sea but are delivered 60% faster. Road shipments have the highest variability in delivery time.

4. **Delay Factors**: The main contributors to delivery delays are:
   - Shipment mode: Sea (avg delay: 8 days)
   - Country: Nigeria (avg delay: 10 days)
   - Weight: Heavier shipments (>5000 kg) have longer delays.

5. **Cost Trends**: Freight costs have been increasing steadily over the past 6 months, with a peak in March 2024.

## 💡 Recommendations

1. **Optimize Route Selection**: For shipments to Nigeria and Côte d'Ivoire, consider using Sea freight for non-urgent items to reduce costs.

2. **Carrier Strategy**: Increase contracts with `Carrier X` and renegotiate terms with `Carrier Y` to improve performance.

3. **Mode Selection Policy**: Implement a clear policy: 
   - Urgent shipments → Air
   - Non-urgent, bulk shipments → Sea
   - Regional shipments → Road

4. **Delay Reduction**: For high-delay routes, add buffer time to delivery schedules and improve tracking systems.

5. **Predictive Modeling**: Build a simple regression model to predict freight costs based on weight, distance, and shipment mode.
