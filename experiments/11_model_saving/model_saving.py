
import pandas as pd
import joblib
import json
import os

from sklearn.ensemble import RandomForestClassifier

# Load EXP-09 dataset
df = pd.read_csv("bearing_feature_dataset.csv")

# Input features and target
feature_columns = [
    "Mean",
    "Standard_Deviation",
    "RMS",
    "Peak_Amplitude",
    "Peak_to_Peak",
    "Crest_Factor",
    "Kurtosis"
]

X = df[feature_columns]
y = df["Label"]

# Train final model using all available recordings
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X, y)

# Create output directory
os.makedirs("results", exist_ok=True)

# Save trained model
joblib.dump(model, "results/bearing_fault_model.joblib")

# Save model metadata
metadata = {
    "model_name": "Random Forest",
    "algorithm": "RandomForestClassifier",
    "n_estimators": 100,
    "random_state": 42,
    "classes": {
        "0": "Normal",
        "1": "Inner_Race_Fault"
    },
    "features": feature_columns,
    "training_samples": len(X),
    "dataset": "CWRU Bearing Dataset"
}

with open("results/model_metadata.json", "w") as file:
    json.dump(metadata, file, indent=4)

print("Model training and saving completed!")
print("Training samples:", len(X))
print("Saved model: results/bearing_fault_model.joblib")
print("Saved metadata: results/model_metadata.json")


import joblib
import pandas as pd

# Load saved model
loaded_model = joblib.load(
    "results/bearing_fault_model.joblib"
)

# Test with a sample from the dataset
sample = X.iloc[[0]]

prediction = loaded_model.predict(sample)

labels = {
    0: "Normal",
    1: "Inner_Race_Fault"
}

print("Predicted condition:", labels[prediction[0]])
print("Actual condition:", labels[y.iloc[0]])

# Check prediction probability
probability = loaded_model.predict_proba(sample)

print("Prediction probabilities:", probability)


# Select one sample from each class
normal_sample = X[y == 0].iloc[[0]]
fault_sample = X[y == 1].iloc[[0]]

samples = [
    ("Normal sample", normal_sample),
    ("Fault sample", fault_sample)
]

for name, sample in samples:
    prediction = loaded_model.predict(sample)[0]
    probability = loaded_model.predict_proba(sample)[0]

    print("\n", name)
    print("Predicted:", labels[prediction])
    print("Normal probability:", round(probability[0], 4))
    print("Fault probability:", round(probability[1], 4))
