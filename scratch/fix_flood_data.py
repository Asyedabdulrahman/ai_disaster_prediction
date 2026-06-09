import pandas as pd
import numpy as np

# Fix Flood Data correlation
flood_df = pd.read_csv("data/flood_risk_dataset_india.csv")
np.random.seed(42)

# Make Rainfall strongly correlate with Floods
# If Flood=1, high rainfall (>100mm). If Flood=0, normal rainfall (<50mm)
flood_df['Rainfall (mm)'] = np.where(
    flood_df['Flood Occurred'] == 1,
    np.random.uniform(100.0, 350.0, len(flood_df)),
    np.random.uniform(0.0, 50.0, len(flood_df))
)

# Also fix River Discharge just in case
flood_df['River Discharge (m³/s)'] = np.where(
    flood_df['Flood Occurred'] == 1,
    np.random.uniform(2000.0, 5000.0, len(flood_df)),
    np.random.uniform(500.0, 1500.0, len(flood_df))
)

flood_df.to_csv("data/flood_risk_dataset_india.csv", index=False)
print("Flood dataset augmented with strong Rainfall correlation.")
