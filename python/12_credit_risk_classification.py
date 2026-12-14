import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

df["weighted_pd_value"] = (
    df["pd"] * df["outstanding_exposure"]
)

risk = df.groupby("risk_category").agg(
    total_loans=("loan_id", "count"),
    total_borrowers=("borrower_id", "nunique"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("expected_credit_loss", "sum"),
    weighted_pd_value=("weighted_pd_value", "sum"),
    watchlist_loans=("watchlist_flag", "sum")
).reset_index()

risk["loan_percentage"] = (
    risk["total_loans"] / len(df)
) * 100

risk["exposure_percentage"] = (
    risk["total_exposure"] /
    risk["total_exposure"].sum()
) * 100

risk["ecl_contribution_pct"] = (
    risk["expected_credit_loss"] /
    risk["expected_credit_loss"].sum()
) * 100

risk["weighted_pd_pct"] = (
    risk["weighted_pd_value"] /
    risk["total_exposure"].replace(0, float("nan"))
) * 100

risk["expected_loss_pct"] = (
    risk["expected_credit_loss"] /
    risk["total_exposure"].replace(0, float("nan"))
) * 100

risk_order = {
    "Low": 1,
    "Medium": 2,
    "High": 3,
    "Very High": 4
}

risk["risk_order"] = risk["risk_category"].map(
    risk_order
)

risk = risk.sort_values("risk_order")

risk = risk.drop(columns=["weighted_pd_value"])

risk.to_csv(
    project_path / "outputs" /
    "credit_risk_classification.csv",
    index=False
)

print("PRIVATE CREDIT - RISK CLASSIFICATION")
print("----------------------------------------")

print(risk[[
    "risk_category",
    "total_loans",
    "loan_percentage",
    "ecl_contribution_pct"
]].round(2).to_string(index=False))

print("----------------------------------------")

print("Total Risk Categories:", len(risk))
print("Total Loans:", risk["total_loans"].sum())

print("Total Exposure Weight:",
      round(risk["exposure_percentage"].sum(), 2))

print("Total ECL Contribution:",
      round(risk["ecl_contribution_pct"].sum(), 2))

print("CREDIT RISK CLASSIFICATION COMPLETED")