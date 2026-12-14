import pandas as pd
import numpy as np
from pathlib import Path
import json

project_path = Path(__file__).resolve().parents[1]

train = pd.read_csv(
    project_path / "data" / "ml_training_dataset.csv"
)

test = pd.read_csv(
    project_path / "data" / "ml_testing_dataset.csv"
)

features = [
    "historical_payments",
    "historical_late_pct",
    "historical_unpaid_pct"
]

target = "missed_payment_target"

# Select model inputs

X_train = train[features].astype(float)
X_test = test[features].astype(float)

y_train = train[target]
y_test = test[target]

# Calculate scaling parameters using training data only

means = X_train.mean()

stds = X_train.std(ddof=0).replace(0, 1)

# Standardise both datasets

X_train_scaled = (X_train - means) / stds

X_test_scaled = (X_test - means) / stds

# Validate preprocessed features

assert np.isfinite(X_train_scaled.to_numpy()).all()
assert np.isfinite(X_test_scaled.to_numpy()).all()

overlap = set(train["borrower_id"]) & set(test["borrower_id"])

assert len(overlap) == 0
assert len(train) + len(test) == 835

# Save model-ready datasets

train_ready = X_train_scaled.copy()
train_ready[target] = y_train
train_ready["loan_id"] = train["loan_id"]
train_ready["borrower_id"] = train["borrower_id"]

test_ready = X_test_scaled.copy()
test_ready[target] = y_test
test_ready["loan_id"] = test["loan_id"]
test_ready["borrower_id"] = test["borrower_id"]

train_ready.to_csv(
    project_path / "data" / "ml_train_processed.csv",
    index=False
)

test_ready.to_csv(
    project_path / "data" / "ml_test_processed.csv",
    index=False
)

# Save preprocessing parameters

parameters = {
    "features": features,
    "means": means.to_dict(),
    "standard_deviations": stds.to_dict()
}

with open(
    project_path / "models" / "preprocessing_parameters.json",
    "w"
) as file:
    json.dump(parameters, file, indent=4)

print("PRIVATE CREDIT - FEATURE PREPROCESSING")
print("----------------------------------------")

print("Training Records:", len(X_train_scaled))
print("Testing Records:", len(X_test_scaled))
print("Total Model Features:", len(features))
print("Borrower Overlap:", len(overlap))
print("Training Positive Targets:", y_train.sum())
print("Testing Positive Targets:", y_test.sum())

print("----------------------------------------")

print("STANDARDISED TRAINING FEATURE MEANS")
print(X_train_scaled.mean().round(6))

print("----------------------------------------")
print("FEATURE PREPROCESSING COMPLETED")