import pandas as pd

# =====================================
# STEP 1: Raw Sales Data
# =====================================
data = {
    "Month": ["January","January","January","February","February","February",
              "March","March","March","April","April","April",
              "May","May","May","June","June","June"],
    "Product": ["Product A","Product B","Product C","Product A","Product B","Product C",
                "Product A","Product B","Product C","Product A","Product B","Product C",
                "Product A","Product B","Product C","Product A","Product B","Product C"],
    "Region": ["Karachi","Lahore","Islamabad","Karachi","Lahore","Islamabad",
               "Karachi","Lahore","Islamabad","Karachi","Lahore","Islamabad",
               "Karachi","Lahore","Islamabad","Karachi","Lahore","Islamabad"],
    "Sales": [1200,1500,1100,1300,1600,1250,1400,1700,1350,
              1500,1800,1450,1550,2000,1600,1650,2100,1700]
}

df = pd.DataFrame(data)

# =====================================
# STEP 2: Month Ordering
# =====================================
month_order = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12
}

df["Month_Num"] = df["Month"].map(month_order)
df = df.sort_values("Month_Num")

# =====================================
# STEP 3: Cost & Profit Calculation
# =====================================
df["Cost"] = df["Sales"] * 0.6     # 60% cost assumption
df["Profit"] = df["Sales"] - df["Cost"]

# =====================================
# STEP 4: Aggregations
# =====================================

# Monthly Summary
monthly_summary = df.groupby("Month", as_index=False).agg({
    "Sales": "sum",
    "Profit": "sum"
})

# Product Performance
product_summary = df.groupby("Product", as_index=False).agg({
    "Sales": "sum",
    "Profit": "sum"
})

# Region Performance
region_summary = df.groupby("Region", as_index=False).agg({
    "Sales": "sum",
    "Profit": "sum"
})

# =====================================
# STEP 5: Month-on-Month Growth
# =====================================
monthly_summary["Sales_Growth"] = monthly_summary["Sales"].pct_change() * 100

# =====================================
# STEP 6: Top Performing Product
# =====================================
top_product = product_summary.sort_values("Sales", ascending=False).head(1)

# =====================================
# STEP 7: Pivot Table (Dashboard Ready)
# =====================================
pivot_table = pd.pivot_table(
    df,
    values="Sales",
    index="Month",
    columns="Product",
    aggfunc="sum"
)

# =====================================
# STEP 8: Export CSV Files
# =====================================
df.to_csv("sales_raw_data.csv", index=False)
monthly_summary.to_csv("monthly_summary.csv", index=False)
product_summary.to_csv("product_summary.csv", index=False)
region_summary.to_csv("region_summary.csv", index=False)
top_product.to_csv("top_product.csv", index=False)
pivot_table.to_csv("sales_pivot_table.csv")

print("✅ Enhanced sales analysis files created successfully!")
