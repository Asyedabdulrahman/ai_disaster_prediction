import pandas as pd
import joblib
from utils import prepare_cyclone_features, get_live_weather

cyclone_model = joblib.load("models/cyclone_model.pkl")
weather = get_live_weather("Chennai")
if weather:
    features = prepare_cyclone_features(weather, cyclone_model)
    print("Features fed to model:")
    print(features)
    prob = cyclone_model.predict_proba(features)[0][1]
    print(f"Prediction probability: {prob}")
else:
    print("Could not fetch weather")
