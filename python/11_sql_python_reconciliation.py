import pandas as pd
import psycopg2
from pathlib import Path
from getpass import getpass
from contextlib import closing

project_path = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    project_path / "data" / "portfolio_snapshot.csv"
)

python_stress = pd.read_csv(
    project_path / "outputs" / "stress_testing_summary.csv"
)

password = getpass("Enter PostgreSQL password: ")

with closing(psycopg2.connect(
    host="localhost",
    port=5432,
    database="private_credit_intelligence",
    user="postgres",
    password=password
)) as connection:

    with connection.cursor() as cursor:

        cursor.execute("""
            SELECT
                COUNT(*),
                COUNT(DISTINCT borrower_id),
                SUM(loan_amount),
                SUM(outstanding_exposure),
                SUM(expected_credit_loss),
                SUM(principal_repaid),
                SUM(interest_received)
            FROM vw_credit_risk_snapshot;
        """)

        sql_results = cursor.fetchone()

        cursor.execute("""
            SELECT scenario_name,
                   SUM(stressed_ecl)
            FROM vw_stress_testing
            GROUP BY scenario_name;
        """)

        sql_stress = dict(cursor.fetchall())

python_results = [
    len(df),
    df["borrower_id"].nunique(),
    df["loan_amount"].sum(),
    df["outstanding_exposure"].sum(),
    df["expected_credit_loss"].sum(),
    df["principal_repaid"].sum(),
    df["interest_received"].sum()
]

metrics = [
    "Total Loans",
    "Total Borrowers",
    "Original Investment",
    "Outstanding Exposure",
    "Expected Credit Loss",
    "Principal Recovered",
    "Interest Received"
]

results = []

for i, metric in enumerate(metrics):

    sql_value = float(sql_results[i])
    python_value = float(python_results[i])

    difference = round(
        abs(sql_value - python_value), 2
    )

    results.append({
        "metric": metric,
        "sql_value": sql_value,
        "python_value": python_value,
        "difference": difference,
        "status": "PASS" if difference <= 0.01 else "FAIL"
    })

for _, row in python_stress.iterrows():

    scenario = row["scenario_name"]

    sql_value = float(sql_stress[scenario])
    python_value = float(row["expected_credit_loss"])

    difference = round(
        abs(sql_value - python_value), 2
    )

    results.append({
        "metric": scenario + " Stress ECL",
        "sql_value": sql_value,
        "python_value": python_value,
        "difference": difference,
        "status": "PASS" if difference <= 0.01 else "FAIL"
    })

report = pd.DataFrame(results)

report.to_csv(
    project_path / "outputs" /
    "sql_python_reconciliation.csv",
    index=False
)

print("SQL - PYTHON FINANCIAL RECONCILIATION")
print("----------------------------------------")

print(report[[
    "metric",
    "difference",
    "status"
]].to_string(index=False))

print("----------------------------------------")
print("Total Checks:", len(report))
print("Passed:", (report["status"] == "PASS").sum())
print("Failed:", (report["status"] == "FAIL").sum())

if (report["status"] == "PASS").all():
    print("RECONCILIATION PASSED")
else:
    print("RECONCILIATION REQUIRES REVIEW")