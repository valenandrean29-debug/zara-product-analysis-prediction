import pandas as pd 
import matplotlib.pyplot as plt
import os
import numpy as np 
df = pd.read_csv("zara clothes.csv", sep=';')
print("=================5 baris pertama=================")
print(df.head())
print("=================5 baris pertama transpose=================")
print(df.head().T)
print("=================info=================")
print(df.info())
print("=================shape=================")
print(df.shape)
print("=================columns=================")
print(df.columns)
print("=================describe=================")
print(df.describe())
print("=================null sum=================")
print(df.isnull().sum())
print("=================duplicated sum=================")
print(df.duplicated().sum())

print("=================drop null=================" )
df = df[~df["name"].isnull() & ~df["description"].isnull()]

df["name"] = df["name"].str.lower()
print(df.head())   

df["Promotion"] = np.where(df["Promotion"] == "Yes", 1, 0)
df["Seasonal"] = np.where(df["Seasonal"] == "Yes", 1, 0)

columns_to_drop = ['Product ID', 'url', 'sku', 'scraped_at']
df.drop(columns=columns_to_drop, inplace=True, errors='ignore')
print(df.columns)

if df['currency'].nunique() == 1:
    df.drop(columns=['currency'], inplace=True)

df["Product Category"] = df["Product Category"].str.lower() 
df["terms"] = df["terms"].str.lower() 
df["section"] = df["section"].str.lower() 
df["Product Position"] = df["Product Position"].str.lower() 
df["brand"] = df["brand"].str.lower()   

# ... inside your eda.py script ...

print("=================Remove Price Outliers (IQR Method)=================")
Q1 = df['price'].quantile(0.25)
Q3 = df['price'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Filter out outliers
df = df[(df['price'] >= lower_bound) & (df['price'] <= upper_bound)]

print("=== final data eda ====")
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())
print(df["Product Position"])
print(df["terms"])
print(df["brand"])
print(df["section"])
print(df["Product Category"])
print(df["name"])
print(df["description"])
    


     