# -------------------------------
# Step 1: Libraries Import
# -------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# Step 2: Data Import
# -------------------------------
# Hum CSV file use kar rahe hain
data = pd.read_csv("sales_data.csv")  # CSV file pehle create ho chuki honi chahiye

print("Data Imported Successfully\n")
print(data.head())  # Pehli 5 rows show karo

# -------------------------------
# Step 3: Data Cleaning
# -------------------------------
# Check missing values
print("\nMissing Values Check:")
print(data.isnull().sum())

# Agar missing values ho toh fill ya drop karo
data.dropna(inplace=True)

# Sales column integer mai convert karo
data['Sales'] = data['Sales'].astype(int)

print("\nData after cleaning:")
print(data.info())

# -------------------------------
# Step 4: Data Analysis
# -------------------------------
print("\nBasic Statistics:")
print(data.describe())

# Max & Min Sales
max_sale = data['Sales'].max()
min_sale = data['Sales'].min()
avg_sale = data['Sales'].mean()

print(f"\nMaximum Sale: {max_sale}")
print(f"Minimum Sale: {min_sale}")
print(f"Average Sale: {avg_sale:.2f}")

# -------------------------------
# Step 5: Data Visualization
# -------------------------------
# 5.1 Bar Chart
plt.figure(figsize=(10,6))
colors = ['green' if s==max_sale else 'red' if s==min_sale else 'skyblue' for s in data['Sales']]
bars = plt.bar(data['Month'], data['Sales'], color=colors, edgecolor='black')

# Value labels
for bar, value in zip(bars, data['Sales']):
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval+50, value, ha='center', fontsize=10)

# Average line
plt.axhline(avg_sale, color='orange', linestyle='--', linewidth=2, label=f'Average Sale: {avg_sale:.0f}')
plt.title("📊 Monthly Sales Bar Chart")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.legend()
plt.tight_layout()
plt.show()

# 5.2 Pie Chart
explode = [0.1 if s==max_sale else 0 for s in data['Sales']]
plt.figure(figsize=(8,8))
plt.pie(data['Sales'], labels=data['Month'], autopct="%1.1f%%", startangle=140,
        explode=explode, shadow=True, colors=sns.color_palette("pastel"), textprops={'fontsize':12})
plt.title("📈 Sales Percentage by Month")
plt.tight_layout()
plt.show()

# 5.3 Line Chart
plt.figure(figsize=(10,6))
plt.plot(data['Month'], data['Sales'], marker='o', linestyle='-', color='blue', linewidth=2)
plt.title("📉 Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True, linestyle='--', alpha=0.5)

# Max & Min annotations
max_index = data['Sales'].idxmax()
min_index = data['Sales'].idxmin()
plt.annotate(f'Max: {max_sale}', xy=(max_index, max_sale), xytext=(max_index, max_sale+200),
             arrowprops=dict(facecolor='green', shrink=0.05))
plt.annotate(f'Min: {min_sale}', xy=(min_index, min_sale), xytext=(min_index, min_sale-300),
             arrowprops=dict(facecolor='red', shrink=0.05))
plt.tight_layout()
plt.show()

# -------------------------------
# Step 6: Insights / Reporting
# -------------------------------
print("\n📌 Insights:")
print(f"- Month with Highest Sale: {data.loc[data['Sales'].idxmax(),'Month']}")
print(f"- Month with Lowest Sale: {data.loc[data['Sales'].idxmin(),'Month']}")
print(f"- Average Monthly Sale: {avg_sale:.2f}")
