import pandas as pd

# Step 1: Raw data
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
    "Sales": [1200,1500,1100,1300,1600,1250,1400,1700,1350,1500,1800,1450,
              1550,2000,1600,1650,2100,1700]
}

df = pd.DataFrame(data)

# Step 2: Month order
month_order = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12
}
df["Month_Num"] = df["Month"].map(month_order)

# Step 3: Aggregations
monthly_sales = df.groupby("Month", as_index=False)["Sales"].sum()
product_sales = df.groupby("Product", as_index=False)["Sales"].sum()
region_sales = df.groupby("Region", as_index=False)["Sales"].sum()

# Step 4: Save CSVs
df.to_csv("sample_sales_dashboard.csv", index=False)
monthly_sales.to_csv("monthly_sales.csv", index=False)
product_sales.to_csv("product_sales.csv", index=False)
region_sales.to_csv("region_sales.csv", index=False)

print("✅ All CSV files created successfully!")
