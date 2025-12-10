import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# -------------------------------
# Step 1: Create Expanded Dataset
# -------------------------------
data = pd.DataFrame({
    "Month": ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"],
    "Product_A": [1200, 1500, 1800, 1700, 2100, 2500, 3500, 3000, 2800, 3200, 4000, 4200],
    "Product_B": [800, 950, 1200, 1100, 1400, 1600, 2100, 2000, 1800, 2200, 2500, 2700]
})

# Save CSV (optional)
data.to_csv("expanded_sales_data.csv", index=False)

print("Data Imported Successfully\n")
print(data.head())

# -------------------------------
# Step 2: Data Cleaning
# -------------------------------
data.dropna(inplace=True)
data[['Product_A','Product_B']] = data[['Product_A','Product_B']].astype(int)

# -------------------------------
# Step 3: Basic Statistics
# -------------------------------
max_A = data['Product_A'].max()
min_A = data['Product_A'].min()
avg_A = data['Product_A'].mean()

max_B = data['Product_B'].max()
min_B = data['Product_B'].min()
avg_B = data['Product_B'].mean()

# -------------------------------
# Step 4: Create Output Folder for Images
# -------------------------------
os.makedirs("charts", exist_ok=True)  # Folder 'charts' me images save hongi

# -------------------------------
# 4.1 Side-by-Side Bar Chart
# -------------------------------
plt.figure(figsize=(12,6))
bar_width = 0.35
index = np.arange(len(data['Month']))

plt.bar(index, data['Product_A'], bar_width, label='Product A', color='skyblue', edgecolor='black')
plt.bar(index + bar_width, data['Product_B'], bar_width, label='Product B', color='salmon', edgecolor='black')

plt.xticks(index + bar_width/2, data['Month'], rotation=45)
plt.ylabel("Sales")
plt.title("📊 Monthly Sales Comparison (Product A vs B)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/monthly_sales_comparison.png")  # Save image
plt.show()

# -------------------------------
# 4.2 Line Chart with Both Products
# -------------------------------
plt.figure(figsize=(12,6))
plt.plot(data['Month'], data['Product_A'], marker='o', linestyle='-', color='blue', label='Product A', linewidth=2)
plt.plot(data['Month'], data['Product_B'], marker='s', linestyle='--', color='red', label='Product B', linewidth=2)
plt.title("📉 Monthly Sales Trend Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("charts/monthly_sales_trend.png")  # Save image
plt.show()

# -------------------------------
# 4.3 Pie Chart (Total Sales Share)
# -------------------------------
total_sales = data[['Product_A','Product_B']].sum()
plt.figure(figsize=(8,8))
plt.pie(total_sales, labels=total_sales.index, autopct='%1.1f%%', colors=sns.color_palette("pastel"), startangle=90, shadow=True)
plt.title("📈 Total Sales Share by Product")
plt.tight_layout()
plt.savefig("charts/total_sales_share.png")  # Save image
plt.show()

# -------------------------------
# Step 5: Insights
# -------------------------------
print("\n📌 Insights:")
print(f"- Month with Highest Sale (Product A): {data.loc[data['Product_A'].idxmax(),'Month']}")
print(f"- Month with Lowest Sale (Product A): {data.loc[data['Product_A'].idxmin(),'Month']}")
print(f"- Month with Highest Sale (Product B): {data.loc[data['Product_B'].idxmax(),'Month']}")
print(f"- Month with Lowest Sale (Product B): {data.loc[data['Product_B'].idxmin(),'Month']}")
print(f"- Average Monthly Sale (Product A): {avg_A:.2f}")
print(f"- Average Monthly Sale (Product B): {avg_B:.2f}")

print("\n✅ All charts saved in 'charts/' folder.")
