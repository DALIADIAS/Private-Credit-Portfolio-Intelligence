import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

# Validate currency before aggregating
if df["currency"].nunique() != 1 or df["currency"].iloc[0] != "USD":
    raise ValueError("Currency conversion is required.")

# Portfolio financial calculations
total_investment = df["loan_amount"].sum()
total_exposure = df["outstanding_exposure"].sum()
principal_recovered = df["principal_repaid"].sum()
interest_income = df["interest_received"].sum()
total_ecl = df["expected_credit_loss"].sum()

weighted_pd = (
    (df["pd"] * df["outstanding_exposure"]).sum()
    / total_exposure
) * 100

weighted_interest_rate = (
    (df["interest_rate"] * df["outstanding_exposure"]).sum()
    / total_exposure
) * 100

expected_loss_pct = (
    total_ecl / total_exposure
) * 100

capital_recovery_pct = (
    principal_recovered / total_investment
) * 100

watchlist_loans = df["watchlist_flag"].sum()

high_risk_loans = df[
    df["risk_category"].isin(["High", "Very High"])
]

high_risk_exposure = high_risk_loans[
    "outstanding_exposure"
].sum()

# Display results
print("PRIVATE CREDIT - EXECUTIVE PORTFOLIO KPIs")
print("------------------------------------------")
print(f"Total Loans: {len(df):,}")
print(f"Total Borrowers: {df['borrower_id'].nunique():,}")
print(f"Original Investment: ${total_investment:,.2f}")
print(f"Outstanding Exposure: ${total_exposure:,.2f}")
print(f"Principal Recovered: ${principal_recovered:,.2f}")
print(f"Interest Income: ${interest_income:,.2f}")
print(f"Expected Credit Loss: ${total_ecl:,.2f}")
print(f"Weighted PD: {weighted_pd:.2f}%")
print(f"Weighted Interest Rate: {weighted_interest_rate:.2f}%")
print(f"Expected Loss Ratio: {expected_loss_pct:.2f}%")
print(f"Capital Recovery: {capital_recovery_pct:.2f}%")
print(f"Watchlist Loans: {watchlist_loans:,}")
print(f"High Risk Loans: {len(high_risk_loans):,}")
print(f"High Risk Exposure: ${high_risk_exposure:,.2f}")

print("------------------------------------------")
print("PORTFOLIO KPI ANALYSIS COMPLETED")