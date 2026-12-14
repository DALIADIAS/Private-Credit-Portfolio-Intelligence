import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

# Identify loans requiring monitoring
watchlist = df[
    (df["watchlist_flag"] == True)
    |
    (df["risk_category"].isin(["High", "Very High"]))
].copy()

# Assign illustrative monitoring priorities
def monitoring_priority(row):

    if row["risk_category"] == "Very High":
        return "Critical"

    elif row["risk_category"] == "High":
        return "Elevated"

    else:
        return "Review"

watchlist["monitoring_priority"] = watchlist.apply(
    monitoring_priority,
    axis=1
)

priority_order = {
    "Critical": 1,
    "Elevated": 2,
    "Review": 3
}

watchlist["priority_order"] = (
    watchlist["monitoring_priority"].map(priority_order)
)

watchlist = watchlist.sort_values(
    ["priority_order", "expected_credit_loss"],
    ascending=[True, False]
)

watchlist["monitoring_rank"] = range(
    1, len(watchlist) + 1
)

summary = watchlist.groupby(
    "monitoring_priority"
).agg(
    total_loans=("loan_id", "count"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("expected_credit_loss", "sum")
).reset_index()

watchlist.to_csv(
    project_path / "outputs" /
    "credit_monitoring_watchlist.csv",
    index=False
)

summary.to_csv(
    project_path / "outputs" /
    "credit_monitoring_summary.csv",
    index=False
)

print("PRIVATE CREDIT - MONITORING WATCHLIST")
print("----------------------------------------")

print(summary.round(2).to_string(index=False))

print("----------------------------------------")

print("Total Monitoring Loans:", len(watchlist))

print("Critical Priority:",
      (watchlist["monitoring_priority"] == "Critical").sum())

print("Elevated Priority:",
      (watchlist["monitoring_priority"] == "Elevated").sum())

print("Review Priority:",
      (watchlist["monitoring_priority"] == "Review").sum())

print("Duplicate Loan IDs:",
      watchlist["loan_id"].duplicated().sum())

print("CREDIT MONITORING WATCHLIST COMPLETED")