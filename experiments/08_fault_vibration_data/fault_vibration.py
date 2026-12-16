import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import loadmat
print("98.mat:", os.path.exists("98.mat"))
print("106.mat:", os.path.exists("106.mat"))
fault_data = loadmat("106.mat")
print(fault_data.keys())
for key in fault_data.keys():
  if key.startswith("X106"):
    print(key)
fault_vibration = fault_data["X106_DE_time"].flatten()
print("Signal loaded successfully.")
print("Number of samples:", len(fault_vibration))

print("Faulty Signal Statistics")
print("------------------")
print("Number of samples:", len(fault_vibration))
print("Minimum:", fault_vibration.min())
print("Maximum:", fault_vibration.max())
print("Mean:", fault_vibration.mean())
print("Standard deviation:", fault_vibration.std())

fs=12000
fault_window=fault_vibration[:10000]
fault_time = np.arange(len(fault_window)) / fs

plt.figure(figsize=(12, 4))

plt.plot(fault_time, fault_window)

plt.xlabel("Time (seconds)")
plt.ylabel("Amplitude")

plt.title(
    "Faulty Bearing Vibration - Drive End"
)

plt.grid()
plt.tight_layout()

plt.savefig(
    "fault_raw_vibration.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

N = len(fault_window)
X_fault = np.fft.fft(fault_window)
fault_magnitude = np.abs(X_fault) / N
fault_magnitude = fault_magnitude[:N // 2]
fault_magnitude[1:] = 2 * fault_magnitude[1:]
fault_frequencies = np.fft.fftfreq(N,1 / fs)
fault_frequencies = fault_frequencies[:N // 2]

print("Fault FFT calculated successfully.")
print("Maximum frequency:", fault_frequencies[-1], "Hz")


plt.figure(figsize=(12, 5))

plt.plot(
    fault_frequencies,
    fault_magnitude
)

plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")

plt.title(
    "FFT of Faulty Bearing Vibration - Drive End"
)

plt.grid()
plt.tight_layout()

plt.savefig(
    "fault_fft_spectrum.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

plt.figure(figsize=(12, 5))

plt.plot(
    fault_frequencies,
    fault_magnitude
)
plt.xlim(0, 300)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")

plt.title(
    "FFT of Faulty Bearing Vibration - Drive End"
)

plt.grid()
plt.tight_layout()

plt.savefig(
    "fault_low_frequency_spectrum.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

normal_data = loadmat("98.mat")
normal_vibration = normal_data["X098_DE_time"].flatten()
normal_window = normal_vibration[:10000]
N_normal = len(normal_window)
X_normal = np.fft.fft(normal_window)
normal_magnitude = np.abs(X_normal) / N_normal
normal_magnitude = normal_magnitude[:N_normal // 2]
normal_magnitude[1:] = 2 * normal_magnitude[1:]
normal_frequencies = np.fft.fftfreq(N_normal,1 / fs)
normal_frequencies = normal_frequencies[:N_normal // 2]

plt.figure(figsize=(12, 5))
plt.plot(
    normal_frequencies,
    normal_magnitude,
    label="Normal Bearing"
)
plt.plot(
    fault_frequencies,
    fault_magnitude,
    label="Inner-Race Fault"
)
plt.xlim(0, 300)
plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.title("Normal vs Faulty Bearing FFT Comparison")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(
    "normal_vs_fault_fft.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

from scipy.signal import find_peaks
import pandas as pd

peaks, properties = find_peaks(
    fault_magnitude,
    prominence=0.001
)

peak_frequencies = fault_frequencies[peaks]
peak_amplitudes = fault_magnitude[peaks]
mask = peak_frequencies <= 300
peak_frequencies = peak_frequencies[mask]
peak_amplitudes = peak_amplitudes[mask]
order = np.argsort(peak_amplitudes)[::-1]
peak_frequencies = peak_frequencies[order]
peak_amplitudes = peak_amplitudes[order]

num_peaks = min(15, len(peak_frequencies))

peak_table = pd.DataFrame({
    "Rank": range(1, num_peaks + 1),
    "Frequency_Hz": peak_frequencies[:num_peaks],
    "Amplitude": peak_amplitudes[:num_peaks]
})

print("Fault frequency peaks:")
print(peak_table)

peak_table.to_csv(
    "fault_peak_analysis.csv",
    index=False
)

print("Peak analysis saved.")

rpm = 1772

rotational_frequency = rpm / 60

FTF_multiplier = 0.39828
BPFO_multiplier = 3.5848
BPFI_multiplier = 5.4152
BSF_multiplier = 4.7135

FTF = FTF_multiplier * rotational_frequency
BPFO = BPFO_multiplier * rotational_frequency
BPFI = BPFI_multiplier * rotational_frequency
BSF = BSF_multiplier * rotational_frequency

print("\nTheoretical Bearing Frequencies")
print("--------------------------------")
print(f"1X  = {rotational_frequency:.2f} Hz")
print(f"FTF = {FTF:.2f} Hz")
print(f"BPFO = {BPFO:.2f} Hz")
print(f"BSF = {BSF:.2f} Hz")
print(f"BPFI = {BPFI:.2f} Hz")

plt.figure(figsize=(12, 5))

plt.plot(
    fault_frequencies,
    fault_magnitude,
    label="Fault FFT"
)

plt.xlim(0, 300)

plt.axvline(
    rotational_frequency,
    linestyle="--",
    label=f"1X = {rotational_frequency:.2f} Hz"
)

plt.axvline(
    FTF,
    linestyle="--",
    label=f"FTF = {FTF:.2f} Hz"
)

plt.axvline(
    BPFO,
    linestyle="--",
    label=f"BPFO = {BPFO:.2f} Hz"
)

plt.axvline(
    BSF,
    linestyle="--",
    label=f"BSF = {BSF:.2f} Hz"
)

plt.axvline(
    BPFI,
    linestyle="--",
    label=f"BPFI = {BPFI:.2f} Hz"
)

plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")

plt.title(
    "Fault Bearing FFT with Theoretical Bearing Frequencies"
)

plt.grid(alpha=0.3)
plt.legend()

plt.tight_layout()

plt.savefig(
    "fault_bearing_frequency_overlay.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

from scipy.stats import kurtosis


def calculate_features(signal):

    mean_value = np.mean(signal)

    standard_deviation = np.std(signal)

    rms_value = np.sqrt(
        np.mean(signal ** 2)
    )

    peak_value = np.max(
        np.abs(signal)
    )

    peak_to_peak = (
        np.max(signal)
        - np.min(signal)
    )

    crest_factor = (
        peak_value / rms_value
    )

    kurtosis_value = kurtosis(
        signal,
        fisher=False
    )

    return {
        "Mean": mean_value,
        "Standard_Deviation": standard_deviation,
        "RMS": rms_value,
        "Peak_Amplitude": peak_value,
        "Peak_to_Peak": peak_to_peak,
        "Crest_Factor": crest_factor,
        "Kurtosis": kurtosis_value
    }


# Calculate features for normal and faulty signals

normal_features = calculate_features(
    normal_window
)

fault_features = calculate_features(
    fault_window
)


# Create comparison table

feature_table = pd.DataFrame([
    {
        "Condition": "Normal",
        **normal_features
    },
    {
        "Condition": "Inner_Race_Fault",
        **fault_features
    }
])


print("\nVibration Feature Comparison")
print("----------------------------")
print(feature_table)

feature_table.to_csv(
    "normal_vs_fault_features.csv",
    index=False
)

fault_feature_table = pd.DataFrame([
    {
        "Condition": "Inner_Race_Fault",
        **fault_features
    }
])

fault_feature_table.to_csv(
    "vibration_features.csv",
    index=False
)


print("\nFeature files saved successfully.")
print("\nEXP-08 ANALYSIS COMPLETED SUCCESSFULLY")
# Normal vs Faulty comparison near BPFI

plt.figure(figsize=(10, 4))

plt.plot(normal_frequencies, normal_magnitude, label="Normal")
plt.plot(fault_frequencies, fault_magnitude, label="Faulty")

plt.axvline(BPFI, color="red", linestyle="--",
            label=f"BPFI = {BPFI:.2f} Hz")

plt.xlim(BPFI - 10, BPFI + 10)

plt.xlabel("Frequency (Hz)")
plt.ylabel("Amplitude")
plt.title("Normal vs Faulty FFT near BPFI")

plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("bpfi_comparison.png", dpi=300)
plt.show()
