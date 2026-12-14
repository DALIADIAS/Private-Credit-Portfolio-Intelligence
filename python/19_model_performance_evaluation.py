import pandas as pd
import numpy as np
import json
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

# Load testing dataset

test = pd.read_csv(
    project_path / "data" / "ml_test_processed.csv"
)

# Load trained model

with open(
    project_path / "models" /
    "logistic_regression_model.json"
) as file:
    model = json.load(file)

features = model["features"]

weights = np.array(model["weights"])
bias = model["bias"]

X = test[features].to_numpy(dtype=float)

y = test["missed_payment_target"].to_numpy(
    dtype=int
)

# Generate predicted probabilities

z = np.clip(X @ weights + bias, -500, 500)

probabilities = 1 / (1 + np.exp(-z))

# Classification threshold

threshold = 0.50

predictions = (
    probabilities >= threshold
).astype(int)

# Confusion matrix

tp = int(((y == 1) & (predictions == 1)).sum())
tn = int(((y == 0) & (predictions == 0)).sum())
fp = int(((y == 0) & (predictions == 1)).sum())
fn = int(((y == 1) & (predictions == 0)).sum())

# Performance metrics

accuracy = (tp + tn) / len(y)

precision = tp / (tp + fp) if tp + fp else 0

recall = tp / (tp + fn) if tp + fn else 0

specificity = tn / (tn + fp) if tn + fp else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

balanced_accuracy = (recall + specificity) / 2

# ROC-AUC using ranked probabilities

ranks = pd.Series(probabilities).rank(
    method="average"
).to_numpy()

n_positive = int((y == 1).sum())
n_negative = int((y == 0).sum())

roc_auc = (
    ranks[y == 1].sum()
    - n_positive * (n_positive + 1) / 2
) / (n_positive * n_negative)

# Probability prediction error

brier_score = np.mean(
    (probabilities - y) ** 2
)

# Baseline comparison

baseline_accuracy = (y == 0).mean()

# Create performance report

metrics = {
    "testing_records": len(test),
    "classification_threshold": threshold,
    "accuracy": float(accuracy),
    "precision": float(precision),
    "recall": float(recall),
    "specificity": float(specificity),
    "f1_score": float(f1),
    "balanced_accuracy": float(balanced_accuracy),
    "roc_auc": float(roc_auc),
    "brier_score": float(brier_score),
    "baseline_accuracy": float(baseline_accuracy),
    "true_positives": tp,
    "true_negatives": tn,
    "false_positives": fp,
    "false_negatives": fn
}

report = pd.DataFrame(
    list(metrics.items()),
    columns=["metric", "value"]
)

report.to_csv(
    project_path / "outputs" /
    "model_performance_metrics.csv",
    index=False
)

# Export individual predictions

results = test[[
    "loan_id",
    "borrower_id",
    "missed_payment_target"
]].copy()

results["predicted_probability"] = probabilities
results["predicted_class"] = predictions

results.to_csv(
    project_path / "outputs" /
    "model_test_predictions.csv",
    index=False
)

# Display results

print("PRIVATE CREDIT - MODEL EVALUATION")
print("----------------------------------------")

print("Testing Records:", len(test))

print(f"Accuracy: {accuracy:.4f}")
print(f"Baseline Accuracy: {baseline_accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall: {recall:.4f}")
print(f"F1 Score: {f1:.4f}")
print(f"Balanced Accuracy: {balanced_accuracy:.4f}")
print(f"ROC-AUC: {roc_auc:.4f}")
print(f"Brier Score: {brier_score:.4f}")

print("----------------------------------------")
print("CONFUSION MATRIX")

print("True Positives:", tp)
print("True Negatives:", tn)
print("False Positives:", fp)
print("False Negatives:", fn)

print("----------------------------------------")
print("MODEL EVALUATION COMPLETED")