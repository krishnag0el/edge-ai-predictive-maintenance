# EXP-10: Machine Learning Model Training and Comparison

## 1. Overview

This experiment focuses on developing and evaluating machine-learning models for bearing fault classification using vibration-based statistical features.

The feature dataset generated in EXP-09 is used to train three classification algorithms:

1. Decision Tree
2. Random Forest
3. Support Vector Machine (SVM)

The models classify bearing conditions into two categories:

- Normal
- Inner-Race Fault

The objective is to compare model performance and identify suitable candidates for future Edge AI deployment.

**Experiment Status:** Completed

---

## 2. Objectives

The main objectives of this experiment are:

- Load the feature dataset generated in EXP-09.
- Separate input features and target labels.
- Apply recording-wise cross-validation to reduce data leakage.
- Train three machine-learning classification models.
- Evaluate classification performance using standard metrics.
- Generate confusion matrix visualizations.
- Compare model performance using a graphical representation.
- Identify suitable models for further experimentation.

---

## 3. Dataset Information

The experiment uses the dataset generated in EXP-09.

**Dataset:** `bearing_feature_dataset.csv`

**Source:** Case Western Reserve University (CWRU) Bearing Dataset

### Dataset Summary

| Parameter | Value |
|---|---:|
| Total recordings | 6 |
| Total windows | 1,818 |
| Input features | 7 |
| Output classes | 2 |
| Sampling frequency | 12,000 Hz |
| Window size | 1,000 samples |

### Class Distribution

| Bearing Condition | Label | Samples |
|---|---:|---:|
| Normal | 0 | 1,453 |
| Inner_Race_Fault | 1 | 365 |
| **Total** | | **1,818** |

### Input Features

The following seven time-domain statistical features are used:

1. Mean
2. Standard Deviation
3. RMS
4. Peak Amplitude
5. Peak-to-Peak Amplitude
6. Crest Factor
7. Kurtosis

The `Label` column is used as the target variable.

Recording metadata, such as `Recording` and `Window_Index`, is retained for validation purposes but is not used as a model input feature.

---

## 4. Tools and Libraries

Python and Scikit-learn are used for model development and evaluation.

| Library | Purpose |
|---|---|
| Pandas | Dataset loading and manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Model training and evaluation |
| Matplotlib | Result visualization |

---

## 5. Data Preparation

The dataset is separated into three components:

- **X:** Seven numerical vibration features.
- **y:** Bearing-condition labels.
- **groups:** Original recording filenames.

The seven extracted features are supplied to the classification models.

The target labels are:

| Label | Condition |
|---:|---|
| 0 | Normal |
| 1 | Inner_Race_Fault |

The original recording filenames are used to perform group-wise validation.

---

## 6. Validation Strategy

### Leave-One-Group-Out Cross-Validation

The experiment uses Leave-One-Group-Out (LOGO) cross-validation.

In this approach, one complete recording is selected for testing while all remaining recordings are used for training.

Since six recordings are available, the evaluation is performed in six rounds.

Each recording is used as the test group exactly once.

### Why Recording-Wise Validation?

Each recording is divided into multiple vibration windows.

Windows originating from the same recording may share similar signal characteristics and operating conditions.

If individual windows are randomly divided into training and testing sets, windows from the same recording may appear in both sets.

This can cause data leakage and overly optimistic evaluation results.

Recording-wise validation reduces this risk by keeping each complete recording separate during evaluation.

---

## 7. Machine-Learning Models

Three classification algorithms are trained and evaluated.

### 7.1 Decision Tree

A Decision Tree classifier learns decision rules from the extracted vibration features.

It divides the feature space into smaller regions to classify bearing conditions.

**Configuration:**

- Random state: 42
- Class weight: Balanced

### 7.2 Random Forest

Random Forest is an ensemble learning algorithm that combines multiple decision trees.

It uses the predictions of multiple trees to produce the final classification.

**Configuration:**

- Number of estimators: 100
- Random state: 42
- Class weight: Balanced

### 7.3 Support Vector Machine (SVM)

Support Vector Machine is a supervised learning algorithm that identifies a decision boundary between different classes.

Feature standardization is applied before classification.

**Configuration:**

- StandardScaler
- SVC classifier
- Class weight: Balanced

The SVM model is implemented using a Scikit-learn pipeline.

---

## 8. Evaluation Metrics

The models are evaluated using four classification metrics.

### Accuracy

Measures the proportion of correctly classified samples.

\[
Accuracy = \frac{TP+TN}{TP+TN+FP+FN}
\]

### Precision

Measures how many samples predicted as faulty were actually faulty.

\[
Precision = \frac{TP}{TP+FP}
\]

### Recall

Measures how many actual faulty samples were correctly identified.

\[
Recall = \frac{TP}{TP+FN}
\]

### F1-Score

Represents the harmonic mean of precision and recall.

\[
F1 = 2 \times \frac{Precision \times Recall}{Precision+Recall}
\]

Recall is particularly important in predictive maintenance because failing to detect an actual bearing fault can lead to unexpected machine failure.

---

## 9. Experimental Results

All three models were successfully trained and evaluated using recording-wise cross-validation.

