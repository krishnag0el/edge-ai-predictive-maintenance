# EXP-08: Fault Vibration Data Analysis and Feature Extraction


## Objective

Analyse a known faulty bearing vibration signal and compare it with the normal bearing baseline from EXP-07.

The purpose of this experiment is to investigate how an inner-race bearing fault affects vibration behaviour in both the time domain and frequency domain.

This experiment also calculates theoretical bearing characteristic frequencies and extracts statistical vibration features that will be used in future machine-learning experiments.

## Dataset

**Dataset:** Case Western Reserve University (CWRU) Bearing Dataset

The raw `.mat` dataset files are not stored in this repository.

### Dataset Files

| File | Bearing Condition | Operating Load |
|---|---|---|
| `98.mat` | Normal bearing | 1 HP |
| `106.mat` | Inner-race fault (0.007 inch) | 1 HP |

### Signals Used

**Normal bearing:**

`X098_DE_time`

**Faulty bearing:**

`X106_DE_time`

**Measurement location:** Drive End (DE)

**Sampling frequency:** 12,000 Hz

The first 10,000 samples from each recording are selected for the time-domain and frequency-domain comparisons. This represents approximately 0.833 seconds of vibration data.

## Tools and Libraries

- Python
- NumPy
- SciPy
- Matplotlib
- Pandas

## Analysis Performed

The experiment includes the following operations:

1. Faulty vibration signal inspection.
2. Basic statistical analysis.
3. Time-domain visualization.
4. Fast Fourier Transform (FFT).
5. Low-frequency spectrum analysis.
6. Normal vs faulty FFT comparison.
7. Dominant frequency peak detection.
8. Theoretical bearing-frequency calculation.
9. Bearing characteristic frequency overlay.
10. Normal vs faulty comparison near BPFI.
11. Time-domain feature extraction.
12. CSV export of analysis results.

## 1. Faulty Vibration Signal

The faulty bearing vibration signal is plotted in the time domain to observe its amplitude variations over time.

![Fault vibration](fault_raw_vibration.png)

Output: `fault_raw_vibration.png`

## 2. Fault FFT Spectrum

FFT is used to convert the faulty bearing vibration signal from the time domain into the frequency domain.

The frequency spectrum helps identify the frequency components present in the vibration signal.

![Fault FFT](fault_fft_spectrum.png)

Output: `fault_fft_spectrum.png`

## 3. Low-Frequency Spectrum

The frequency spectrum is restricted to the 0–300 Hz range to examine the lower-frequency components in greater detail.

![Fault low-frequency spectrum](fault_low_frequency_spectrum.png)

Output: `fault_low_frequency_spectrum.png`

## 4. Normal vs Faulty FFT Comparison

The FFT spectra of the normal and faulty bearing signals are plotted together.

This comparison helps identify differences in their frequency components and amplitudes.

![Normal vs faulty FFT](normal_vs_fault_fft.png)

Output: `normal_vs_fault_fft.png`

## 5. Frequency Peak Analysis

The `find_peaks()` function from SciPy is used to identify prominent frequency peaks in the faulty bearing FFT spectrum.

The detected peaks are filtered to retain frequencies up to 300 Hz, sorted by amplitude, and the 15 highest-amplitude peaks are selected.

The results are stored in:

`fault_peak_analysis.csv`

## 6. Theoretical Bearing Frequency Analysis

The theoretical bearing characteristic frequencies are calculated using the approximate shaft speed of 1772 RPM.

The shaft rotational frequency is:

\[
f_r = \frac{RPM}{60}
\]

\[
f_r = \frac{1772}{60} \approx 29.53\ Hz
\]

The bearing characteristic frequencies are calculated using the following multipliers:

| Frequency | Multiplier | Approximate Value |
|---|---:|---:|
| 1X Rotational Frequency | 1.00000 | 29.53 Hz |
| FTF | 0.39828 | 11.76 Hz |
| BPFO | 3.58480 | 105.87 Hz |
| BPFI | 5.41520 | 159.93 Hz |
| BSF | 4.71350 | 139.20 Hz |

Where:

- **FTF:** Fundamental Train Frequency
- **BPFO:** Ball Pass Frequency Outer Race
- **BPFI:** Ball Pass Frequency Inner Race
- **BSF:** Ball Spin Frequency

These are theoretical estimates based on the selected bearing frequency multipliers and nominal shaft speed.

### Bearing Frequency Overlay

The calculated theoretical frequencies are plotted over the faulty bearing FFT spectrum.

![Bearing frequency overlay](fault_bearing_frequency_overlay.png)

Output: `fault_bearing_frequency_overlay.png`

## 7. Normal vs Faulty Comparison Near BPFI

A focused FFT comparison is performed around the theoretical BPFI frequency of approximately 159.93 Hz.

The comparison covers a 10 Hz range on either side of BPFI.

![BPFI comparison](bpfi_comparison.png)

### Observation

A noticeable peak is observed in the faulty bearing spectrum near approximately 159.6 Hz, close to the theoretical BPFI frequency.

The normal bearing spectrum shows a different amplitude distribution in this region.

This suggests increased vibration activity near the expected inner-race defect frequency.

