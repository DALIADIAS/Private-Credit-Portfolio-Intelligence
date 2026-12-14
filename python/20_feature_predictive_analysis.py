import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

train = pd.read_csv(
    project_path / "data" / "ml_training_dataset.csv"
)

features = [
    "historical_payments",
    "historical_late_pct",
    "historical_unpaid_pct"
]

target = "missed_payment_target"

results = []

for feature in features:

    negative = train.loc[
        train[target] == 0, feature
    ]

    positive = train.loc[
        train[target] == 1, feature
    ]

    correlation = train[feature].corr(
        train[target]
    )

    results.append({
        "feature": feature,
        "negative_mean": negative.mean(),
        "positive_mean": positive.mean(),
        "mean_difference": (
            positive.mean() - negative.mean()
        ),
        "target_correlation": correlation,
        "absolute_correlation": abs(correlation)
    })

report = pd.DataFrame(results)

report = report.sort_values(
    "absolute_correlation",
    ascending=False
)

report.to_csv(
    project_path / "outputs" /
    "feature_predictive_analysis.csv",
    index=False
)

print("PRIVATE CREDIT - FEATURE PREDICTIVE ANALYSIS")
print("--------------------------------------------")

print(report.round(4).to_string(index=False))

print("--------------------------------------------")

print("Training Records:", len(train))

print("Positive Targets:", train[target].sum())

print("Strongest Feature:", report.iloc[0]["feature"])

print("Maximum Absolute Correlation:",
      round(report["absolute_correlation"].max(), 4))

print("--------------------------------------------")
print("FEATURE PREDICTIVE ANALYSIS COMPLETED")