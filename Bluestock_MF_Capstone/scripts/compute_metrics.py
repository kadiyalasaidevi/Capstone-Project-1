import pandas as pd
import glob
import os

# data/processed lo unna first csv file ni theesuko
files = glob.glob("data/processed/*.csv")
print("Found files:", files)

df = pd.read_csv(files[0])
print(df.head())
print(df.columns.tolist())
print("Rows:", len(df))
print("Done! Metrics file created successfully")