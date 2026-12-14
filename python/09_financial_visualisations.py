import pandas as pd
import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]
output_path = project_path / "outputs"

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

sector = pd.read_csv(
    output_path / "sector_risk_analysis.csv"
)

geography = pd.read_csv(
    output_path / "geographic_risk_analysis.csv"
)

borrowers = pd.read_csv(
    output_path / "top_10_borrowers.csv"
)

# Professional colour palette
navy = "#142D4E"
gold = "#C4A35A"
red = "#B94A48"

plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white"
})

# Chart 1: Sector Exposure
chart = sector.sort_values("total_exposure")

fig, ax = plt.subplots(figsize=(12, 6))

ax.barh(
    chart["sector"],
    chart["total_exposure"] / 1000000,
    color=navy
)

ax.set_title(
    "Private Credit Portfolio | Sector Exposure",
    fontweight="bold"
)

ax.set_xlabel("Outstanding Exposure (USD Millions)")

fig.tight_layout()
fig.savefig(
    output_path / "01_sector_exposure.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# Chart 2: Expected Credit Loss by Country
chart = geography.sort_values("expected_credit_loss")

fig, ax = plt.subplots(figsize=(12, 6))

ax.barh(
    chart["country"],
    chart["expected_credit_loss"] / 1000000,
    color=gold
)

ax.set_title(
    "Expected Credit Loss by Country",
    fontweight="bold"
)

ax.set_xlabel("Expected Credit Loss (USD Millions)")

fig.tight_layout()
fig.savefig(
    output_path / "02_geographic_credit_loss.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# Chart 3: Credit Risk Distribution
risk = df["risk_category"].value_counts().reindex(
    ["Low", "Medium", "High", "Very High"],
    fill_value=0
)

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(
    risk.index,
    risk.values,
    color=["#478B72", gold, "#D77B40", red]
)

ax.set_title(
    "Portfolio Credit Risk Distribution",
    fontweight="bold"
)

ax.set_ylabel("Number of Loans")

for i, value in enumerate(risk.values):
    ax.text(i, value + 3, str(value), ha="center")

ax.set_ylim(0, risk.max() * 1.15)

fig.tight_layout()
fig.savefig(
    output_path / "03_credit_risk_distribution.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

# Chart 4: Top 10 Borrower Exposure
chart = borrowers.sort_values("total_exposure")

fig, ax = plt.subplots(figsize=(12, 7))

ax.barh(
    chart["company_name"],
    chart["total_exposure"] / 1000000,
    color=navy
)

ax.set_title(
    "Top 10 Borrowers by Outstanding Exposure",
    fontweight="bold"
)

ax.set_xlabel("Outstanding Exposure (USD Millions)")

fig.tight_layout()
fig.savefig(
    output_path / "04_top_10_borrowers.png",
    dpi=300,
    bbox_inches="tight"
)
plt.close(fig)

print("FINANCIAL VISUALISATIONS COMPLETED")
print("4 charts generated successfully.")
print("Output Folder:", output_path)