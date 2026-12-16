# EXP-09: Window-Based Feature Dataset Creation

## 1. Overview

This experiment focuses on creating a structured machine-learning dataset from bearing vibration signals.

In EXP-08, normal and inner-race faulty bearing signals were analysed using time-domain and frequency-domain techniques. Seven statistical features were extracted from each selected vibration window.

However, one feature row per recording is not sufficient for machine-learning model training.

Therefore, in EXP-09, longer vibration recordings are divided into smaller windows. Seven statistical features are extracted from each window and combined into a labelled dataset.

The resulting dataset will be used in subsequent experiments for bearing-condition classification.

**Experiment Status:** Completed

---

## 2. Objectives

The main objectives of EXP-09 are:

- Load multiple normal and faulty bearing vibration recordings.
- Divide each vibration signal into smaller fixed-size windows.
- Extract statistical features from every window.
- Assign condition labels to each window.
- Preserve the original recording information.
- Combine all extracted features into a single dataset.
- Export the dataset as a CSV file for machine-learning experiments.

---

## 3. Dataset Information

The experiment uses the Case Western Reserve University (CWRU) Bearing Dataset.

Six Drive End vibration recordings are used.

### Dataset Recordings

| File | Bearing Condition | Fault Diameter | Motor Load |
|---|---|---|---|
| 98.mat | Normal | No seeded fault | 1 HP |
| 99.mat | Normal | No seeded fault | 2 HP |
| 100.mat | Normal | No seeded fault | 3 HP |
| 106.mat | Inner-Race Fault | 0.007 inch | 1 HP |
| 107.mat | Inner-Race Fault | 0.007 inch | 2 HP |
| 108.mat | Inner-Race Fault | 0.007 inch | 3 HP |

### Signals Used

Drive End vibration signals are extracted from the MATLAB files.

The variable names follow this pattern:

- `X098_DE_time`
- `X099_DE_time`
- `X100_DE_time`
- `X106_DE_time`
- `X107_DE_time`
- `X108_DE_time`

**Sampling frequency:** 12,000 Hz

The raw `.mat` dataset files are not stored in this repository.

---

## 4. Tools and Libraries

The experiment is implemented using Python.

| Library | Purpose |
|---|---|
| NumPy | Numerical calculations |
| Pandas | Dataset creation and CSV export |
| SciPy | Loading MATLAB files and calculating kurtosis |

---

## 5. Methodology

### 5.1 Loading Vibration Signals

The six MATLAB recordings are loaded using SciPy's `loadmat()` function.

The corresponding Drive End vibration variables are extracted and converted into one-dimensional NumPy arrays.

Each recording is assigned:

- A condition name.
- A numerical class label.
- Its operating load.
- Its original recording filename.

### 5.2 Window Segmentation

Each vibration recording is divided into fixed-size windows.

**Window size:** 1,000 samples

**Sampling frequency:** 12,000 Hz

The duration of each window is:

\[
T = \frac{N}{f_s}
\]

Where:

- \(N\) = Number of samples per window
- \(f_s\) = Sampling frequency

For this experiment:

\[
T = \frac{1000}{12000}
\]

\[
T \approx 0.0833\text{ seconds}
\]

Therefore, each window represents approximately 83.3 milliseconds of vibration data.

Non-overlapping windows are used. Any remaining samples that do not form a complete window are discarded.

### 5.3 Feature Extraction

Seven statistical features are calculated from every vibration window.

The same feature extraction function is applied to both normal and faulty recordings.

#### 1. Mean

Measures the average signal amplitude.

\[
Mean = \frac{1}{N}\sum_{i=1}^{N}x_i
\]

#### 2. Standard Deviation

Measures the variation of vibration amplitudes around the mean.

\[
\sigma = \sqrt{\frac{1}{N}\sum_{i=1}^{N}(x_i-\bar{x})^2}
\]

#### 3. Root Mean Square (RMS)

Represents the effective vibration amplitude.

\[
RMS = \sqrt{\frac{1}{N}\sum_{i=1}^{N}x_i^2}
\]

#### 4. Peak Amplitude

Represents the maximum absolute signal amplitude.

\[
Peak = \max(|x_i|)
\]

#### 5. Peak-to-Peak Amplitude

Measures the difference between the maximum and minimum signal values.

\[
P2P = \max(x_i)-\min(x_i)
\]

#### 6. Crest Factor

Represents the ratio of peak amplitude to RMS.

\[
CF = \frac{Peak}{RMS}
\]

#### 7. Kurtosis

Measures the tail characteristics of the signal amplitude distribution and can help identify impulsive vibration behaviour.

Kurtosis is calculated using SciPy with:

`kurtosis(signal, fisher=False)`

This returns Pearson kurtosis.

