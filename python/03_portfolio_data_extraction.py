import pandas as pd
import psycopg2
from getpass import getpass
from pathlib import Path
from contextlib import closing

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
            SELECT *
            FROM vw_credit_risk_snapshot;
        """)

        rows = cursor.fetchall()
        columns = [desc[0] for desc in cursor.description]

df = pd.DataFrame(rows, columns=columns)

output_path = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "portfolio_snapshot.csv"
)

df.to_csv(output_path, index=False)

print("PORTFOLIO DATA EXTRACTION SUCCESSFUL")
print("-----------------------------------")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Duplicate Loan IDs:", df["loan_id"].duplicated().sum())
print("-----------------------------------")
print(df.head())
print("-----------------------------------")
print("CSV Exported:", output_path)