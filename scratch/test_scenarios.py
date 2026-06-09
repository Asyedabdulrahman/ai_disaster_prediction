import pandas as pd
import joblib

cyclone_model = joblib.load("models/cyclone_model.pkl")

# Test scenarios:
# 1. Chennai's values (shows 96% risk)
df1 = pd.DataFrame([[8.203062, 1003, 66, 26.861076]], columns=cyclone_model.feature_names_in_)
print("Scenario 1 (Chennai current):", cyclone_model.predict_proba(df1)[0][1])

# 2. Higher pressure (1015 hPa)
df2 = pd.DataFrame([[8.203062, 1015, 66, 26.861076]], columns=cyclone_model.feature_names_in_)
print("Scenario 2 (High Pressure 1015hPa):", cyclone_model.predict_proba(df2)[0][1])

# 3. Lower wind shear / different parameters
df3 = pd.DataFrame([[25.0, 1012, 55, 24.0]], columns=cyclone_model.feature_names_in_)
print("Scenario 3 (Ideal Calm weather: high shear, high pressure, low temp):", cyclone_model.predict_proba(df3)[0][1])

# 4. Chennai with high pressure
df4 = pd.DataFrame([[18.0, 1012, 60, 26.861076]], columns=cyclone_model.feature_names_in_)
print("Scenario 4 (Chennai with high pressure and high wind shear):", cyclone_model.predict_proba(df4)[0][1])
