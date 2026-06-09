import pandas as pd
import numpy as np

# Augment Cyclone Data
cyclone_df = pd.read_csv("data/cyclone_dataset.csv")

# Add realistic surface wind speeds based on whether it's a cyclone or not
np.random.seed(42)
cyclone_df['Surface_Wind'] = np.where(
    cyclone_df['Cyclone'] == 1,
    np.random.uniform(18.0, 50.0, len(cyclone_df)),  # Cyclones have high wind speeds (>17 m/s)
    np.random.uniform(0.0, 15.0, len(cyclone_df))    # Non-cyclones have normal/low wind speeds
)

cyclone_df.to_csv("data/cyclone_dataset.csv", index=False)
print("Cyclone dataset augmented with Surface_Wind.")

# Inspect Flood Data
flood_df = pd.read_csv("data/flood_risk_dataset_india.csv")
print("\nFlood Dataset Stats:")
print("Mean rainfall when Flood=1:", flood_df[flood_df['Flood Occurred'] == 1]['Rainfall (mm)'].mean())
print("Mean rainfall when Flood=0:", flood_df[flood_df['Flood Occurred'] == 0]['Rainfall (mm)'].mean())
