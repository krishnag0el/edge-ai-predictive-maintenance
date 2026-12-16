
import os
import numpy as np
import pandas as pd

from scipy.io import loadmat
from scipy.stats import kurtosis

# Experiment settings
fs = 12000
window_size = 1000

# Dataset recordings
recordings = [
    ("98", "Normal", 0, 1),
    ("99", "Normal", 0, 2),
    ("100", "Normal", 0, 3),
    ("106", "Inner_Race_Fault", 1, 1),
    ("107", "Inner_Race_Fault", 1, 2),
    ("108", "Inner_Race_Fault", 1, 3)
]

def calculate_features(signal):

    rms = np.sqrt(np.mean(signal ** 2))
    peak = np.max(np.abs(signal))

    return {
        "Mean": np.mean(signal),
        "Standard_Deviation": np.std(signal),
        "RMS": rms,
        "Peak_Amplitude": peak,
        "Peak_to_Peak": np.ptp(signal),
        "Crest_Factor": peak / rms if rms != 0 else 0,
        "Kurtosis": kurtosis(signal, fisher=False)
    }


# Store all extracted feature rows
all_features = []

for file_id, condition, label, load in recordings:

    filename = file_id + ".mat"

    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        continue

    data = loadmat(filename)

    variable_name = f"X{int(file_id):03d}_DE_time"

    if variable_name not in data:
        print(f"Signal not found: {variable_name}")
        continue

    vibration = data[variable_name].flatten()

    # Number of complete windows
    number_of_windows = len(vibration) // window_size

    for i in range(number_of_windows):

        start = i * window_size
        end = start + window_size

        window = vibration[start:end]

        features = calculate_features(window)

        features["Recording"] = filename
        features["Window_Index"] = i
        features["Load_HP"] = load
        features["Condition"] = condition
        features["Label"] = label

        all_features.append(features)

    print(
        f"{filename}: {number_of_windows} windows processed"
    )


# Create the final dataset
dataset = pd.DataFrame(all_features)

if dataset.empty:
    raise ValueError("No data extracted. Check dataset files and paths.")

# Arrange columns
columns = [
    "Recording",
    "Window_Index",
    "Load_HP",
    "Condition",
    "Label",
    "Mean",
    "Standard_Deviation",
    "RMS",
    "Peak_Amplitude",
    "Peak_to_Peak",
    "Crest_Factor",
    "Kurtosis"
]

dataset = dataset[columns]

# Save dataset
os.makedirs("results", exist_ok=True)

dataset.to_csv(
    "results/bearing_feature_dataset.csv",
    index=False
)

print("\nEXP-09 completed successfully!")
print("Total windows:", len(dataset))

print("\nClass distribution:")
print(dataset["Condition"].value_counts())

print("\nDataset preview:")
print(dataset.head())

print("\nDataset saved successfully.")