However, a peak near BPFI alone is not sufficient to confirm a bearing fault. Further analysis using multiple recordings and additional signal-processing techniques would be required.

Output: `bpfi_comparison.png`

## 8. Time-Domain Feature Extraction

Seven statistical features are extracted from both normal and faulty vibration windows.

| Feature | Description |
|---|---|
| Mean | Average signal amplitude |
| Standard Deviation | Measures signal variation |
| RMS | Represents effective vibration amplitude |
| Peak Amplitude | Maximum absolute amplitude |
| Peak-to-Peak | Difference between maximum and minimum amplitude |
| Crest Factor | Ratio of peak amplitude to RMS |
| Kurtosis | Measures the distribution's tail characteristics and sensitivity to impulsive behaviour |

### Feature Equations

**Mean**

\[
Mean = \frac{1}{N}\sum_{i=1}^{N}x_i
\]

**Standard Deviation**

\[
\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\bar{x})^2}
\]

**Root Mean Square**

\[
RMS = \sqrt{\frac{1}{N}\sum_{i=1}^{N}x_i^2}
\]

**Peak Amplitude**

\[
Peak = \max(|x_i|)
\]

**Peak-to-Peak**

\[
P2P = \max(x_i)-\min(x_i)
\]

**Crest Factor**

\[
CF = \frac{Peak}{RMS}
\]

Kurtosis is calculated using SciPy with `fisher=False`, which returns Pearson kurtosis.

### Generated Feature Files

**`normal_vs_fault_features.csv`**

Contains the seven extracted features for both normal and faulty bearing conditions.

**`vibration_features.csv`**

Contains the seven extracted features for the faulty bearing condition.

## 9. Generated Outputs

### Visualization Files

| File | Description |
|---|---|
| `fault_raw_vibration.png` | Faulty bearing time-domain signal |
| `fault_fft_spectrum.png` | Full faulty bearing FFT spectrum |
| `fault_low_frequency_spectrum.png` | FFT spectrum from 0–300 Hz |
| `normal_vs_fault_fft.png` | Normal vs faulty FFT comparison |
| `fault_bearing_frequency_overlay.png` | FFT with theoretical bearing frequencies |
| `bpfi_comparison.png` | Normal vs faulty comparison near BPFI |

### CSV Files

| File | Description |
|---|---|
| `fault_peak_analysis.csv` | Dominant frequency peaks |
| `normal_vs_fault_features.csv` | Normal and faulty feature comparison |
| `vibration_features.csv` | Faulty bearing feature values |

## 10. Results and Observations

The following observations were made:

1. Normal and faulty bearing vibration signals were successfully loaded.
2. Time-domain and frequency-domain visualizations were generated.
3. FFT analysis showed differences in the frequency-amplitude distributions of the two bearing conditions.
4. Dominant frequency peaks were identified in the faulty bearing spectrum.
5. Theoretical bearing characteristic frequencies were calculated using the nominal rotational speed.
6. A noticeable peak was observed near 159.6 Hz in the faulty bearing spectrum, close to the theoretical BPFI frequency of approximately 159.93 Hz.
7. Seven statistical features were extracted from both vibration windows.
8. The analysis results were exported into CSV files for future use.

## 11. Important Limitations

- Only one normal and one faulty recording were used in this experiment.
- Feature extraction was performed on one 10,000-sample window per recording.
- The resulting two-row feature comparison is not sufficient for reliable machine-learning training.
- Theoretical bearing frequencies depend on the assumed shaft speed and bearing geometry.
- Raw FFT analysis does not always reveal bearing fault frequencies clearly.
- The observed peak near BPFI is an indication for further investigation, not definitive proof of fault diagnosis.

## 12. Reproducibility

The analysis code is provided in:

`fault_vibration.py`

The raw CWRU `.mat` dataset files are intentionally excluded from this repository.

To reproduce the experiment:

1. Download the required CWRU dataset files.
2. Place `98.mat` and `106.mat` in the working directory.
3. Install the required Python libraries.
4. Run `fault_vibration.py`.
5. Inspect the generated plots and CSV files.

Required libraries:

```bash
pip install numpy scipy matplotlib pandas
```

## 13. Conclusion

In EXP-08, vibration signal analysis was performed on normal and inner-race faulty bearing recordings from the CWRU dataset.

Time-domain analysis, FFT-based frequency analysis, dominant peak detection, theoretical bearing-frequency calculations and statistical feature extraction were completed.

The focused comparison near BPFI showed a noticeable spectral peak in the faulty bearing signal close to the theoretical inner-race fault frequency.

Seven statistical vibration features were extracted to establish the foundation for machine-learning-based bearing-condition classification.

This experiment completes the signal-analysis and initial feature-extraction stage of the project.

## 14. Next Experiment

**EXP-09: Window-Based Feature Dataset Creation**

The next experiment will focus on:

- Dividing longer vibration recordings into smaller windows.
- Extracting statistical features from each window.
- Assigning labels to normal and faulty vibration windows.
- Combining multiple independent recordings.
- Creating a structured feature dataset for machine-learning model development.

---

**Project:** Bearing Fault Detection Using Machine Learning and Edge AI

**Dataset:** CWRU Bearing Data Center

**Experiment:** EXP-08

**Status:** Completed
