import pandas as pd

# -------------------------------
# STEP 1: Sample Sales Data
# -------------------------------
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

# -------------------------------
# STEP 2: Add Month Number for Correct Sorting
# -------------------------------
month_order = {
    "January": 1, "February": 2, "March": 3, "April": 4,
    "May": 5, "June": 6, "July": 7, "August": 8,
    "September": 9, "October": 10, "November": 11, "December": 12
}

df["Month_Num"] = df["Month"].map(month_order)

# -------------------------------
# STEP 3: Save to CSV
# -------------------------------
df.to_csv("sample_sales_dashboard.csv", index=False)

print("CSV file 'sample_sales_dashboard.csv' created successfully!")
print("\nSample Data:\n")
print(df)
