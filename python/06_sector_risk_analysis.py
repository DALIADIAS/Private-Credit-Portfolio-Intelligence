import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

df["weighted_pd_value"] = (
    df["pd"] * df["outstanding_exposure"]
)

sector = df.groupby("sector").agg(
    total_loans=("loan_id", "count"),
    total_borrowers=("borrower_id", "nunique"),
    original_investment=("loan_amount", "sum"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("expected_credit_loss", "sum"),
    weighted_pd_value=("weighted_pd_value", "sum"),
    watchlist_loans=("watchlist_flag", "sum")
).reset_index()

sector["portfolio_weight_pct"] = (
    sector["total_exposure"]
    / sector["total_exposure"].sum()
) * 100

sector["weighted_pd_pct"] = (
    sector["weighted_pd_value"]
    / sector["total_exposure"].replace(0, float("nan"))
) * 100

sector["expected_loss_pct"] = (
    sector["expected_credit_loss"]
    / sector["total_exposure"].replace(0, float("nan"))
) * 100

sector["exposure_rank"] = (
    sector["total_exposure"]
    .rank(ascending=False, method="min")
    .astype(int)
)

sector["risk_rank"] = (
    sector["expected_credit_loss"]
    .rank(ascending=False, method="min")
    .astype(int)
)

sector = sector.drop(columns=["weighted_pd_value"])

sector = sector.sort_values("risk_rank")

sector.to_csv(
    project_path / "outputs" / "sector_risk_analysis.csv",
    index=False
)

print("PRIVATE CREDIT - SECTOR RISK ANALYSIS")
print("----------------------------------------")

print(sector[[
    "sector",
    "total_loans",
    "portfolio_weight_pct",
    "expected_loss_pct",
    "risk_rank"
]].round(2).to_string(index=False))

print("----------------------------------------")
print("Total Sectors:", len(sector))
print("Portfolio Weight:", round(
    sector["portfolio_weight_pct"].sum(), 2
))
print("Highest Risk Sector:", sector.iloc[0]["sector"])
print("SECTOR RISK ANALYSIS COMPLETED")