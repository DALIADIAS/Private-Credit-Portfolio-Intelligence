import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

df["weighted_pd_value"] = (
    df["pd"] * df["outstanding_exposure"]
)

geography = df.groupby(["region", "country"]).agg(
    total_loans=("loan_id", "count"),
    total_borrowers=("borrower_id", "nunique"),
    original_investment=("loan_amount", "sum"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("expected_credit_loss", "sum"),
    weighted_pd_value=("weighted_pd_value", "sum"),
    watchlist_loans=("watchlist_flag", "sum")
).reset_index()

geography["portfolio_weight_pct"] = (
    geography["total_exposure"]
    / geography["total_exposure"].sum()
) * 100

geography["weighted_pd_pct"] = (
    geography["weighted_pd_value"]
    / geography["total_exposure"].replace(0, float("nan"))
) * 100

geography["expected_loss_pct"] = (
    geography["expected_credit_loss"]
    / geography["total_exposure"].replace(0, float("nan"))
) * 100

geography["exposure_rank"] = (
    geography["total_exposure"]
    .rank(ascending=False, method="min")
    .astype(int)
)

geography["risk_rank"] = (
    geography["expected_credit_loss"]
    .rank(ascending=False, method="min")
    .astype(int)
)

geography = geography.drop(
    columns=["weighted_pd_value"]
)

geography = geography.sort_values("risk_rank")

geography.to_csv(
    project_path / "outputs" / "geographic_risk_analysis.csv",
    index=False
)

print("PRIVATE CREDIT - GEOGRAPHIC RISK ANALYSIS")
print("------------------------------------------")

print(geography[[
    "country",
    "total_loans",
    "portfolio_weight_pct",
    "expected_loss_pct",
    "risk_rank"
]].round(2).to_string(index=False))

print("------------------------------------------")
print("Total Countries:", geography["country"].nunique())
print("Total Regions:", geography["region"].nunique())
print("Portfolio Weight:", round(
    geography["portfolio_weight_pct"].sum(), 2
))
print("Country with Highest Expected Loss:",
      geography.iloc[0]["country"])

print("GEOGRAPHIC RISK ANALYSIS COMPLETED")