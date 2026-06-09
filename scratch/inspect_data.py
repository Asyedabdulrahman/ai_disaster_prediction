import pandas as pd
df = pd.read_csv("data/cyclone_dataset.csv")
print("Dataset size:", len(df))
print("Cyclone value counts:")
print(df['Cyclone'].value_counts())
print("\nMean feature values for Cyclone=1:")
print(df[df['Cyclone'] == 1].mean())
print("\nMean feature values for Cyclone=0:")
print(df[df['Cyclone'] == 0].mean())
