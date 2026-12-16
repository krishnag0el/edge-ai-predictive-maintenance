# EXP-08: Bearing Vibration Signal Analysis and Feature Extraction

## 1. Overview

This experiment focuses on analysing vibration signals from healthy and faulty bearings using time-domain and frequency-domain techniques.

The main objective is to understand how an inner-race bearing fault affects vibration behaviour and to extract important statistical features that can later be used for machine-learning-based fault classification.

This experiment uses the Case Western Reserve University (CWRU) Bearing Data Center dataset.

**Experiment status:** Completed

---

## 2. Objectives

The objectives of EXP-08 are:

- Load healthy and faulty bearing vibration signals.
- Analyse vibration signals in the time domain.
- Convert vibration signals into the frequency domain using Fast Fourier Transform (FFT).
- Compare the frequency spectra of normal and faulty bearings.
- Identify dominant frequency peaks in the faulty bearing signal.
- Calculate theoretical bearing characteristic frequencies.
- Compare the spectrum near the theoretical Ball Pass Frequency Inner Race (BPFI).
- Extract statistical features from vibration signals.
- Save analysis results as CSV files and visualisations as PNG images.

---

## 3. Dataset Information

The experiment uses two vibration recordings from the CWRU bearing dataset.

| Parameter | Normal Bearing | Faulty Bearing |
|---|---|---|
| Dataset file | 98.mat | 106.mat |
| Condition | Normal | Inner-race fault |
| Fault diameter | No seeded fault | 0.007 inch |
| Motor load | 1 HP | 1 HP |
| Sampling frequency | 12,000 Hz | 12,000 Hz |
| Measurement location | Drive End (DE) | Drive End (DE) |

The vibration signals are extracted from the following MATLAB variables:

- Normal: `X098_DE_time`
- Faulty: `X106_DE_time`

The first 10,000 samples from each recording are selected for the signal and FFT analysis.

At a sampling frequency of 12,000 Hz, these 10,000 samples represent approximately 0.833 seconds of vibration data.

---

## 4. Tools and Libraries

The experiment is implemented using Python.

Libraries used:

| Library | Purpose |
|---|---|
| NumPy | Numerical calculations and FFT |
| Matplotlib | Signal and frequency plots |
| SciPy | Loading MATLAB files, peak detection and kurtosis |
| Pandas | Feature tables and CSV exports |

---

## 5. Methodology

### 5.1 Loading Vibration Signals

The MATLAB `.mat` files are loaded using SciPy's `loadmat()` function.

The corresponding drive-end vibration signals are extracted and converted into one-dimensional NumPy arrays.

### 5.2 Signal Statistics

Basic statistical properties are calculated for the faulty vibration signal:

- Number of samples
- Minimum amplitude
- Maximum amplitude
- Mean
- Standard deviation

These values provide an initial understanding of the vibration signal.

### 5.3 Time-Domain Analysis

The first 10,000 samples from the faulty signal are selected.

The time axis is calculated using:

`t = sample_index / sampling_frequency`

The vibration signal is plotted against time to observe its amplitude variations.

The resulting visualisation is saved as:

`fault_raw_vibration.png`

### 5.4 Frequency-Domain Analysis Using FFT

Fast Fourier Transform (FFT) is used to convert the vibration signal from the time domain into the frequency domain.

The FFT magnitude is normalised by the number of samples.

The frequency resolution is:

\[
\Delta f = \frac{f_s}{N}
\]

Where:

- \(f_s\) = Sampling frequency
- \(N\) = Number of samples

For this experiment:

\[
\Delta f = \frac{12000}{10000}=1.2\text{ Hz}
\]

The positive-frequency spectrum is used for analysis.

The following visualisations are generated:

- Full faulty bearing FFT spectrum.
- Low-frequency FFT spectrum from 0 to 300 Hz.

Output files:

- `fault_fft_spectrum.png`
- `fault_low_frequency_spectrum.png`

### 5.5 Normal vs Faulty FFT Comparison

The FFT spectra of the normal and faulty bearing signals are plotted together.

Both signals use the same sampling frequency and number of samples, allowing their frequency spectra to be compared using the same frequency resolution.

This comparison helps identify differences in frequency components and vibration amplitudes between the two bearing conditions.

Output file:

`normal_vs_fault_fft.png`

### 5.6 Dominant Frequency Peak Detection

The SciPy `find_peaks()` function is used to identify prominent peaks in the faulty bearing FFT spectrum.

A prominence threshold of 0.001 is applied.

The detected peaks are:

1. Filtered to retain frequencies up to 300 Hz.
2. Sorted in descending order of amplitude.
3. Limited to the 15 highest-amplitude peaks.

The results are stored in a Pandas DataFrame.

Output file:

`fault_peak_analysis.csv`

### 5.7 Theoretical Bearing Characteristic Frequencies

Bearing characteristic frequencies are calculated using the shaft rotational frequency and bearing frequency multipliers.

The rotational frequency is:

\[
f_r = \frac{RPM}{60}
\]

For this experiment, the nominal shaft speed is taken as 1772 RPM.

\[
f_r = \frac{1772}{60} \approx 29.53\text{ Hz}
\]

The characteristic frequencies are calculated as:

\[
FTF = 0.39828 \times f_r
\]

\[
BPFO = 3.5848 \times f_r
\]

\[
BPFI = 5.4152 \times f_r
\]

\[
BSF = 4.7135 \times f_r
\]

The resulting approximate theoretical frequencies are:

