import pandas as pd
import os

file_path = r"C:\Users\sarthak\Desktop\SalesData\sales_data_sample.csv"
cleaned_file = r"C:\Users\sarthak\Desktop\SalesData\SalesData_Cleaned_v2.csv"

if not os.path.exists(file_path):
    raise FileNotFoundError(f"File not found: {file_path}")

df = pd.read_csv(file_path, encoding='latin1')

print("Missing values per column:")
print(df.isnull().sum())

for col in df.select_dtypes(include=['float', 'int']):
    df[col] = df[col].fillna(df[col].mean())
for col in df.select_dtypes(include=['object']):
    df[col] = df[col].fillna("Unknown")

df = df.drop_duplicates()

text_columns = ['gender', 'country', 'customer_name', 'product_name']
for col in text_columns:
    if col in df.columns:
        df[col] = df[col].str.title()

for col in df.select_dtypes(include=['object']):
    if 'date' in col.lower():
        df[col] = pd.to_datetime(df[col], errors='coerce')

df.columns = [c.lower().replace(" ", "_") for c in df.columns]

for col in df.select_dtypes(include=['float']):
    df[col] = df[col].astype(int)

df.to_csv(cleaned_file, index=False)
print(f"Sales dataset cleaned and saved successfully as {cleaned_file}!")
