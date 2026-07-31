import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Load Dataset
# -------------------------------
df = pd.read_csv("sales_data.csv")

print("Dataset Loaded Successfully")
print(df.head())

# -------------------------------
# Data Cleaning
# -------------------------------

# Fill missing quantity with median quantity of each product
df["quantity"] = df.groupby("product")["quantity"].transform(
    lambda x: x.fillna(x.median())
)

# Fill missing region
df["region"] = df["region"].fillna("Unknown")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Recalculate revenue
df["revenue"] = df["quantity"] * df["unit_price"]

# Save cleaned data
df.to_csv("sales_data_cleaned.csv", index=False)

print("Data Cleaning Completed!")

# -------------------------------
# Exploratory Data Analysis
# -------------------------------

total_revenue = df["revenue"].sum()
average_order = df["revenue"].mean()

print("\nTotal Revenue : Rs.", round(total_revenue, 2))
print("Average Order Value : Rs.", round(average_order, 2))

# Revenue by Product
product_sales = (
    df.groupby("product")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Revenue by Region
region_sales = (
    df.groupby("region")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Revenue by Category
category_sales = (
    df.groupby("category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Monthly Revenue
df["Month"] = df["date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["revenue"]
    .sum()
)

# -------------------------------
# Visualization
# -------------------------------

plt.style.use("ggplot")

# Revenue by Product
plt.figure(figsize=(10,6))
product_sales.plot(kind="bar")
plt.title("Total Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart_revenue_by_product.png")
plt.close()

# Monthly Trend
plt.figure(figsize=(11,5))
monthly_sales.plot(marker="o")
plt.title("Monthly Revenue Trend (2025)")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.grid(True)
plt.tight_layout()
plt.savefig("chart_monthly_trend.png")
plt.close()

# Region Share
plt.figure(figsize=(7,7))
region_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    startangle=90
)
plt.ylabel("")
plt.title("Revenue Share by Region")
plt.tight_layout()
plt.savefig("chart_region_share.png")
plt.close()

# -------------------------------
# Summary Report
# -------------------------------

with open("summary_report.txt", "w") as report:

    report.write("SALES DATA ANALYSIS - SUMMARY REPORT\n")
    report.write("="*40 + "\n\n")

    report.write(f"Total Revenue: Rs. {total_revenue:,.2f}\n")
    report.write(f"Average Order Value: Rs. {average_order:,.2f}\n\n")

    report.write("Revenue by Product:\n")
    report.write(product_sales.to_string())
    report.write("\n\n")

    report.write("Revenue by Region:\n")
    report.write(region_sales.to_string())
    report.write("\n\n")

    report.write("Revenue by Category:\n")
    report.write(category_sales.to_string())

print("\nSummary Report Generated!")
print("Charts Saved Successfully!")
print("Project Completed Successfully!")