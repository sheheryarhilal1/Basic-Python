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
    "Product_B": [800, 950, 1200, 1100, 1400, 1600, 2100, 2000, 1800, 2200, 2500, 2700],
    "Sales": [1300, 1600, 1900, 1800, 2000, 2400, 3400, 2900, 2700, 3100, 3900, 4100]
})

# Save CSV (optional)
data.to_csv("expanded_sales_data.csv", index=False)

print("Data Imported Successfully\n")
print(data.head())

# -------------------------------
# Step 2: Data Cleaning
# -------------------------------
data.dropna(inplace=True)
data[['Product_A','Product_B','Sales']] = data[['Product_A','Product_B','Sales']].astype(int)

# -------------------------------
# Step 3: Basic Statistics
# -------------------------------
stats = {}
for col in ['Product_A','Product_B','Sales']:
    stats[col] = {
        'max': data[col].max(),
        'min': data[col].min(),
        'avg': data[col].mean()
    }

# -------------------------------
# Step 4: Create Output Folder for Images
# -------------------------------
os.makedirs("charts", exist_ok=True)

# -------------------------------
# 4.1 Side-by-Side Bar Chart (All 3)
# -------------------------------
plt.figure(figsize=(12,6))
bar_width = 0.25
index = np.arange(len(data['Month']))

plt.bar(index, data['Product_A'], bar_width, label='Product A', color='skyblue', edgecolor='black')
plt.bar(index + bar_width, data['Product_B'], bar_width, label='Product B', color='salmon', edgecolor='black')
plt.bar(index + 2*bar_width, data['Sales'], bar_width, label='Total Sales', color='lightgreen', edgecolor='black')

plt.xticks(index + bar_width, data['Month'], rotation=45)
plt.ylabel("Sales")
plt.title("📊 Monthly Sales Comparison (A, B & Total)")
plt.legend()
plt.tight_layout()
plt.savefig("charts/monthly_sales_comparison_all.png")
plt.show()

# -------------------------------
# 4.2 Line Chart with All 3
# -------------------------------
plt.figure(figsize=(12,6))
plt.plot(data['Month'], data['Product_A'], marker='o', linestyle='-', color='blue', label='Product A', linewidth=2)
plt.plot(data['Month'], data['Product_B'], marker='s', linestyle='--', color='red', label='Product B', linewidth=2)
plt.plot(data['Month'], data['Sales'], marker='^', linestyle='-.', color='green', label='Total Sales', linewidth=2)
plt.title("📉 Monthly Sales Trend Comparison")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.savefig("charts/monthly_sales_trend_all.png")
plt.show()

# -------------------------------
# 4.3 Pie Chart (Total Sales Share)
# -------------------------------
total_sales = data[['Product_A','Product_B','Sales']].sum()
plt.figure(figsize=(8,8))
plt.pie(total_sales, labels=total_sales.index, autopct='%1.1f%%', colors=sns.color_palette("pastel"), startangle=90, shadow=True)
plt.title("📈 Total Sales Share by Product & Total")
plt.tight_layout()
plt.savefig("charts/total_sales_share_all.png")
plt.show()

# -------------------------------
# Step 5: Insights
# -------------------------------
print("\n📌 Insights:")
for col in ['Product_A','Product_B','Sales']:
    print(f"- Month with Highest Sale ({col}): {data.loc[data[col].idxmax(),'Month']}")
    print(f"- Month with Lowest Sale ({col}): {data.loc[data[col].idxmin(),'Month']}")
    print(f"- Average Monthly Sale ({col}): {stats[col]['avg']:.2f}\n")

print("✅ All charts saved in 'charts/' folder.")
