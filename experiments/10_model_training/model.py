import pandas as pd
from sklearn.model_selection import LeaveOneGroupOut
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, classification_report, confusion_matrix
)

# Load dataset from the correct results folder
df = pd.read_csv("results/bearing_feature_dataset.csv")

features = [
    "Mean", "Standard_Deviation", "RMS",
    "Peak_Amplitude", "Peak_to_Peak",
    "Crest_Factor", "Kurtosis"
]

X = df[features]
y = df["Label"]
groups = df["Recording"]

# Define models
models = {
    "Decision Tree": DecisionTreeClassifier(
        random_state=42, class_weight="balanced"
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42,
        class_weight="balanced"
    ),
    "SVM": make_pipeline(
        StandardScaler(),
        SVC(class_weight="balanced")
    )
}

# Recording-wise cross-validation
logo = LeaveOneGroupOut()
results = []

for name, model in models.items():
    actual, predicted = [], []

    for train_idx, test_idx in logo.split(X, y, groups):
        X_train, X_test = X.iloc[train_idx], X.iloc[test_idx]
        y_train, y_test = y.iloc[train_idx], y.iloc[test_idx]

        model.fit(X_train, y_train)
        predictions = model.predict(X_test)

        actual.extend(y_test.tolist())
        predicted.extend(predictions.tolist())

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(actual, predicted),
        "Precision": precision_score(actual, predicted, zero_division=0),
        "Recall": recall_score(actual, predicted, zero_division=0),
        "F1_Score": f1_score(actual, predicted, zero_division=0)
    })

    print(f"\n{name}")
    print(classification_report(
        actual, predicted,
        target_names=["Normal", "Inner_Race_Fault"],
        zero_division=0
    ))
    print("Confusion Matrix:")
    print(confusion_matrix(actual, predicted))

# Compare models
results_df = pd.DataFrame(results)
print("\nMODEL COMPARISON")
print(results_df.to_string(index=False))

# Save model comparison results
results_df.to_csv(
    "model_comparison_results.csv",
    index=False
)

print("Model comparison results saved!")
from google.colab import files

files.download("model_comparison_results.csv")
