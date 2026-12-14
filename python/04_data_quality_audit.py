import pandas as pd
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]
file_path = project_path / "data" / "portfolio_snapshot.csv"

df = pd.read_csv(file_path)

print("PRIVATE CREDIT - DATA QUALITY AUDIT")
print("----------------------------------------")

print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Unique Loans:", df["loan_id"].nunique())
print("Unique Borrowers:", df["borrower_id"].nunique())
print("Duplicate Loan IDs:", df["loan_id"].duplicated().sum())
print("Duplicate Records:", df.duplicated().sum())
print("Total Missing Values:", df.isnull().sum().sum())

print("----------------------------------------")
print("MISSING VALUES BY COLUMN")
print(df.isnull().sum())

print("----------------------------------------")
print("FINANCIAL VALIDATION")

print("Negative Exposure:",
      (df["outstanding_exposure"] < 0).sum())

print("Invalid PD:",
      (~df["pd"].between(0, 1)).sum())

print("Invalid LGD:",
      (~df["lgd"].between(0, 1)).sum())

print("Negative Expected Credit Loss:",
      (df["expected_credit_loss"] < 0).sum())

print("----------------------------------------")
print("DATA QUALITY AUDIT COMPLETED")