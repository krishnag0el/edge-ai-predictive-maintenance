# EXP-11: Model Saving and Edge AI Preparation

## 1. Overview

The objective of this experiment is to train the selected machine learning model using the extracted bearing vibration features, save the trained model, and verify that it can be reloaded and used for prediction.

The Random Forest classifier selected from EXP-10 is used as the initial model for the Edge AI deployment preparation stage.

## 2. Objectives

- Train the Random Forest model using the complete feature dataset.
- Save the trained model in `.joblib` format.
- Store model information and feature details in a JSON metadata file.
- Reload the saved model.
- Verify predictions for Normal and Inner Race Fault samples.
- Prepare the model for the next Edge AI inference experiment.

## 3. Dataset

The feature dataset generated in EXP-09 is used.

**Dataset file:** `bearing_feature_dataset.csv`

| Parameter | Details |
|---|---|
| Total samples | 1,818 |
| Normal samples | 1,453 |
| Inner Race Fault samples | 365 |
| Features | 7 |
| Classes | 2 |

The dataset contains seven time-domain features:

1. Mean
2. Standard Deviation
3. RMS
4. Peak Amplitude
5. Peak-to-Peak
6. Crest Factor
7. Kurtosis

## 4. Model Configuration

The Random Forest classifier was configured with the following parameters:

| Parameter | Value |
|---|---|
| Algorithm | Random Forest |
| Number of estimators | 100 |
| Random state | 42 |
| Class weight | Balanced |
| Training samples | 1,818 |

The model was trained using all available feature dataset samples.

## 5. Model Saving

The trained model was saved using the Joblib library.

**Saved model:**
`bearing_fault_model.joblib`

A separate JSON file was generated to store model metadata.

**Metadata file:**
`model_metadata.json`

The metadata includes:

- Model name and algorithm
- Number of estimators
- Random state
- Class labels
- Feature names and order
- Number of training samples
- Dataset information

## 6. Model Reloading

The saved model was successfully loaded using Joblib.

A prediction test was performed using a sample from the feature dataset to verify that the saved model could be reloaded and used.

## 7. Prediction Verification

Two samples were tested: one Normal sample and one Inner Race Fault sample.

### Normal Sample

| Parameter | Result |
|---|---|
| Predicted condition | Normal |
| Normal probability | 1.00 |
| Fault probability | 0.00 |

### Inner Race Fault Sample

| Parameter | Result |
|---|---|
| Predicted condition | Inner_Race_Fault |
| Normal probability | 0.00 |
| Fault probability | 1.00 |

Both samples were classified correctly.

**Note:** These verification samples were selected from the training dataset. This test verifies model loading and the prediction pathway for both classes; it is not an independent performance evaluation.

## 8. Generated Files

| File | Description |
|---|---|
| `bearing_fault_model.joblib` | Saved Random Forest model |
| `model_metadata.json` | Model configuration and metadata |
| `model_saving.py` | Model training and saving script |

## 9. Experiment Outcome

The experiment successfully completed the following tasks:

- Trained the Random Forest classifier using 1,818 samples.
- Saved the trained model in Joblib format.
- Generated model metadata in JSON format.
- Reloaded the saved model successfully.
- Verified predictions for Normal and Inner Race Fault samples.

The saved model is ready to be used in a separate inference pipeline.

## 10. Limitations

- The model was trained and verified using the CWRU bearing dataset.
- The verification samples came from the training dataset.
- The model currently supports only Normal and Inner Race Fault classifications.
- Real-time sensor acquisition has not yet been implemented.
- Industrial performance and generalization have not yet been validated.
- The Joblib model requires a compatible Python and scikit-learn environment; it is not directly deployable on every microcontroller.

## 11. Conclusion

EXP-11 successfully completed the model-saving and verification stage of the bearing fault detection project.

The trained Random Forest model and its metadata have been saved for future use. This provides the foundation for developing a vibration-signal inference pipeline and preparing the system for Edge AI deployment.

## 12. Next Experiment

**EXP-12: Edge AI Inference Pipeline**

The next experiment will develop a pipeline that accepts raw vibration signals, divides them into fixed-size windows, extracts the seven required features, and passes those features to the saved Random Forest model for bearing condition prediction.
