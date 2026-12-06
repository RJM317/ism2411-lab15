# --- Exercise 1 ---
# Q1: Which region makes the most revenue?

import pandas as pd
import matplotlib.pyplot as plt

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
