import pandas as pd
import psycopg2
from pathlib import Path
from getpass import getpass
from contextlib import closing

project_path = Path(__file__).resolve().parents[1]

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
            FROM vw_ml_prediction_dataset
            ORDER BY loan_id;
        """)

        rows = cursor.fetchall()

        columns = [
            desc[0] for desc in cursor.description
        ]

df = pd.DataFrame(rows, columns=columns)

output_path = (
    project_path / "data" /
    "ml_prediction_dataset.csv"
)

df.to_csv(output_path, index=False)

print("PRIVATE CREDIT - ML DATASET EXTRACTION")
print("----------------------------------------")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Unique Loans:", df["loan_id"].nunique())
print("Unique Borrowers:", df["borrower_id"].nunique())
print("Missing Values:", df.isna().sum().sum())
print("Duplicate Loan IDs:", df["loan_id"].duplicated().sum())

print("----------------------------------------")
print("TARGET DISTRIBUTION")
print(df["missed_payment_target"].value_counts())

print("----------------------------------------")
print("CSV Exported:", output_path)
print("ML DATASET EXTRACTION COMPLETED")