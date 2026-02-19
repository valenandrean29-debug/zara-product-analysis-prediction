import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("zara clothes cleaned.csv")

total_sales_by_promotion = df.groupby("Promotion")["Sales Volume"].sum()

plt.figure(figsize=(8, 6))
plt.grid(True, linestyle='--', alpha=0.6)
plt.bar(total_sales_by_promotion.index, total_sales_by_promotion.values)
plt.xticks(total_sales_by_promotion.index, ["No Promotion", "Promotion"])
plt.title("Total Sales by Promotion")
plt.xlabel("Promotion")
plt.ylabel("Total Sales")
plt.show()

total_sales_by_seasonal = df.groupby("Seasonal")["Sales Volume"].sum()

plt.figure(figsize=(8, 6))
plt.grid(True, linestyle='--', alpha=0.6)
plt.bar(total_sales_by_seasonal.index, total_sales_by_seasonal.values)
plt.xticks(total_sales_by_seasonal.index, ["No Seasonal", "Seasonal"])
plt.title("Total Sales by Seasonal")
plt.xlabel("Seasonal")
plt.ylabel("Total Sales")
plt.show()  