# Inventory Stockout & Overstock Optimization

A complete inventory analytics repository built for supply chain and retail forecasting use cases.
It combines synthetic inventory data, SQL analysis, Python automation, and Power BI dashboard planning.

## 🚀 Project Overview
This repository demonstrates how to analyze inventory health, detect stockouts, estimate holding costs,
and recommend reorder quantities using modern analytics tooling.

Key capabilities:
- Inventory and sales data modeling with SQL schema definitions
- Stockout and overstock risk analysis using SQL query examples
- Python-driven dataset generation and inventory forecasting workflows
- Power BI dashboard design support for visual inventory monitoring

## 📁 Repository Structure
- `data/` - Source CSV files used for analytics and model input
- `sql/` - SQL schema and report queries for inventory analysis
- `powerbi/` - Power BI dashboard assets and visualization guidance
- `inventory_analysis.py` - Python script for dataset generation and inventory health simulation
- `notebooks/` - Jupyter notebook with exploratory analysis and visualization examples
- `requirements.txt` - Python dependencies for running the analytics script

## 📌 Files Included
- `data/inventory.csv` - Inventory movement summary data
- `data/products.csv` - Product master data and replenishment parameters
- `data/purchase_orders.csv` - Purchase order history sample
- `data/sales.csv` - Sales transaction data
- `data/inventory_health_summary.csv` - Precomputed inventory health metrics
- `sql/schema.sql` - SQL table definitions for inventory analytics
- `sql/stockout_queries.sql` - Example stockout risk and category analysis queries
- `sql/inventory_analysis.sql` - Sample analytical queries for inventory dashboards
- `powerbi/` - Dashboard planning assets and Power BI reference materials
- `notebooks/inventory_analysis.ipynb` - Notebook for interactive data exploration

## ✅ What You Can Do with This Project
- Build an inventory analytics pipeline from raw transaction data
- Identify products at stockout risk and calculate reorder points
- Estimate holding costs and balance inventory investment vs. service levels
- Explore how product category, lead time, and sales velocity impact inventory health
- Create Power BI dashboards that track stock levels, service ratios, and forecast demand

## 🧰 Technologies Used
- Python 3
- Pandas and NumPy for data transformation and analysis
- CSV data as the primary exchange format
- SQL for schema creation and analytical reporting
- Power BI for visualization and dashboard creation

## ⚙️ Setup Instructions
1. Install Python dependencies:

```bash
pip install -r requirements.txt
```

2. Inspect or load the CSV files in `data/` into your database or analytics tool.
3. Run `inventory_analysis.py` to generate or refresh synthetic dataset outputs.
4. Use the SQL files in `sql/` to create tables and run sample inventory reports.
5. Open `notebooks/inventory_analysis.ipynb` for exploratory analysis and chart examples.

## 🧪 How to Run the Python Script

```bash
python inventory_analysis.py
```

This script generates synthetic dataset files such as `data/products.csv`,
`sales_transactions.csv`, and `inventory_movements.csv` for inventory analytics.

## 📊 Recommended Workflow
1. Load the CSV files into a database or analytics environment.
2. Create the tables defined in `sql/schema.sql`.
3. Run the SQL query examples from `sql/stockout_queries.sql` and `sql/inventory_analysis.sql`.
4. Use `inventory_analysis.py` and `notebooks/inventory_analysis.ipynb` to extend the data model and explore trends.
5. Build a Power BI dashboard with the data model and key inventory measures.

## 💡 Use Case Examples
- Spot items with low closing stock but high demand
- Compare actual sales against safety stock and reorder points
- Quantify stockout vs. overstock exposure by category
- Prepare inventory health reports for supply chain decision-making

## 📈 Power BI Guidance
The `powerbi/` folder is intended to support dashboard development with:
- recommended data model dimensions
- inventory metrics and measures
- visualization and report design recommendations

> Note: I was not able to add a full Power BI dashboard file to this repository.
> Instead, the current project includes a screenshot of the dashboard to show the intended visual design and metrics.

## 📍 Notes
- The current version uses synthetic and sample CSV data to illustrate the analytics process.
- Adjust the data model and SQL to match your real inventory system schema.
- The repository is ideal for prototyping inventory optimization before production deployment.

---

## 📂 Next Steps
- Add real inventory and sales data
- Extend forecasting with time series or machine learning models
- Build interactive Power BI dashboards for operational inventory teams
- Automate data refreshes and alerts for stockout risk
