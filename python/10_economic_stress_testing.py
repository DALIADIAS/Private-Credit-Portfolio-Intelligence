import pandas as pd
import matplotlib
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

matplotlib.use("Agg")
import matplotlib.pyplot as plt

project_path = Path(__file__).resolve().parents[1]
output_path = project_path / "outputs"

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

scenarios = [
    ("Baseline", 1.0, 0.00, 0.000),
    ("Adverse", 1.5, 0.10, 0.015),
    ("Severe", 2.5, 0.20, 0.030)
]

results = []

for name, pd_multiplier, lgd_increase, rate_shock in scenarios:

    stress = df.copy()

    stress["scenario_name"] = name

    stress["stressed_pd"] = (
        stress["pd"] * pd_multiplier
    ).clip(upper=1)

    stress["stressed_lgd"] = (
        stress["lgd"] + lgd_increase
    ).clip(upper=1)

    stress["stressed_ecl"] = stress.apply(
        lambda row: float(
            (
                min(
                    Decimal(str(row["pd"])) *
                    Decimal(str(pd_multiplier)),
                    Decimal("1")
                )
                *
                min(
                    Decimal(str(row["lgd"])) +
                    Decimal(str(lgd_increase)),
                    Decimal("1")
                )
                *
                Decimal(str(row["outstanding_exposure"]))
            ).quantize(
                Decimal("0.01"),
                rounding=ROUND_HALF_UP
            )
        ),
        axis=1
    )

    stress["incremental_credit_loss"] = (
        stress["stressed_ecl"]
        - stress["expected_credit_loss"]
    ).round(2)

    stress["additional_interest_burden"] = (
        stress["outstanding_exposure"]
        * rate_shock
        * (stress["interest_type"] == "Floating")
    ).round(2)

    results.append(stress)

stress_results = pd.concat(
    results, ignore_index=True
)

summary = stress_results.groupby(
    "scenario_name", sort=False
).agg(
    total_loans=("loan_id", "count"),
    total_exposure=("outstanding_exposure", "sum"),
    expected_credit_loss=("stressed_ecl", "sum"),
    incremental_credit_loss=("incremental_credit_loss", "sum"),
    additional_interest_burden=("additional_interest_burden", "sum")
).reset_index()

summary["expected_loss_pct"] = (
    summary["expected_credit_loss"]
    / summary["total_exposure"]
) * 100

# Export results

stress_results.to_csv(
    output_path / "stress_testing_detailed.csv",
    index=False
)

summary.to_csv(
    output_path / "stress_testing_summary.csv",
    index=False
)

# Generate stress testing chart

fig, ax = plt.subplots(figsize=(11, 6))

losses = summary["expected_credit_loss"] / 1000000

bars = ax.bar(
    summary["scenario_name"],
    losses,
    color=["#142D4E", "#C4A35A", "#B94A48"],
    width=0.55
)

ax.bar_label(
    bars,
    labels=[f"${v:,.2f}M" for v in losses],
    padding=5
)

ax.set_title(
    "Private Credit Portfolio | Economic Stress Testing",
    fontweight="bold"
)

ax.set_ylabel("Expected Credit Loss (USD Millions)")
ax.set_ylim(0, losses.max() * 1.20)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.tight_layout()

fig.savefig(
    output_path / "05_economic_stress_testing.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)

# Display results

print("PRIVATE CREDIT - ECONOMIC STRESS TESTING")
print("-----------------------------------------")

display_summary = summary[[
    "scenario_name",
    "expected_credit_loss",
    "incremental_credit_loss",
    "expected_loss_pct"
]].copy()

display_summary["expected_credit_loss"] /= 1000000
display_summary["incremental_credit_loss"] /= 1000000

display_summary = display_summary.rename(columns={
    "expected_credit_loss": "ecl_usd_m",
    "incremental_credit_loss": "additional_loss_usd_m"
})

print(display_summary.round(2).to_string(index=False))

print("-----------------------------------------")
print("Total Scenarios:", len(summary))
print("Total Scenario Records:", len(stress_results))
print("ECONOMIC STRESS TESTING COMPLETED")