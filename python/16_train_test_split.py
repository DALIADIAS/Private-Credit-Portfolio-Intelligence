import pandas as pd
import numpy as np
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "ml_prediction_dataset.csv"
)

# Reproducible borrower-level split
rng = np.random.default_rng(42)

borrowers = df["borrower_id"].unique()

rng.shuffle(borrowers)

split_index = int(len(borrowers) * 0.80)

train_borrowers = borrowers[:split_index]
test_borrowers = borrowers[split_index:]

train = df[
    df["borrower_id"].isin(train_borrowers)
].copy()

test = df[
    df["borrower_id"].isin(test_borrowers)
].copy()

# Validate borrower separation
overlap = set(train["borrower_id"]).intersection(
    set(test["borrower_id"])
)

assert len(overlap) == 0
assert len(train) + len(test) == len(df)

assert train["missed_payment_target"].nunique() == 2
assert test["missed_payment_target"].nunique() == 2

# Export datasets
train.to_csv(
    project_path / "data" / "ml_training_dataset.csv",
    index=False
)

test.to_csv(
    project_path / "data" / "ml_testing_dataset.csv",
    index=False
)

print("PRIVATE CREDIT - TRAIN TEST SPLIT")
print("----------------------------------------")

print("Training Loans:", len(train))
print("Testing Loans:", len(test))

print("Training Borrowers:",
      train["borrower_id"].nunique())

print("Testing Borrowers:",
      test["borrower_id"].nunique())

print("Borrower Overlap:", len(overlap))

print("----------------------------------------")

print("TRAINING TARGET DISTRIBUTION")
print(train["missed_payment_target"].value_counts())

print("----------------------------------------")

print("TESTING TARGET DISTRIBUTION")
print(test["missed_payment_target"].value_counts())

print("----------------------------------------")

print("TRAIN TEST SPLIT COMPLETED")