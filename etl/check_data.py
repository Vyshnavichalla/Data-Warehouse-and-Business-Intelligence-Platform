import pandas as pd

df = pd.read_csv("dataset/Europe Sales Records.csv")

print(df.head())
print(df.info())
print(df.isnull().sum())