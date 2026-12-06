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