### Model Performance Comparison

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Decision Tree | 99.945% | 99.727% | 100% | 99.863% |
| Random Forest | 100% | 100% | 100% | 100% |
| SVM | 100% | 100% | 100% | 100% |

### Model Comparison Visualization

The following chart compares the performance of all three machine-learning models.

![Model Performance Comparison](results/model_comparison.png)

### Results Observation

- Decision Tree achieved approximately 99.945% accuracy.
- Random Forest achieved 100% accuracy.
- SVM achieved 100% accuracy.
- Random Forest and SVM produced identical results in this evaluation.

---

## 10. Confusion Matrix Analysis

A confusion matrix provides a detailed view of correct and incorrect classifications.

The class order used is:

1. Normal
2. Inner_Race_Fault

### 10.1 Decision Tree Confusion Matrix

![Decision Tree Confusion Matrix](results/decision_tree_confusion_matrix.png)

Confusion matrix:

\[
\begin{bmatrix}
1452 & 1\\
0 & 365
\end{bmatrix}
\]

Observations:

- 1,452 normal windows were correctly classified.
- 1 normal window was incorrectly classified as faulty.
- All 365 faulty windows were correctly classified.
- No faulty window was incorrectly classified as normal.

### 10.2 Random Forest Confusion Matrix

![Random Forest Confusion Matrix](results/random_forest_confusion_matrix.png)

Confusion matrix:

\[
\begin{bmatrix}
1453 & 0\\
0 & 365
\end{bmatrix}
\]

Observations:

- All 1,453 normal windows were correctly classified.
- All 365 faulty windows were correctly classified.
- No incorrect predictions were observed.

### 10.3 SVM Confusion Matrix

![SVM Confusion Matrix](results/svm_confusion_matrix.png)

Confusion matrix:

\[
\begin{bmatrix}
1453 & 0\\
0 & 365
\end{bmatrix}
\]

Observations:

- All 1,453 normal windows were correctly classified.
- All 365 faulty windows were correctly classified.
- No incorrect predictions were observed.

---

## 11. Results and Discussion

The experimental results show that all three machine-learning models achieved excellent classification performance on the selected CWRU recordings.

Random Forest and SVM achieved identical performance, with 100% accuracy, precision, recall and F1-score.

Decision Tree also performed very well, with approximately 99.945% accuracy.

### Preferred Model Candidates

Random Forest and SVM are considered the strongest candidates based on the current evaluation.

Random Forest is provisionally preferred for further experimentation because:

- It achieved 100% evaluation accuracy.
- It uses an ensemble of decision trees.
- It does not require feature standardization in the current implementation.

SVM also remains a strong candidate because it achieved identical evaluation metrics.

Final selection for Edge AI deployment will additionally consider:

- Model size
- Inference time
- Computational requirements
- Memory usage
- Performance on additional vibration recordings

---

## 12. Important Limitations

Although the models achieved excellent results, several limitations must be considered.

- Only six CWRU recordings were used.
- Only normal and inner-race fault conditions were considered.
- All recordings originate from a controlled laboratory dataset.
- The number of normal windows is higher than the number of faulty windows.
- Only seven time-domain statistical features were used.
- Performance on different machines, sensors and industrial environments has not yet been established.
- Perfect classification on the selected dataset does not guarantee perfect real-world fault detection.

The results should be interpreted as cross-validation performance on the selected CWRU recordings, not as a guarantee of industrial classification accuracy.

---

## 13. Generated Files

The experiment generates the following result files:

| File | Description |
|---|---|
| `model_comparison_results.csv` | Numerical performance comparison |
| `decision_tree_confusion_matrix.png` | Decision Tree confusion matrix |
| `random_forest_confusion_matrix.png` | Random Forest confusion matrix |
| `svm_confusion_matrix.png` | SVM confusion matrix |
| `model_comparison.png` | Model performance comparison chart |

All generated result files are stored in the `results/` directory.

---

## 14. Conclusion

In EXP-10, three machine-learning algorithms were successfully trained and evaluated for bearing-condition classification.

Leave-One-Group-Out cross-validation was used to reduce data leakage between windows originating from the same recording.

The final model comparison produced the following results:

- Decision Tree: 99.945% accuracy
- Random Forest: 100% accuracy
- SVM: 100% accuracy

Random Forest and SVM achieved identical classification performance on the selected CWRU dataset.

These results demonstrate that the extracted statistical vibration features contain useful information for distinguishing normal and inner-race faulty bearing conditions.

Further validation using additional recordings and real-world industrial vibration data is necessary before practical deployment.

---

## 15. Next Experiment

**EXP-11: Model Saving and Edge AI Preparation**

The next experiment will focus on:

- Selecting a suitable machine-learning model.
- Training the selected model using the available feature dataset.
- Saving the trained model.
- Preserving the feature extraction and preprocessing pipeline.
- Preparing the model for future edge-device inference.

The long-term objective is to develop a vibration-based bearing fault detection system capable of performing condition classification on an edge device.

---

**Project:** Bearing Fault Detection Using Machine Learning and Edge AI

**Dataset:** CWRU Bearing Dataset

**Experiment:** EXP-10

**Status:** Completed
