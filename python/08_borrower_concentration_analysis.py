import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

df["weighted_pd_value"] = (
    df["pd"] * df["outstanding_exposure"]
)

borrowers = df.groupby([
    "borrower_id",
    "company_name",
    "sector",
    "country"
]).agg(
    total_loans=("loan_id", "count"),
    original_investment=("loan_amount", "sum"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("expected_credit_loss", "sum"),
    weighted_pd_value=("weighted_pd_value", "sum"),
    watchlist_loans=("watchlist_flag", "sum")
).reset_index()

total_exposure = borrowers["total_exposure"].sum()

borrowers["portfolio_weight_pct"] = (
    borrowers["total_exposure"] / total_exposure
) * 100

borrowers["weighted_pd_pct"] = (
    borrowers["weighted_pd_value"] /
    borrowers["total_exposure"].replace(0, float("nan"))
) * 100

borrowers["expected_loss_pct"] = (
    borrowers["expected_credit_loss"] /
    borrowers["total_exposure"].replace(0, float("nan"))
) * 100

borrowers["exposure_rank"] = (
    borrowers["total_exposure"]
    .rank(ascending=False, method="min")
    .astype(int)
)

borrowers["risk_rank"] = (
    borrowers["expected_credit_loss"]
    .rank(ascending=False, method="min")
    .astype(int)
)

borrowers = borrowers.drop(
    columns=["weighted_pd_value"]
)

borrowers = borrowers.sort_values("exposure_rank")

top_10 = borrowers.head(10)

top_10_concentration = (
    top_10["total_exposure"].sum()
    / total_exposure
) * 100

hhi = (
    borrowers["portfolio_weight_pct"] ** 2
).sum()

borrowers.to_csv(
    project_path / "outputs" /
    "borrower_concentration_analysis.csv",
    index=False
)

top_10.to_csv(
    project_path / "outputs" /
    "top_10_borrowers.csv",
    index=False
)

print("PRIVATE CREDIT - BORROWER CONCENTRATION")
print("----------------------------------------")

print(top_10[[
    "company_name",
    "total_exposure",
    "portfolio_weight_pct",
    "risk_rank"
]].round(2).to_string(index=False))

print("----------------------------------------")
print("Total Borrowers:", len(borrowers))

print("Portfolio Weight:",
      round(borrowers["portfolio_weight_pct"].sum(), 2))

print(f"Top 10 Concentration: {top_10_concentration:.2f}%")

print(f"Borrower HHI: {hhi:.2f}")

print("Largest Borrower Exposure:",
      borrowers.iloc[0]["company_name"])

print("Highest Expected Loss Borrower:",
      borrowers.sort_values("risk_rank").iloc[0]["company_name"])

print("BORROWER CONCENTRATION ANALYSIS COMPLETED")