| Frequency | Approximate Value |
|---|---:|
| Shaft rotational frequency (1X) | 29.53 Hz |
| FTF | 11.76 Hz |
| BPFO | 105.87 Hz |
| BPFI | 159.93 Hz |
| BSF | 139.20 Hz |

These values are theoretical estimates based on the selected bearing frequency multipliers and nominal rotational speed.

### 5.8 Bearing Frequency Overlay

The theoretical bearing characteristic frequencies are plotted as vertical reference lines over the faulty bearing FFT spectrum.

The plot includes:

- Shaft rotational frequency (1X)
- Fundamental Train Frequency (FTF)
- Ball Pass Frequency Outer Race (BPFO)
- Ball Spin Frequency (BSF)
- Ball Pass Frequency Inner Race (BPFI)

Output file:

`fault_bearing_frequency_overlay.png`

### 5.9 Normal vs Faulty Comparison Near BPFI

A focused frequency-domain comparison is performed around the theoretical BPFI frequency of approximately 159.93 Hz.

The frequency range is restricted to:

\[
BPFI - 10 \leq f \leq BPFI + 10
\]

The normal and faulty FFT spectra are plotted together.

**Observation:**

The faulty bearing spectrum shows a noticeable peak near 159.6 Hz, close to the theoretical BPFI frequency of approximately 159.93 Hz.

The normal bearing spectrum shows a different amplitude distribution in this region.

This observation suggests increased vibration activity near the expected inner-race defect frequency.

However, a peak near BPFI alone is not sufficient to confirm a bearing fault. Further analysis using multiple recordings and additional signal-processing techniques would be required.

Output file:

`bpfi_comparison.png`

---

## 6. Time-Domain Feature Extraction

Seven statistical features are extracted from each 10,000-sample vibration window.

| Feature | Description |
|---|---|
| Mean | Average signal amplitude |
| Standard Deviation | Measures variation in signal amplitude |
| RMS | Represents the effective vibration amplitude |
| Peak Amplitude | Maximum absolute signal amplitude |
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

**Kurtosis**

Kurtosis is calculated using SciPy's `kurtosis()` function with `fisher=False`, which returns Pearson kurtosis.

The extracted features are saved in two CSV files:

- `normal_vs_fault_features.csv`
- `vibration_features.csv`

The first file contains the feature comparison for both bearing conditions. The second contains the faulty bearing feature values.

---

## 7. Generated Outputs

The experiment generates the following files:

| File | Description |
|---|---|
| `fault_raw_vibration.png` | Faulty bearing time-domain signal |
| `fault_fft_spectrum.png` | Full frequency spectrum |
| `fault_low_frequency_spectrum.png` | Frequency spectrum from 0–300 Hz |
| `normal_vs_fault_fft.png` | Normal vs faulty FFT comparison |
| `fault_peak_analysis.csv` | Dominant faulty signal frequency peaks |
| `fault_bearing_frequency_overlay.png` | FFT with theoretical bearing frequencies |
| `bpfi_comparison.png` | Normal vs faulty spectrum near BPFI |
| `normal_vs_fault_features.csv` | Feature comparison of both conditions |
| `vibration_features.csv` | Faulty bearing feature values |

---

## 8. Results and Observations

The following observations were made during the experiment:

1. The normal and faulty bearing vibration signals were successfully loaded and analysed.
2. FFT analysis provided a frequency-domain representation of the vibration signals.
3. The normal and faulty spectra showed differences in their frequency-amplitude distributions.
4. Dominant frequency peaks in the faulty signal were identified and exported.
5. Theoretical bearing characteristic frequencies were calculated using the nominal shaft speed.
6. A noticeable peak was observed near 159.6 Hz in the faulty signal's BPFI comparison region.
7. Seven time-domain statistical features were successfully extracted from both vibration windows.

The observed spectral differences and extracted features provide a foundation for the next stage of machine-learning-based bearing fault classification.

---

## 9. Conclusion

In EXP-08, vibration signal analysis was performed on normal and inner-race faulty bearing recordings from the CWRU dataset.

Time-domain analysis, FFT-based frequency analysis, dominant peak detection, theoretical bearing frequency calculations and statistical feature extraction were completed.

The focused comparison near BPFI showed a noticeable spectral peak in the faulty bearing signal close to the theoretical inner-race fault frequency.

The seven extracted statistical features provide useful input variables for developing a machine-learning model.

This experiment establishes the signal-analysis and feature-extraction foundation for the next phase of the project.

---

## 10. Limitations

- Only one normal and one faulty recording were used in this experiment.
- Feature extraction was performed on one 10,000-sample window per recording.
- The resulting two-row feature table is not sufficient for reliable machine-learning training.
- The theoretical bearing frequencies depend on the assumed rotational speed and bearing geometry.
- Raw FFT analysis does not always reveal bearing fault frequencies clearly.
- The observed peak near BPFI is an indication for further investigation, not definitive proof of fault diagnosis.

---

## 11. Next Experiment

**EXP-09: Window-Based Feature Dataset Creation**

The next experiment will focus on:

- Dividing longer vibration recordings into smaller windows.
- Extracting statistical features from every window.
- Assigning condition labels to each window.
- Combining multiple normal and faulty recordings.
- Creating a structured dataset for machine-learning model development.

The resulting dataset will be used in subsequent experiments for bearing fault classification.

---

**Project:** Bearing Fault Detection Using Machine Learning and Edge AI  
**Dataset:** Case Western Reserve University (CWRU) Bearing Data Center  
**Experiment:** EXP-08  
**Status:** Completed
