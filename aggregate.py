import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the cleaned sales dataset
df = pd.read_csv("data/clean_sales.csv")

print(df.head())

# Q1: Which region generates the most revenue?

by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

print("\nTotal revenue by region:")
print(by_region)

# Create a bar chart
plt.figure(figsize=(8, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="navy")

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
# Exercise 5: Seaborn version
# Seaborn allows me to reference the DataFrame and column
# names directly instead of passing each column separately.

# Q2: What is the monthly revenue trend?

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Extract month number
df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum().reset_index()

print("\nMonthly revenue:")
print(monthly)

monthly_average = monthly["revenue"].mean()

print("\nAverage monthly revenue:")
print(monthly_average)

print("\nHighest revenue month:")
print(monthly.sort_values("revenue", ascending=False).head(1))

# Create a line chart with markers
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="navy")

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.ticklabel_format(style="plain", axis="y")
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
# Finding: December had the highest monthly revenue at
# $199,684.11, which was 26.48% above the monthly average.

# Q3: How is order revenue distributed?

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print("\nMean order size:")
print(round(mean_order, 2))

print("\nMedian order size:")
print(round(median_order, 2))

# Create a histogram with 20 bins
plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="navy", edgecolor="black")

plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()

plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
# Finding: The distribution is right-skewed, with a mean
# of $409.32 and a median of $144.99, making the median
# a better representation of a typical order.

# Q4: Which product category has the highest average order value?

# Calculate average order value by product category
category_aov = df.groupby("product_category")["revenue"].mean().reset_index()
category_aov = category_aov.sort_values("revenue", ascending=False)

print("\nAverage order value by product category:")
print(category_aov.round(2))

# A bar chart makes it easier to compare average
# order values across different product categories.

plt.figure(figsize=(10, 5))
plt.bar(category_aov["product_category"],
        category_aov["revenue"], color="navy")

plt.title("Average Order Value by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Order Value ($)")
plt.xticks(rotation=15)
plt.tight_layout()

plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
# Finding: Electronics had the highest average order value
# at $1,078.64, followed by Furniture at $948.43.

# Q6: Multiple aggregations by region

# Calculate total revenue and order count in one call
regional_summary = df.groupby("region").agg({
    "revenue": "sum",
    "order_id": "count"
}).reset_index()

# Calculate average order value
regional_summary["aov"] = (
    regional_summary["revenue"] / regional_summary["order_id"]
)

print("\nRegional summary:")
print(regional_summary.round(2))

print("\nRegion with the most orders:")
print(regional_summary.sort_values("order_id", ascending=False).head(1))

print("\nRegion with the highest average order value:")
print(regional_summary.sort_values("aov", ascending=False).head(1))