---

## 6. Dataset Labelling

Each window is assigned a condition and numerical label.

| Condition | Label |
|---|---:|
| Normal | 0 |
| Inner_Race_Fault | 1 |

The dataset also preserves the original recording filename and operating load.

This information is important for traceability and proper model evaluation.

---

## 7. Dataset Generation

After feature extraction, all window-level feature records are combined into a single Pandas DataFrame.

The final dataset contains the following columns:

| Column | Description |
|---|---|
| Recording | Original MATLAB recording filename |
| Window_Index | Window number within the recording |
| Load_HP | Motor operating load |
| Condition | Bearing condition |
| Label | Numerical class label |
| Mean | Mean vibration amplitude |
| Standard_Deviation | Signal standard deviation |
| RMS | Root mean square |
| Peak_Amplitude | Maximum absolute amplitude |
| Peak_to_Peak | Peak-to-peak amplitude |
| Crest_Factor | Peak-to-RMS ratio |
| Kurtosis | Pearson kurtosis |

The final dataset contains 13 columns: five metadata and label columns, and seven numerical feature columns.

---

## 8. Experimental Results

The feature extraction process completed successfully for all six recordings.

### Windows Extracted Per Recording

| Recording | Condition | Windows Processed |
|---|---|---:|
| 98.mat | Normal | 483 |
| 99.mat | Normal | 485 |
| 100.mat | Normal | 485 |
| 106.mat | Inner-Race Fault | 121 |
| 107.mat | Inner-Race Fault | 122 |
| 108.mat | Inner-Race Fault | 122 |
| **Total** | | **1,818** |

### Class Distribution

| Bearing Condition | Number of Windows |
|---|---:|
| Normal | 1,453 |
| Inner-Race Fault | 365 |
| **Total** | **1,818** |

### Class Distribution Observation

The generated dataset contains more normal windows than faulty windows.

Approximately:

- Normal windows: 79.9%
- Inner-race fault windows: 20.1%

This class imbalance is caused mainly by the different recording lengths in the selected CWRU files.

The imbalance should be considered during machine-learning model training and evaluation.

---

## 9. Generated Dataset File

The final dataset is exported as:

`bearing_feature_dataset.csv`

The CSV file contains:

- 1,818 rows
- 13 columns
- Seven extracted statistical features
- Two bearing-condition classes
- Original recording information
- Operating load information

The dataset is generated using:

```python
dataset.to_csv(
    "results/bearing_feature_dataset.csv",
    index=False
)
```

The generated CSV file is stored in the `results/` directory.

---

## 10. Important Data Leakage Consideration

Each recording is divided into multiple windows.

Windows originating from the same recording share the same recording conditions and may have similar signal characteristics.

Therefore, randomly distributing individual windows between training and testing datasets can cause data leakage and produce overly optimistic evaluation results.

The original `Recording` column is preserved so that future experiments can separate complete recordings during model training and testing.

Recording-wise data separation will be used in the machine-learning evaluation stage.

---

## 11. Limitations

- Only six CWRU recordings are used.
- The dataset contains only normal and inner-race fault conditions.
- Only seven time-domain statistical features are extracted.
- Non-overlapping windows of 1,000 samples are used.
- The number of normal windows is higher than the number of faulty windows.
- Multiple windows from the same recording are not fully independent observations.
- The dataset represents controlled laboratory bearing conditions and may not directly represent every industrial operating environment.

---

## 12. Conclusion

In EXP-09, a window-based vibration feature dataset was successfully created using six recordings from the CWRU Bearing Dataset.

Each recording was divided into non-overlapping windows of 1,000 samples, corresponding to approximately 83.3 milliseconds of vibration data.

Seven statistical features were extracted from every window and assigned to either the normal or inner-race faulty bearing class.

A total of 1,818 feature windows were generated:

- 1,453 normal windows.
- 365 inner-race fault windows.

The resulting `bearing_feature_dataset.csv` contains the extracted features, class labels, recording names and operating load information.

This dataset establishes the foundation for machine-learning-based bearing-condition classification.

---

## 13. Next Experiment

**EXP-10: Machine Learning Model Training and Comparison**

The next experiment will focus on:

- Loading the generated feature dataset.
- Separating numerical features and target labels.
- Splitting data using recording-wise separation.
- Training Decision Tree, Random Forest and Support Vector Machine models.
- Comparing model performance using accuracy, precision, recall and F1-score.
- Generating confusion matrices and classification reports.

The objective is to identify a suitable machine-learning model for normal and inner-race faulty bearing classification.

---

**Project:** Bearing Fault Detection Using Machine Learning and Edge AI

**Dataset:** CWRU Bearing Data Center

**Experiment:** EXP-09

**Status:** Completed
