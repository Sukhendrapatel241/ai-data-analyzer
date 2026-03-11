import pandas as pd

df = pd.read_csv("dataset.csv")

print("Dataset Preview")
print(df.head())

print("\nSummary Statistics")
print(df.describe())