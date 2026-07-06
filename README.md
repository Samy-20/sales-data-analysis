# Sales Data Analysis (Python + Pandas + Matplotlib)

A small data analysis project that cleans a messy sales dataset, explores it, and visualizes key trends.

## What it does
- Loads raw sales data (`sales_data.csv`) containing 1,200 orders across 8 products, 4 regions, and 3 categories.
- **Cleans the data**: handles missing `quantity` values (filled with per-product median) and missing `region` values (labeled "Unknown"), then recalculates `revenue`.
- **Performs EDA**: total revenue, average order value, revenue by product / region / category, and monthly revenue trend.
- **Visualizes results**: generates three charts —
  - `chart_revenue_by_product.png` — bar chart of revenue per product
  - `chart_monthly_trend.png` — line chart of revenue over the year
  - `chart_region_share.png` — pie chart of regional revenue share
- **Outputs**: `sales_data_cleaned.csv` (cleaned dataset) and `summary_report.txt` (text summary of findings).

## How to run
```bash
pip install pandas matplotlib
python generate_data.py   # creates sales_data.csv
python analysis.py        # cleans data, runs EDA, saves charts + report
```

## Skills demonstrated
- Data cleaning with Pandas (`fillna`, `groupby`, `transform`)
- Exploratory data analysis (aggregation, sorting, summary statistics)
- Data visualization with Matplotlib (bar, line, pie charts)
- Writing readable, reproducible analysis scripts

## Possible extensions
- Add a Jupyter notebook version with inline commentary
- Build a simple Streamlit dashboard on top of the same analysis
- Add basic forecasting (e.g., moving average) on the monthly trend
