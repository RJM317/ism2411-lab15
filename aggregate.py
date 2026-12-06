# Reflection Questions
# 1.) Yes, my charts all seem to have a clear title and are labled properly which would make the main finding easy to understand.
# 2.) South generated $605,454.95 in revenue, making it the highest-performing region.
# Month 12 had the highest revenue and was 26.5% above the monthly average.
# The median order size was $144.99 while the mean was $409.32, showing that some large orders increased the average.
# 3.) The main thing that felt difficult to me was interpreting the results from my code. This labe helped me practice my data analysis skills that are needed for the final capstone project.


# --- Exercise 1 ---
# Q1: Which region makes the most revenue?

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")


revenue_by_region = df.groupby("region")["revenue"].sum()

revenue_by_region = revenue_by_region.sort_values(ascending=False)

revenue_by_region.plot(kind="bar", color="skyblue")

plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")

plt.savefig("charts/q1_revenue_by_region.png")

plt.show()

print("Top region:")
print(revenue_by_region.head(1))

print("The South region generated the most revenue with $605,454.95.")

# --- Exercise 2 ---
# Q2: How does revenue change throughout the year?

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum()

monthly_revenue.plot(
    kind="line",
    marker="o",
    color="green"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))

plt.savefig("charts/q2_monthly_trend.png")
plt.show()

peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()
average_revenue = monthly_revenue.mean()
percent_above = ((peak_revenue - average_revenue) / average_revenue) * 100

print(
    f"Month {peak_month} had the highest revenue and was "
    f"{percent_above:.1f}% above the monthly average."
)

# --- Exercise 3 ---
# Q3: What does the distribution of order revenue look like?

plt.hist(df["revenue"], bins=20, color="orange")
plt.title("Order Revenue Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")

plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()

print(f"Mean order size: ${mean_order:.2f}")
print(f"Median order size: ${median_order:.2f}")

if mean_order > median_order:
    print("The distribution is right-skewed. Large orders pull the mean higher than the median, so the median may better represent a typical order.")
elif mean_order < median_order:
    print("The distribution is left-skewed.")
else:
    print("The distribution is approximately symmetric.")

# The distribution is right skewed because the mean ($409.32) is much higher than the median ($144.99), which shows that a few large orders increase the average and make the median a better measure of a typical order.

# --- Exercise 4 ---
# Q4: Which product category generates the most revenue?

# A bar chart is appropriate because it compares revenue across different categories.

category_revenue = df.groupby("product_category")["revenue"].sum()

category_revenue = category_revenue.sort_values(ascending=False)

category_revenue.plot(
    kind="bar",
    color="purple"
)

plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")

plt.savefig("charts/q4_custom.png")

plt.show()

# --- Exercise 5 ---
plt.figure(figsize=(8,5))

sns.barplot(
    x=revenue_by_region.index,
    y=revenue_by_region.values
)

plt.title("Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")

plt.show()

# Seaborn automatically gives the chart a cleaner style and requires less formatting.

# --- Exercise 6 ---
# Which region has the most orders and highest average order value?

region_stats = df.groupby("region").agg({
    "revenue": ["sum", "count"]
})

print(region_stats)

# Region	Revenue	Orders
# East	308,161.67	897
# North	474,879.66	1046
# South	605,454.95	1465
# West	494,539.65	1179

region_stats["avg_order_value"] = (
    region_stats[("revenue", "sum")]
    / region_stats[("revenue", "count")]
)

print(region_stats)

# South had the most orders, and North had the highest average order value.
