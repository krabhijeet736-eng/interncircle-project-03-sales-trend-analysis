# Project 03: E-Commerce Sales Trend & Customer Segment Analysis
# Author: Abhijeet Kumar Prajapati

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Generate Realistic E-Commerce Sales Dataset (500 orders across 2026)
np.random.seed(42)
n_orders = 500
dates = pd.date_range(start="2026-01-01", end="2026-11-30", periods=n_orders)
segments = np.random.choice(["Consumer", "Corporate", "Home Office"], size=n_orders, p=[0.5, 0.3, 0.2])
categories = np.random.choice(["Electronics", "Clothing", "Home & Kitchen"], size=n_orders)
quantities = np.random.randint(1, 6, size=n_orders)
unit_prices = np.where(categories == "Electronics", np.random.randint(1500, 12000, n_orders),
              np.where(categories == "Clothing", np.random.randint(500, 2500, n_orders),
                       np.random.randint(400, 4000, n_orders)))

df = pd.DataFrame({
    "Order_ID": [f"ORD-{1000+i}" for i in range(n_orders)],
    "Order_Date": dates,
    "Customer_Segment": segments,
    "Category": categories,
    "Quantity": quantities,
    "Unit_Price": unit_prices
})

# 2. Feature Engineering & Date Extraction
df["Revenue"] = df["Quantity"] * df["Unit_Price"]
df["Month_Num"] = df["Order_Date"].dt.month
df["Month_Name"] = df["Order_Date"].dt.strftime("%b")
df["Quarter"] = "Q" + df["Order_Date"].dt.quarter.astype(str)

# 3. Pivot Tables & Trend Calculations
print("=== PIVOT TABLE: REVENUE BY SEGMENT & QUARTER (INR) ===")
pivot_revenue = pd.pivot_table(
    df,
    values="Revenue",
    index="Customer_Segment",
    columns="Quarter",
    aggfunc="sum",
    margins=True,
    margins_name="Total"
)
print(pivot_revenue, "\n")

# Monthly revenue and Month-over-Month (MoM) growth %
monthly_trend = df.groupby(["Month_Num", "Month_Name"])["Revenue"].sum().reset_index()
monthly_trend["MoM_Growth_%"] = (monthly_trend["Revenue"].pct_change() * 100).round(2)

print("=== MONTHLY REVENUE & GROWTH TREND ===")
print(monthly_trend[["Month_Name", "Revenue", "MoM_Growth_%"]], "\n")

# 4. Plot Monthly Revenue Trend
plt.figure(figsize=(10, 5))
sns.lineplot(data=monthly_trend, x="Month_Name", y="Revenue", marker="o", linewidth=2.5, color="#1f77b4")
plt.title("Monthly E-Commerce Revenue Trend (2026)", fontsize=14, fontweight="bold")
plt.xlabel("Month")
plt.ylabel("Total Revenue (INR)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("monthly_revenue_trend.png")
print("Saved trend chart to 'monthly_revenue_trend.png'.")

# 5. Actionable Business Recommendations Summary
top_segment = df.groupby("Customer_Segment")["Revenue"].sum().idxmax()
top_category = df.groupby("Category")["Revenue"].sum().idxmax()

print("\n=== ACTIONABLE BUSINESS RECOMMENDATIONS ===")
print(f"1. Focus Retention on '{top_segment}': Highest revenue-generating segment; launch a loyalty program.")
print(f"2. Bundle '{top_category}' Products: Top revenue category; offer cross-sell discounts during low-growth months.")
print("3. Target Low-Growth Months: Run targeted email campaigns in months with negative MoM growth.")