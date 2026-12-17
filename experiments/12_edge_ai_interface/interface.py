
import numpy as np
import joblib
import json
from scipy.stats import kurtosis

# Load saved model and metadata
model = joblib.load("results/bearing_fault_model.joblib")

with open("results/model_metadata.json", "r") as file:
    metadata = json.load(file)

feature_columns = metadata["features"]
labels = {0: "Normal", 1: "Inner_Race_Fault"}

WINDOW_SIZE = 1000


def extract_features(signal):
    signal = np.asarray(signal, dtype=float)

    if len(signal) != WINDOW_SIZE:
        raise ValueError("Signal must contain exactly 1000 samples.")

    if not np.all(np.isfinite(signal)):
        raise ValueError("Signal contains invalid values.")

    mean = np.mean(signal)
    std = np.std(signal)
    rms = np.sqrt(np.mean(signal ** 2))
    peak = np.max(np.abs(signal))
    peak_to_peak = np.ptp(signal)
    crest_factor = peak / rms if rms != 0 else 0
    kurt = kurtosis(signal, fisher=False)

    return [[
        mean,
        std,
        rms,
        peak,
        peak_to_peak,
        crest_factor,
        kurt
    ]]


def predict_bearing_condition(signal):
    features = extract_features(signal)

    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]

    print("Predicted condition:", labels[prediction])
    print("Normal probability:", round(probabilities[0], 4))
    print("Fault probability:", round(probabilities[1], 4))

    return labels[prediction]


