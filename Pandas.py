import pandas as pd
from pathlib import Path

file_path = Path(__file__).with_name("students.csv")

df = pd.read_csv(file_path)

print("Student Data:")
print(df)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isna().sum())

df = df.dropna()
df = df.drop_duplicates()
df = df.rename(columns={"Marks": "Score"})
df.to_csv("cleaned_students.csv", index=False)